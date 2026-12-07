/**
 * KitDemo (6 s): a TECHNICAL reference for the kit and for code style, not a channel look.
 * Exercises: a 2.5D world with 5 planes (sky, skyline, lamps, stage, blurred foreground) on one camera; a hero that
 * lands on a preset spring (heavy: rigid, 0 % overshoot, lean + contact shadow lag + one seeded shake); a pip thrown
 * on an arc with follow-through (lively spring, trailing parts); MotionBlur on the fast frames only; a motivated
 * iris from the hero's dial into the world inside it; captions C (hook) → A (step-down) → B (key term); grain.
 * Every value is a pure function of t (seconds) on word anchors from words.ts.
 */
import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { BandMask } from "../lib/BandMask";
import { Captions, buildPages } from "../lib/Captions";
import { Grain } from "../lib/Grain";
import { MotionBlur, pxPerFrame, samplesFor, type Sampled } from "../lib/MotionBlur";
import { camArc, camera, handheld, plane, screenOf, shake, type Cam } from "../lib/camera";
import { E, FPS, arc, follow, lerp, mulberry32, seg, settle, step, type Pt } from "../lib/motion-kit";
import { THEME as TH } from "../lib/theme";
import { anchors } from "../lib/words";
import { VOICE_END, WORDS } from "./words";

export const KIT_DEMO_FRAMES = Math.round((VOICE_END + 0.05) * FPS);

// ---------------------------------------------------------------- timing (word anchors)
const A = anchors(WORDS, "demo/words.ts");
const T = { frame: A.s("frame"), time: A.s("time"), pictures: A.s("pictures") };
const LAND = T.frame; // the hero reads as landed on "frame"
const REL = LAND - Math.max(3 / FPS, settle("heavy") * 0.25); // released early (same lead as hit())
const PIP0 = T.time + 0.1; // the pip leaves the dial just after "time"
const IRIS0 = T.pictures - 0.15, IRIS_D = 0.6; // 36 f, the word lands inside it
const COVER = Math.hypot(1080, 1920) * 1.05;
const TAU = Math.PI * 2;

// ---------------------------------------------------------------- world A: a desk at night (world coords, rest cam)
const HERO: Pt = [540, 720];
const PIP_TO: Pt = [390, 330]; // ≥ 140 px from the edges, inside the title zone
const heroP = (t: number) => step(t - REL, "heavy");
const heroY = (t: number) => HERO[1] + lerp(-1350, 0, heroP(t));
const pipAt = (t: number, i: number) => arc(HERO, PIP_TO, follow(t, PIP0, i, 3 / FPS, "lively"), 0.3);

const camA = (t: number): Cam => {
  const c = camera(t, {
    x: [{ t: 0, v: 470 }, { t: 1.4, v: 515, ease: "out", pass: true }, { t: IRIS0, v: 560 }, { t: IRIS0 + IRIS_D, v: HERO[0], ease: "whipIn" }],
    y: [{ t: 0, v: 1060 }, { t: IRIS0, v: 930, ease: "out" }, { t: IRIS0 + IRIS_D, v: HERO[1], ease: "whipIn" }],
    zoom: [{ t: 0, v: 0.97 }, { t: IRIS0, v: 1.08, ease: "io" }, { t: IRIS0 + IRIS_D, v: 1.7, ease: "whipIn" }],
    rot: [{ t: 0, v: -1.2 }, { t: IRIS0, v: 0.4, ease: "io" }],
  });
  const [sx, sy] = shake("land", t, LAND + 0.08, 9, 0.3);
  return handheld({ ...c, x: c.x + sx, y: c.y + sy }, t, "camA");
};

const rnd = mulberry32(7);
const SKYLINE = Array.from({ length: 22 }, (_, i) => ({ x: -520 + i * 100 + rnd() * 30, w: 80 + rnd() * 70, h: 240 + rnd() * 380, win: rnd() }));
const LEAVES: [number, number, number, number][] = [[40, 1820, 220, -35], [190, 1950, 260, -12], [-60, 1660, 200, -60]];

