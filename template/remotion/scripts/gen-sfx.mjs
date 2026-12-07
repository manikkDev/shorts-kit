// Synthesizes the channel's SFX kit as 48 kHz 16-bit mono WAVs. No downloads, no licenses: you own these.
// Run: node scripts/gen-sfx.mjs   -> writes public/sfx/*.wav
import { mkdirSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const SR = 48000;
const OUT = join(dirname(fileURLToPath(import.meta.url)), "..", "public", "sfx");
mkdirSync(OUT, { recursive: true });

// deterministic PRNG
let seed = 1234567;
const rnd = () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296) * 2 - 1;
const N = (s) => Math.round(s * SR);

function save(name, x, gain = 0.9) {
  let peak = 0;
  for (const v of x) peak = Math.max(peak, Math.abs(v));
  const k = peak > 0 ? gain / peak : 1;
  const buf = Buffer.alloc(44 + x.length * 2);
  buf.write("RIFF", 0); buf.writeUInt32LE(36 + x.length * 2, 4); buf.write("WAVE", 8);
  buf.write("fmt ", 12); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(1, 22);
  buf.writeUInt32LE(SR, 24); buf.writeUInt32LE(SR * 2, 28); buf.writeUInt16LE(2, 32); buf.writeUInt16LE(16, 34);
  buf.write("data", 36); buf.writeUInt32LE(x.length * 2, 40);
  for (let i = 0; i < x.length; i++) buf.writeInt16LE(Math.round(Math.max(-1, Math.min(1, x[i] * k)) * 32767), 44 + i * 2);
  writeFileSync(join(OUT, name), buf);
  console.log("wrote", name, (x.length / SR).toFixed(2) + "s");
}

// simple state-variable bandpass
function bandpass(x, fcAt, q = 1.2) {
  const y = new Float32Array(x.length);
  let lp = 0, bp = 0;
  for (let i = 0; i < x.length; i++) {
    const f = 2 * Math.sin((Math.PI * fcAt(i / x.length)) / SR);
    const hp = x[i] - lp - bp / q;
    bp += f * hp; lp += f * bp;
    y[i] = bp;
  }
  return y;
}
// cheap reverb tail: a few feedback combs
function reverb(x, mix = 0.3, time = 1.0) {
  const out = new Float32Array(x.length + N(time));
  out.set(x);
  const delays = [1557, 1617, 1491, 1422].map((d) => Math.round((d * SR) / 44100));
  const wet = new Float32Array(out.length);
  for (const d of delays) {
    const buf = new Float32Array(out.length);
    for (let i = 0; i < out.length; i++) {
      buf[i] = (i < x.length ? x[i] : 0) + (i >= d ? buf[i - d] * 0.78 : 0);
      wet[i] += buf[i] * 0.25;
    }
  }
  for (let i = 0; i < out.length; i++) out[i] = out[i] * (1 - mix) + wet[i] * mix;
  return out;
}

// WHOOSH: pink-ish noise through a sweeping bandpass, swell then die
{
  const n = N(0.6);
  const raw = new Float32Array(n); let b = 0;
  for (let i = 0; i < n; i++) { b = 0.97 * b + 0.03 * rnd(); raw[i] = rnd() * 0.5 + b * 3; }
  const y = bandpass(raw, (t) => 350 + 2600 * Math.sin(Math.PI * Math.pow(t, 0.8)), 1.6);
  for (let i = 0; i < n; i++) { const t = i / n; y[i] *= Math.pow(Math.sin(Math.PI * Math.pow(t, 0.65)), 2); }
  save("whoosh.wav", y, 0.8);
}

// IMPACT: sub drop + body thump + noise crack + reverb tail
{
  const n = N(1.1);
  const x = new Float32Array(n); let ph = 0, ph2 = 0;
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const f = 38 + 90 * Math.exp(-t * 9);
    ph += (2 * Math.PI * f) / SR;
    ph2 += (2 * Math.PI * (160 * Math.exp(-t * 20) + 70)) / SR;
    const sub = Math.sin(ph) * Math.exp(-t * 3.2);
    const body = Math.sin(ph2) * Math.exp(-t * 14) * 0.6;
    const crack = rnd() * Math.exp(-t * 60) * 0.9;
    x[i] = Math.tanh((sub + body + crack) * 1.6);
  }
  save("impact.wav", reverb(x, 0.22, 0.9), 0.95);
}

