/**
 * The house motion kit (research/04 §1.6, numbers in references/house-numbers.md "Motion").
 * Every helper is a pure function of t in SECONDS, so it works at sub-frame times (motion blur) and in any frame order.
 * Scenes import curves and springs from here; no raw Easing.bezier or default spring() anywhere else.
 */
import { Easing } from "remotion";
import { noise2D } from "@remotion/noise";
import { SPRINGS, step, type SpringName } from "./motion";

export { hit, indicator, mulberry32, settle, spring, step, track, win, SPRINGS, type SpringName } from "./motion";

export const FPS = 60;

// ---------------------------------------------------------------- curves
type Bez = readonly [number, number, number, number];
/** The five house curves (+ `lin` for constant drift only, + `step`). A sixth needs a written reason. */
export const CURVES = {
  out: [0.22, 1, 0.36, 1], // default entrance / landing
  snap: [0.16, 1, 0.3, 1], // arrivals after a cut, crash zoom, facts that click
  in: [0.4, 0, 1, 1], // exits (30-40 % shorter than entrances)
  io: [0.65, 0, 0.35, 1], // anything that moves and stays on screen; camera
  whipIn: [0.7, 0, 0.84, 0], // accelerate into a whip / zoom-through
  lin: [1 / 3, 1 / 3, 2 / 3, 2 / 3], // constant drift only (rotation, conveyor, dashes)
} as const satisfies Record<string, Bez>;
export type EaseName = keyof typeof CURVES | "step";
const bz = (b: Bez) => Easing.bezier(b[0], b[1], b[2], b[3]);
export const E: Record<EaseName, (k: number) => number> = {
  out: bz(CURVES.out),
  snap: bz(CURVES.snap),
  in: bz(CURVES.in),
  io: bz(CURVES.io),
  whipIn: bz(CURVES.whipIn),
  lin: (k) => k,
  step: (k) => (k >= 1 ? 1 : 0), // holds, digital displays: value jumps at the key
};

// ---------------------------------------------------------------- small helpers
export const clamp01 = (v: number) => Math.max(0, Math.min(1, v));
export const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
/** linear 0..1 between t0 and t1 (feed it to a curve; never use it raw on a discrete move) */
export const seg = (t: number, t0: number, t1: number) => clamp01((t - t0) / (t1 - t0));
/** eased 0..1 over [t0, t0 + d] */
export const ease = (name: EaseName, t: number, t0: number, d: number) => E[name](seg(t, t0, t0 + d));
/** Quantise a duration (s) to the 6-frame grid, minimum 6 f. */
export const q6 = (sec: number) => (Math.max(1, Math.round((sec * FPS) / 6)) * 6) / FPS;

// ---------------------------------------------------------------- springs as Remotion configs
/** Remotion spring() config (mass 1) for a house preset: spring({ frame, fps, config: springPreset("smooth") }).
 *  Same physics as the closed-form `step` in motion.ts. Never call spring() without a preset (default = 16 % bounce). */
export const springPreset = (name: SpringName) => {
  const { response, damping } = SPRINGS[name];
  const w = (2 * Math.PI) / response;
  return { mass: 1, stiffness: w * w, damping: 2 * damping * w, overshootClamping: false };
};

// ---------------------------------------------------------------- keyframes
/**
 * Keyframe with per-segment easing: `ease` is the curve INTO this key (default io).
 * `pass: true` = the value moves THROUGH this key without stopping: both neighbouring segments are bent so the speed
 * matches at the join (monotone, so a pass key at a peak still stops: no overshoot). ≤ 4 keys per property per move.
 */
export type Key = { t: number; v: number; ease?: EaseName; pass?: boolean };

/** speed (value units / s) at key i: 0 at a hold key; Fritsch-Carlson harmonic mean at a pass key */
const keySpeed = (K: Key[], i: number) => {
  if (!K[i].pass || i === 0 || i === K.length - 1) return 0;
  const a = (K[i].v - K[i - 1].v) / (K[i].t - K[i - 1].t);
  const b = (K[i + 1].v - K[i].v) / (K[i + 1].t - K[i].t);
  return a * b <= 0 ? 0 : (2 * a * b) / (a + b);
};

export const kf = (t: number, K: Key[]): number => {
  if (t <= K[0].t) return K[0].v;
  for (let i = 1; i < K.length; i++) {
    const a = K[i - 1], b = K[i];
    if (t > b.t) continue;
    const name = b.ease ?? "io";
    const k = (t - a.t) / (b.t - a.t);
    const dv = b.v - a.v;
    const va = keySpeed(K, i - 1), vb = keySpeed(K, i);
    if (name === "step" || dv === 0 || (va === 0 && vb === 0)) return lerp(a.v, b.v, E[name](k));
    let [x1, y1, x2, y2] = CURVES[name] as Bez;
    const S = (b.t - a.t) / dv; // value speed -> curve slope
    if (va) { if (x1 <= 0) x1 = 0.3; y1 = va * S * x1; }
    if (vb) { if (x2 >= 1) x2 = 0.7; y2 = 1 - vb * S * (1 - x2); }
    return lerp(a.v, b.v, Easing.bezier(x1, y1, x2, y2)(k));
  }
  return K[K.length - 1].v;
};

// ---------------------------------------------------------------- paths and overlap
export type Pt = readonly [number, number];
/** Quadratic arc from a to b bowed by `bow` x distance (+ = bows to the right of travel on screen, y down; - = left). k is already eased. Returns x, y, angle.
 *  Anything thrown or organic travels on an arc (bow 0.10-0.25); only mechanical things move straight. */
export const arc = (a: Pt, b: Pt, k: number, bow = 0.18) => {
  const dx = b[0] - a[0], dy = b[1] - a[1];
  const c = [(a[0] + b[0]) / 2 - dy * bow, (a[1] + b[1]) / 2 + dx * bow];
  const u = 1 - k;
  const x = u * u * a[0] + 2 * u * k * c[0] + k * k * b[0];
  const y = u * u * a[1] + 2 * u * k * c[1] + k * k * b[1];
  const tx = 2 * u * (c[0] - a[0]) + 2 * k * (b[0] - c[0]), ty = 2 * u * (c[1] - a[1]) + 2 * k * (b[1] - c[1]);
  return { x, y, deg: (Math.atan2(ty, tx) * 180) / Math.PI };
};

/** Follow-through: progress 0..1 of part i of one object, `lag` s behind the leader on its own spring.
 *  body = follow(t, t0, 0); shadow = follow(t, t0, 0.5); label = follow(t, t0, 2, 2 / 60, "snappy") */
export const follow = (t: number, t0: number, i: number, lag = 3 / 60, p: SpringName = "smooth") => step(t - t0 - i * lag, p);

/** Anticipation + overshoot in one curve: dips to -a over `wind` s, then springs to 1.
 *  Start it at word - wind so the release lands on the word. a 0.03-0.06 for big moves only. */
export const anticipate = (t: number, t0: number, wind = 0.1, a = 0.06, p: SpringName = "snappy") => {
  const u = t - t0;
  if (u <= 0) return 0;
  if (u < wind) return -a * Math.sin((Math.PI / 2) * (u / wind));
  return -a + (1 + a) * step(u - wind, p);
};

/** Smooth seeded wander in -amp..amp (px or deg). hz 0.2-0.6 = handheld drift; 6-12 = shake. Never periodic sin. */
export const noiseDrift = (seed: string, t: number, amp: number, hz = 0.35) =>
  amp * (0.7 * noise2D(seed, t * hz, 0) + 0.3 * noise2D(seed, t * hz * 2.03, 7.1));