const Hero: React.FC<{ t: number }> = ({ t }) => {
  const p = heroP(t);
  const minute = 40 + 30 * step(t - (T.time - 0.05), "snappy"); // a micro tick on "time"
  const sec = t * 90; // constant rpm: linear is right for a mechanism
  const hand = (deg: number, len: number, w: number, fill: string) => (
    <rect x={-w / 2} y={-len} width={w} height={len + 18} rx={w / 2} fill={fill} transform={`rotate(${deg})`} />
  );
  return (
    <g transform={`translate(${HERO[0]} ${heroY(t)}) rotate(${4 * (1 - p)})`}>
      <rect x={-20} y={240} width={40} height={222} fill="#26313B" />
      <rect x={-20} y={240} width={7} height={222} fill="#3B4C5A" />
      <path d="M-130 458 L130 458 L150 478 L-150 478 Z" fill="#1E272F" />
      <path d="M-130 458 L130 458" stroke="#4A5C69" strokeWidth={3} />
      <circle r={252} fill="#2A3742" />
      <path d="M-200 -150 A252 252 0 0 1 120 -222" fill="none" stroke="#526674" strokeWidth={4} />
      <circle r={236} fill="#1B242C" />
      <circle r={226} fill="#D8D0C1" />
      <circle cx={-7} cy={-9} r={214} fill="#F1ECE2" />
      {Array.from({ length: 60 }, (_, i) => (
        <line key={i} y1={-212} y2={i % 5 ? -200 : -182} stroke={i % 5 ? "#8C877C" : "#262D33"} strokeWidth={i % 5 ? 3 : 8} transform={`rotate(${i * 6})`} />
      ))}
      {hand(300, 118, 18, "#20272D")}
      {hand(minute, 172, 12, "#20272D")}
      {hand(sec, 190, 4, TH.accent)}
      <circle r={15} fill={TH.accent} />
      <circle r={6} fill="#20272D" />
    </g>
  );
};

const Pip: React.FC<{ t: number }> = ({ t }) => {
  if (t < T.time - 0.05) return null;
  const s = step(t - (T.time - 0.05), "snappy");
  const land = PIP0 + 0.32;
  return (
    <g>
      {[3, 2, 1].map((i) => { // follow-through: trailing parts on the same arc, later; gone once arrived
        const q = pipAt(t, i);
        return <circle key={i} cx={q.x} cy={q.y} r={30 * (1 - 0.18 * i)} fill={TH.accent} opacity={(1 - follow(t, PIP0, i, 3 / FPS, "lively")) * (0.55 - 0.12 * i)} />;
      })}
      {[0, 1].map((j) => {
        const k = E.out(seg(t, land + j * 0.08, land + j * 0.08 + 0.5));
        return k > 0 && k < 1 ? <circle key={j} cx={PIP_TO[0]} cy={PIP_TO[1]} r={30 * (1 + 1.6 * k)} fill="none" stroke={TH.accent} strokeWidth={4} opacity={0.6 * (1 - k)} /> : null;
      })}
      {(() => {
        const q = pipAt(t, 0);
        return (
          <g transform={`translate(${q.x} ${q.y}) scale(${s})`}>
            <circle r={30} fill="#B9832F" />
            <circle cx={-3} cy={-4} r={25} fill={TH.accent} />
            <circle cx={-9} cy={-10} r={7} fill={TH.light} />
          </g>
        );
      })()}
    </g>
  );
};