// RISER: noise + detuned saws, pitch rising, filter opening, ends hard
{
  const n = N(0.72);
  const raw = new Float32Array(n); let p1 = 0, p2 = 0;
  for (let i = 0; i < n; i++) {
    const t = i / n;
    const f = 180 * Math.pow(6, t);
    p1 = (p1 + f / SR) % 1; p2 = (p2 + (f * 1.012) / SR) % 1;
    raw[i] = (p1 * 2 - 1) * 0.35 + (p2 * 2 - 1) * 0.35 + rnd() * 0.5;
  }
  const y = bandpass(raw, (t) => 400 + 7000 * t * t, 0.9);
  for (let i = 0; i < n; i++) { const t = i / n; y[i] *= Math.pow(t, 1.8); }
  save("riser.wav", y, 0.7);
}

// GLITCH: stuttered, bit-crushed buzz bursts
{
  const n = N(0.32);
  const x = new Float32Array(n); let hold = 0, ph = 0;
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const seg = Math.floor(t / 0.022);
    const on = ((seg * 7919) % 5) !== 0;
    ph += (2 * Math.PI * (220 + ((seg * 131) % 900))) / SR;
    if (i % 9 === 0) hold = Math.sign(Math.sin(ph)) * 0.6 + rnd() * 0.5;
    x[i] = on ? Math.round(hold * 6) / 6 : 0;
    x[i] *= Math.exp(-t * 6);
  }
  save("glitch.wav", x, 0.6);
}

// ZAP: electric crackle (random gated noise + high whine)
{
  const n = N(0.5);
  const x = new Float32Array(n); let ph = 0, gate = 1;
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    if (i % 240 === 0) gate = rnd() > -0.2 ? 1 : 0;
    ph += (2 * Math.PI * (2400 + 600 * Math.sin(t * 70))) / SR;
    x[i] = (rnd() * 0.8 * gate + Math.sin(ph) * 0.15) * Math.exp(-t * 5);
  }
  save("zap.wav", bandpass(x, () => 3200, 0.7), 0.5);
}

// SHIMMER: high sines with tremolo, soft attack, long fade
{
  const n = N(1.4);
  const x = new Float32Array(n);
  const freqs = [2093, 2637, 3136, 4186, 5274];
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    let s = 0;
    freqs.forEach((f, k) => { s += Math.sin(2 * Math.PI * f * t + k) * (0.5 + 0.5 * Math.sin(2 * Math.PI * (6 + k) * t)); });
    x[i] = s * Math.min(1, t * 12) * Math.exp(-t * 2.4) * 0.2;
  }
  save("shimmer.wav", reverb(x, 0.35, 0.8), 0.45);
}

// TICKS: fast tiny clicks (for text decoding)
{
  const n = N(0.6);
  const x = new Float32Array(n);
  for (let k = 0; k < 18; k++) {
    const at = N(k * 0.03);
    const f = 3000 + ((k * 977) % 2500);
    for (let j = 0; j < N(0.008) && at + j < n; j++) x[at + j] += Math.sin((2 * Math.PI * f * j) / SR) * Math.exp(-j / 60);
  }
  save("ticks.wav", x, 0.4);
}

// ---------- Phase 6 additions (UI + reaction kit) ----------

// add a decaying sine "pluck" into x at time `at` (s)
function pluck(x, at, f, len, decay, amp = 1, partials = [[1, 1]]) {
  const s = N(at);
  for (let j = 0; j < N(len) && s + j < x.length; j++) {
    const t = j / SR;
    let v = 0;
    for (const [mul, a] of partials) v += Math.sin(2 * Math.PI * f * mul * t) * a * Math.exp(-t * decay * mul);
    x[s + j] += v * amp * Math.min(1, t * 2000); // 0.5 ms attack: no click
  }
}

// POP: bubbly pitch drop + tiny transient (reaction stickers)
{
  const n = N(0.16);
  const x = new Float32Array(n); let ph = 0;
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    ph += (2 * Math.PI * (260 + 900 * Math.exp(-t * 45))) / SR;
    x[i] = Math.sin(ph) * Math.exp(-t * 28) * Math.min(1, t * 3000) + rnd() * Math.exp(-t * 900) * 0.3;
  }
  save("pop.wav", x, 0.8);
}

// CLICK: crisp UI click (badge in, small UI changes)
{
  const n = N(0.06);
  const x = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    x[i] = rnd() * Math.exp(-t * 700) * 0.6 + Math.sin(2 * Math.PI * 3800 * t) * Math.exp(-t * 180) * 0.5;
  }
  pluck(x, 0.012, 1900, 0.03, 220, 0.25);
  save("click.wav", bandpass(x, () => 3000, 0.8), 0.55);
}

