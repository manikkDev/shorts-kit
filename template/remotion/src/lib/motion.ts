/**
 * Closed-form springs: pure functions of time (seconds). No integration and no state, so any frame (and any
 * sub-frame sample for motion blur) renders identically in any order. Remotion renders frames out of order.
 *
 * A spring = damped harmonic oscillator released at rest toward a new target.
 * `response` = seconds for one undamped period, `damping` = damping ratio (1 = no overshoot).
 * Presets and overshoot budget: references/house-numbers.md (Motion). Mass 1 Remotion equivalents: motion-kit.ts.
 */
export type SpringCfg = { response: number; damping: number };

export const SPRINGS = {
  snappy: { response: 0.22, damping: 0.8 }, // pips, chips, highlight bars (~1.5 % overshoot) = 816/46
  smooth: { response: 0.4, damping: 0.86 }, // objects, panels, camera reframe (~0.5 %) = 247/27
  heavy: { response: 0.55, damping: 1.0 }, // big type, hero lockups, devices (0 %) = 130/23
  lively: { response: 0.35, damping: 0.65 }, // ONE physical landing per scene (~7 %) = 322/23
} as const;
export type SpringName = keyof typeof SPRINGS;

const cfg = (p: SpringName | SpringCfg = "smooth"): SpringCfg => (typeof p === "string" ? SPRINGS[p] : p);

/** Unit step response: 0 before release, settles to 1. tau in seconds. */
export const step = (tau: number, p: SpringName | SpringCfg = "smooth"): number => {
  if (!(tau > 0)) return 0;
  const { response, damping: z } = cfg(p);
  const w = (2 * Math.PI) / response;
  if (z < 1) {
    const wd = w * Math.sqrt(1 - z * z);
    return 1 - Math.exp(-z * w * tau) * (Math.cos(wd * tau) + ((z * w) / wd) * Math.sin(wd * tau));
  }
  if (z === 1) return 1 - Math.exp(-w * tau) * (1 + w * tau);
  const wd = w * Math.sqrt(z * z - 1);
  return 1 - Math.exp(-z * w * tau) * (Math.cosh(wd * tau) + ((z * w) / wd) * Math.sinh(wd * tau));
};

/** Seconds until the spring stays within eps of 1. */
export const settle = (p: SpringName | SpringCfg = "smooth", eps = 0.01): number => {
  const c = cfg(p);
  let last = 0;
  for (let tau = 0; tau < 20 * c.response; tau += 0.002) if (Math.abs(1 - step(tau, c)) >= eps) last = tau;
  return last;
};

/** Spring from `from` to `to`, released at t0 (all seconds). */
export const spring = (t: number, t0: number, from: number, to: number, p: SpringName | SpringCfg = "smooth") =>
  from + (to - from) * step(t - t0, p);

/**
 * "Hit" spring: released a little EARLY so the move reads exactly on t0 (the word / the sound).
 * Lead = max(3 frames at 60 fps, a quarter of the settle time).
 */
export const hit = (t: number, t0: number, p: SpringName | SpringCfg = "smooth") => {
  const lead = Math.max(3 / 60, settle(p) * 0.25);
  return step(t - (t0 - lead), p);
};

/**
 * A value with several targets: sum of one spring per change, each released at its own time.
 * Springs are never restarted, so a retarget keeps the velocity of what is still settling.
 * keys: [[t, value, preset?], ...] sorted by t; the first key is the starting value.
 */
export const track = (t: number, keys: [number, number, (SpringName | SpringCfg)?][], p: SpringName | SpringCfg = "smooth") => {
  let v = keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    const [ti, vi, pi] = keys[i];
    if (t <= ti) break;
    v += (vi - keys[i - 1][1]) * step(t - ti, pi ?? p);
  }
  return v;
};

/**
 * A highlight bar moving between stops. The edge leading the move rides a stiffer spring than the trailing
 * edge, so the bar stretches in flight and settles back (reads as physical, not as a slide).
 * stops: [[t, start, end], ...] sorted by t.
 */
export const indicator = (t: number, stops: [number, number, number][], lead: SpringName = "snappy", trail: SpringName = "smooth") => {
  let s = stops[0][1];
  let e = stops[0][2];
  for (let i = 1; i < stops.length; i++) {
    const [ti, si, ei] = stops[i];
    if (t <= ti) break;
    const ds = si - stops[i - 1][1];
    const de = ei - stops[i - 1][2];
    const dc = ds + de;
    s += ds * step(t - ti, dc <= 0 ? lead : trail);
    e += de * step(t - ti, dc >= 0 ? lead : trail);
  }
  return { start: s, end: e, size: e - s };
};

/** 0..1 inside [t0, t1) with spring edges (enter at t0, leave at t1). */
export const win = (t: number, t0: number, t1: number, pin: SpringName = "smooth", pout: SpringName = "snappy") =>
  Math.max(0, Math.min(1, step(t - t0, pin) - step(t - t1, pout)));

/** Seeded PRNG (mulberry32): never Math.random. */
export const mulberry32 = (seed: number) => () => {
  let a = (seed += 0x6d2b79f5);
  a = Math.imul(a ^ (a >>> 15), a | 1);
  a ^= a + Math.imul(a ^ (a >>> 7), a | 61);
  return ((a ^ (a >>> 14)) >>> 0) / 4294967296;
};