const SceneA: Sampled = ({ t }) => {
  const c = camA(t);
  const ps = follow(t, REL, 1, 2 / FPS, "heavy"); // contact shadow lags the body by 2 f
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
      <defs>
        <filter id="fgBlurA" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation={10} /></filter>
      </defs>
      <rect width={1080} height={1920} fill="#10171D" />
      <g transform={plane(c, 1)}>
        <rect x={-600} y={-600} width={2280} height={1300} fill="#10171D" />
        <rect x={-600} y={700} width={2280} height={300} fill="#131C23" />
        <rect x={-600} y={1000} width={2280} height={1500} fill="#172129" />
      </g>
      <g transform={plane(c, 0.75)}>
        {SKYLINE.map((b, i) => (
          <g key={i}>
            <rect x={b.x} y={1200 - b.h} width={b.w} height={b.h + 400} fill="#1B2630" />
            {b.win > 0.5 ? <rect x={b.x + b.w * 0.3} y={1240 - b.h} width={14} height={20} fill="#2C3A45" /> : null}
          </g>
        ))}
      </g>
      <g transform={plane(c, 0.4)}>
        {[170, 910].map((x) => (
          <g key={x}>
            <polygon points={`${x - 60},420 ${x + 60},420 ${x + 300},1240 ${x - 300},1240`} fill={TH.light} opacity={0.045} />
            <polygon points={`${x - 50},420 ${x + 50},420 ${x + 170},1240 ${x - 170},1240`} fill={TH.light} opacity={0.05} />
            <line x1={x} y1={-700} x2={x} y2={334} stroke="#0A0F12" strokeWidth={4} />
            <path d={`M${x - 30} 330 L${x + 30} 330 L${x + 86} 420 L${x - 86} 420 Z`} fill="#25333E" />
            <path d={`M${x - 30} 330 L${x - 86} 420`} stroke="#3E515F" strokeWidth={4} />
            <ellipse cx={x} cy={424} rx={34} ry={12} fill={TH.light} />
          </g>
        ))}
      </g>
      <g transform={plane(c, 0)}>
        <rect x={-500} y={1180} width={2080} height={420} fill="#4A3628" />
        {Array.from({ length: 17 }, (_, i) => (
          <line key={i} x1={540 + (i - 8) * 140} y1={1180} x2={540 + (i - 8) * 262} y2={1600} stroke="#3E2D21" strokeWidth={3} />
        ))}
        <ellipse cx={200} cy={1300} rx={330} ry={70} fill={TH.light} opacity={0.06} />
        <ellipse cx={200} cy={1300} rx={190} ry={40} fill={TH.light} opacity={0.07} />
        <ellipse cx={880} cy={1310} rx={300} ry={60} fill={TH.light} opacity={0.05} />
        <rect x={-500} y={1600} width={2080} height={70} fill="#2C2018" />
        <line x1={-500} y1={1601} x2={1580} y2={1601} stroke="#6E523D" strokeWidth={4} />
        <rect x={-500} y={1670} width={2080} height={800} fill="#0B0F12" />
        <rect x={-500} y={1670} width={2080} height={36} fill="#07090B" />
        <ellipse cx={612} cy={1206} rx={270} ry={26} fill="#000" opacity={0.22 * ps} />
        <ellipse cx={540} cy={1197} rx={175 * (0.5 + 0.5 * ps)} ry={16 * (0.5 + 0.5 * ps)} fill="#000" opacity={0.5 * ps} />
        <Hero t={t} />
        <Pip t={t} />
      </g>
      <g transform={plane(c, -0.35)} filter="url(#fgBlurA)">
        {LEAVES.map(([x, y, l, a], i) => (
          <ellipse key={i} cx={x} cy={y} rx={l * 0.32} ry={l} fill={i === 1 ? "#141C21" : "#090D10"} transform={`rotate(${a} ${x} ${y})`} />
        ))}
      </g>
    </svg>
  );
};

// ---------------------------------------------------------------- world B: inside the dial (the movement)
const gear = (r: number, n: number, depth = 0.1) => {
  const pts: string[] = [];
  for (let i = 0; i < n; i++) {
    const a = (i / n) * TAU, s = TAU / n;
    for (const [da, rr] of [[0, 1 - depth], [0.18, 1], [0.48, 1], [0.66, 1 - depth]] as const) {
      pts.push(`${(Math.cos(a + da * s) * r * rr).toFixed(1)},${(Math.sin(a + da * s) * r * rr).toFixed(1)}`);
    }
  }
  return `M${pts.join("L")}Z`;
};
const BIG = gear(250, 28), SMALL = gear(140, 16, 0.16), FG_GEAR = gear(420, 30);
const BIG_C: Pt = [470, 790], SMALL_C: Pt = [470 + 372 * Math.cos(-0.7), 790 + 372 * Math.sin(-0.7)];

const camB = (t: number): Cam =>
  handheld(camArc(t, { x: 610, y: 820, zoom: 1.5, rot: 2 }, { x: 540, y: 960, zoom: 1, rot: 0 }, IRIS0, 2.6, 0.2, "out"), t, "camB");

const Wheel: React.FC<{ c: Pt; path: string; r: number; deg: number; holes: number }> = ({ c, path, r, deg, holes }) => (
  <g transform={`translate(${c[0]} ${c[1]}) rotate(${deg})`}>
    <path d={path} fill="#2C6963" transform="translate(6 8)" opacity={0.5} />
    <path d={path} fill="#3D8880" />
    <circle r={r * 0.8} fill="#347A73" />
    {Array.from({ length: holes }, (_, i) => (
      <circle key={i} cx={Math.cos((i / holes) * TAU) * r * 0.48} cy={Math.sin((i / holes) * TAU) * r * 0.48} r={r * 0.2} fill="#0B1A1D" />
    ))}
    <circle r={r * 0.17} fill="#5BAFA5" />
    <circle r={r * 0.07} fill="#C9473E" />
  </g>
);

