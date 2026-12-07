/**
 * 2.5D camera rig (research/04 §1.7): ONE camera, many depth planes. A camera is the world point at screen centre.
 * Depth d: 0 = focus plane (the hero), 0.3-0.8 = background, 1 = sky (never moves), negative = foreground
 * (moves faster than the camera, blurred, only while the camera moves). 4-6 planes, neighbours differ by ≥ 0.15.
 * Layers are drawn in world coordinates designed for the rest camera {540, 960, zoom 1}.
 */
import { noise2D } from "@remotion/noise";
import { E, arc, kf, lerp, noiseDrift, seg, type EaseName, type Key, type Pt } from "./motion-kit";

export const W = 1080, H = 1920, CX = W / 2, CY = H / 2;
export type Cam = { x: number; y: number; zoom: number; rot: number };
export const REST: Cam = { x: CX, y: CY, zoom: 1, rot: 0 };

/** Keyed camera (kf tracks; missing tracks stay at rest). Push/pull 2-4 s on io; after a cut start already moving. */
export const camera = (t: number, K: { x?: Key[]; y?: Key[]; zoom?: Key[]; rot?: Key[] }): Cam => ({
  x: K.x ? kf(t, K.x) : CX,
  y: K.y ? kf(t, K.y) : CY,
  zoom: K.zoom ? kf(t, K.zoom) : 1,
  rot: K.rot ? kf(t, K.rot) : 0,
});

/** Travel between two framings on an arc (any move > 300 px). Zoom changes exponentially (constant perceived speed). */
export const camArc = (t: number, a: Cam, b: Cam, t0: number, d: number, bow = 0.15, curve: EaseName = "io"): Cam => {
  const k = E[curve](seg(t, t0, t0 + d));
  const p = arc([a.x, a.y], [b.x, b.y], k, bow);
  return { x: p.x, y: p.y, zoom: a.zoom * Math.pow(b.zoom / a.zoom, k), rot: lerp(a.rot, b.rot, k) };
};

/** Handheld life on top of any camera: seeded noise, never periodic. px ≤ 6 keeps holds readable. */
export const handheld = (c: Cam, t: number, seed = "cam", px = 4): Cam => ({
  x: c.x + noiseDrift(seed + "x", t, px),
  y: c.y + noiseDrift(seed + "y", t, px * 0.75),
  zoom: c.zoom * (1 + 0.004 * noiseDrift(seed + "z", t, 1, 0.2)),
  rot: c.rot + noiseDrift(seed + "r", t, 0.15),
});

/** Impact shake [dx, dy] px: trauma decays as (1-k)^2 over d s; one seed per hit, so no two shakes match. ≤ 2 per short. */
export const shake = (seed: string, t: number, t0: number, amp = 10, d = 0.35): [number, number] => {
  if (t < t0 || t > t0 + d) return [0, 0];
  const tr = (1 - (t - t0) / d) ** 2;
  return [amp * tr * noise2D(seed + "x", t * 11, 0), amp * tr * noise2D(seed + "y", t * 11, 3)];
};

const planeParts = (c: Cam, d: number) => {
  const f = 1 - d;
  return { f, z: 1 + (c.zoom - 1) * f, r: c.rot * f, ox: CX + (c.x - CX) * f, oy: CY + (c.y - CY) * f };
};
/** SVG transform for a plane at depth d: <g transform={plane(cam, 0.75)}>...</g> */
export const plane = (c: Cam, d: number) => {
  const { z, r, ox, oy } = planeParts(c, d);
  return `translate(${CX} ${CY}) rotate(${r}) scale(${z}) translate(${-ox} ${-oy})`;
};
/** The same for a DOM layer (photos via <Img>): style={{ transform: planeCss(cam, d), transformOrigin: "0 0" }} */
export const planeCss = (c: Cam, d: number) => {
  const { z, r, ox, oy } = planeParts(c, d);
  return `translate(${CX}px, ${CY}px) rotate(${r}deg) scale(${z}) translate(${-ox}px, ${-oy}px)`;
};
/** Where a world point of plane d lands on screen (aim match cuts, iris centres, edge checks). */
export const screenOf = (c: Cam, d: number, p: Pt) => {
  const { z, r, ox, oy } = planeParts(c, d);
  const a = (r * Math.PI) / 180, dx = (p[0] - ox) * z, dy = (p[1] - oy) * z;
  return { x: CX + dx * Math.cos(a) - dy * Math.sin(a), y: CY + dx * Math.sin(a) + dy * Math.cos(a), scale: z };
};

// ---------------------------------------------------------------- simple 3D projection (no three.js)
/** Orbit camera for flat 3D diagrams: yaw about the vertical axis, elevation e (looking down), perspective dist.
 *  World y is DOWN. scale = px per world unit, (cx, cy) = screen point of the origin. From the bank-card short. */
export type Cam3 = { yaw: number; e: number; dist: number; scale: number; cx: number; cy: number };
export type P3 = [number, number, number];
export const project3 = (p: P3, c: Cam3) => {
  const [x, y, z] = p;
  const x1 = x * Math.cos(c.yaw) + z * Math.sin(c.yaw);
  const z1 = -x * Math.sin(c.yaw) + z * Math.cos(c.yaw);
  const Y = y * Math.cos(c.e) + z1 * Math.sin(c.e);
  const d = z1 * Math.cos(c.e) - y * Math.sin(c.e); // depth toward the camera: sort by it
  const k = c.dist / Math.max(0.3, c.dist - d);
  return { X: c.cx + c.scale * x1 * k, Y: c.cy + c.scale * Y * k, k, d };
};
/** SVG path through projected 3D points. */
export const path3 = (pts: P3[], c: Cam3, close = false) =>
  pts.map((p, i) => { const q = project3(p, c); return `${i ? "L" : "M"}${q.X.toFixed(1)} ${q.Y.toFixed(1)}`; }).join("") + (close ? "Z" : "");