// TYPING: keyboard clacks at a human, uneven rhythm (prompt pop-up). ~1.8 s, trim or loop in the edit.
{
  const n = N(1.8);
  const x = new Float32Array(n);
  let at = 0.02;
  while (at < 1.72) {
    const s = N(at);
    const amp = 0.55 + 0.45 * Math.abs(rnd());
    const thock = 150 + 60 * Math.abs(rnd());
    for (let j = 0; j < N(0.05) && s + j < n; j++) {
      const t = j / SR;
      x[s + j] += (rnd() * Math.exp(-t * 420) * 0.8 + Math.sin(2 * Math.PI * thock * t) * Math.exp(-t * 90) * 0.5) * amp;
    }
    at += 0.07 + 0.08 * Math.abs(rnd()) + (Math.abs(rnd()) > 0.9 ? 0.15 : 0); // little pauses like real typing
  }
  save("typing.wav", bandpass(x, () => 2200, 0.55), 0.5);
}

// ERROR: two soft descending buzzes ("nope") for bugs and fails
{
  const n = N(0.42);
  const x = new Float32Array(n);
  const tone = (start, f, len) => {
    let ph = 0;
    for (let j = 0; j < N(len); j++) {
      const t = j / SR;
      ph += (2 * Math.PI * f) / SR;
      const sq = Math.tanh(Math.sin(ph) * 3) + 0.3 * Math.sin(ph * 2);
      const env = Math.min(1, t * 300) * Math.min(1, (len - t) * 60);
      x[N(start) + j] += sq * env * 0.5;
    }
  };
  tone(0, 233, 0.15);
  tone(0.19, 175, 0.21);
  let lp = 0; // gentle low-pass so it is not harsh
  for (let i = 0; i < n; i++) { lp += 0.25 * (x[i] - lp); x[i] = lp; }
  save("error.wav", x, 0.6);
}

// DING: bell with inharmonic partials (correct answer, point scored)
{
  const x = new Float32Array(N(1.6));
  pluck(x, 0, 1320, 1.6, 3.2, 1, [[1, 1], [2.76, 0.45], [5.4, 0.22], [8.93, 0.1]]);
  save("ding.wav", reverb(x, 0.25, 0.8), 0.6);
}

// SUCCESS: quick rising major arpeggio ("it works!", winner)
{
  const x = new Float32Array(N(1.3));
  [1046.5, 1318.5, 1568, 2093].forEach((f, k) => pluck(x, k * 0.075, f, 0.9, 5, k === 3 ? 1 : 0.75, [[1, 1], [2, 0.25], [3, 0.08]]));
  save("success.wav", reverb(x, 0.3, 0.9), 0.6);
}

// SWIPE: short bright whoosh (small cards, lower third, quick moves)
{
  const n = N(0.32);
  const raw = new Float32Array(n);
  for (let i = 0; i < n; i++) raw[i] = rnd();
  const y = bandpass(raw, (t) => 1200 + 5200 * Math.sin(Math.PI * t), 2.2);
  for (let i = 0; i < n; i++) { const t = i / n; y[i] *= Math.pow(Math.sin(Math.PI * Math.pow(t, 0.55)), 2); }
  save("swipe.wav", y, 0.6);
}

// BEEP: clean timer beep (countdowns, scoreboard ticks)
{
  const x = new Float32Array(N(0.2));
  pluck(x, 0, 1046.5, 0.2, 9, 1, [[1, 1], [3, 0.08]]);
  save("beep.wav", x, 0.55);
}

// NOTIFY: soft two-note chime (prompt pop-up appears)
{
  const x = new Float32Array(N(0.9));
  pluck(x, 0, 1318.5, 0.6, 7, 0.8, [[1, 1], [2, 0.2]]);
  pluck(x, 0.09, 1975.5, 0.8, 6, 1, [[1, 1], [2, 0.2]]);
  save("notify.wav", reverb(x, 0.25, 0.6), 0.5);
}

// BOOM: deep cinematic hit with long tail (verdict / big reveal only)
{
  const n = N(2.4);
  const x = new Float32Array(n); let ph = 0;
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    ph += (2 * Math.PI * (30 + 60 * Math.exp(-t * 5))) / SR;
    const sub = Math.sin(ph) * Math.exp(-t * 1.6);
    const thump = rnd() * Math.exp(-t * 35) * 0.6;
    x[i] = Math.tanh((sub + thump) * 2.2);
  }
  save("boom.wav", reverb(x, 0.3, 1.2), 0.95);
}