const SceneB: Sampled = ({ t }) => {
  const c = camB(t);
  const big = t * 24; // linear: constant rpm
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
      <defs>
        <filter id="fgBlurB" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation={12} /></filter>
      </defs>
      <rect width={1080} height={1920} fill="#0A181B" />
      <g transform={plane(c, 0.85)}>
        {Array.from({ length: 13 }, (_, i) => <circle key={i} cx={540} cy={820} r={140 + i * 120} fill="none" stroke="#11262A" strokeWidth={3} />)}
      </g>
      <g transform={plane(c, 0.5)}>
        <circle cx={540} cy={820} r={690} fill="none" stroke="#163033" strokeWidth={14} />
        {Array.from({ length: 72 }, (_, i) => (
          <line key={i} x1={540} y1={820 - 610} x2={540} y2={820 - (i % 6 ? 640 : 670)} stroke="#1C393B" strokeWidth={5} transform={`rotate(${i * 5} 540 820)`} />
        ))}
      </g>
      <g transform={plane(c, 0)}>
        <path d="M-500 1235 L1580 1235 L1580 2500 L-500 2500 Z" fill="#0F2427" />
        <line x1={-500} y1={1236} x2={1580} y2={1236} stroke="#2A5552" strokeWidth={4} />
        {([[180, 1420], [330, 1720], [760, 1560], [600, 1860]] as Pt[]).map(([x, y], i) => (
          <g key={i} transform={`translate(${x} ${y})`}>
            <circle r={26} fill="#1D3D3C" />
            <circle r={22} fill="#2A4F4D" />
            <line x1={-15} y1={0} x2={15} y2={0} stroke="#0F2427" strokeWidth={5} transform={`rotate(${30 + i * 50})`} />
          </g>
        ))}
        <g transform={`translate(255 430) rotate(${38 * Math.sin(TAU * 1.1 * t)})`}>
          <circle r={112} fill="none" stroke="#2C6963" strokeWidth={16} />
          <circle r={112} fill="none" stroke="#4E9C93" strokeWidth={6} />
          {[0, 120, 240].map((a) => <line key={a} x1={0} y1={0} x2={0} y2={-104} stroke="#3D8880" strokeWidth={8} transform={`rotate(${a})`} />)}
          <circle r={12} fill="#C9473E" />
        </g>
        <Wheel c={BIG_C} path={BIG} r={250} deg={big} holes={5} />
        <Wheel c={SMALL_C} path={SMALL} r={140} deg={-big * (28 / 16) + 6} holes={4} />
      </g>
      <g transform={plane(c, -0.3)} filter="url(#fgBlurB)">
        <path d={FG_GEAR} fill="#061113" transform={`translate(1130 1950) rotate(${-t * 10})`} />
      </g>
    </svg>
  );
};

// ---------------------------------------------------------------- the cut: iris from the hero's dial
const Body: React.FC<{ t: number }> = ({ t }) => {
  if (t < IRIS0) {
    const scr = (q: Pt) => (u: number): Pt => { const s = screenOf(camA(u), 0, q); return [s.x, s.y]; };
    const hero = pxPerFrame((u) => scr([HERO[0], heroY(u)])(u), t);
    const pip = t >= PIP0 ? pxPerFrame((u) => { const q = pipAt(u, 0); return scr([q.x, q.y])(u); }, t) : 0;
    return <MotionBlur t={t} S={SceneA} samples={samplesFor(Math.max(hero, pip))} />;
  }
  if (t >= IRIS0 + IRIS_D) return <SceneB t={t} />;
  const k = E.io(seg(t, IRIS0, IRIS0 + IRIS_D));
  const o = screenOf(camA(t), 0, HERO);
  const r = 6 * Math.pow(COVER / 6, k); // exponential: constant perceived speed
  return (
    <>
      <SceneA t={t} />
      <AbsoluteFill style={{ clipPath: `circle(${r}px at ${o.x}px ${o.y}px)` }}>
        <SceneB t={t} />
      </AbsoluteFill>
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        <circle cx={o.x} cy={o.y} r={r} fill="none" stroke={TH.light} strokeWidth={4} opacity={0.85} />
      </svg>
    </>
  );
};

const PAGES = buildPages(WORDS, [["C", "Every frame is math"], ["C", "Time goes in"], "Pictures come out", "The camera moves", ["B", "through real *depth*"]]);

export const KitDemo: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  return (
    <AbsoluteFill style={{ background: TH.bg }}>
      <BandMask>
        <Body t={t} />
      </BandMask>
      <Grain t={t} opacity={0.1} />
      <Captions t={t} pages={PAGES} th={TH} terms={{ depth: TH.accent }} />
    </AbsoluteFill>
  );
};
