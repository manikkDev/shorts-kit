/**
 * Sub-frame motion blur for SVG/DOM scenes (research/04 §1.8, no install). The scene is rendered `samples` times
 * at times spread over the shutter; layer i has opacity 1/(i+1), so every sample weighs exactly 1/samples.
 * Rules: (a) the scene paints its own opaque background (every sample is a full frame);
 *        (b) any id whose content depends on t (clipPath, mask, gradient, filter) must be made with sid(base, sub),
 *            or every sample reuses sample 0's clip;
 *        (c) cost is x samples: only on frames faster than ~30 px/frame (samplesFor), never around a ThreeCanvas.
 */
import React from "react";
import { AbsoluteFill } from "remotion";
import { FPS, type Pt } from "./motion-kit";

export type Sampled = React.FC<{ t: number; sub?: number }>;

/** per-sample id: <clipPath id={sid("iris", sub)}> ... clipPath={`url(#${sid("iris", sub)})`} */
export const sid = (base: string, sub?: number) => `${base}-s${sub ?? 0}`;

/** Screen speed of a point in px/frame: pxPerFrame((t) => [x(t), y(t)], t) */
export const pxPerFrame = (pos: (t: number) => Pt, t: number) => {
  const a = pos(t), b = pos(t - 1 / FPS);
  return Math.hypot(a[0] - b[0], a[1] - b[1]);
};

/** 1 (sharp) up to 30 px/frame, else about one sample per 4 px of smear, 4..10. */
export const samplesFor = (pxPerFrame: number, shutter = 0.5) =>
  pxPerFrame <= 30 ? 1 : Math.min(10, Math.max(4, Math.ceil((pxPerFrame * shutter) / 4)));

/** shutter in frames: 0.5 = 180° (default), up to 1.0 for whips. */
export const MotionBlur: React.FC<{ t: number; S: Sampled; samples: number; shutter?: number }> = ({ t, S, samples, shutter = 0.5 }) =>
  samples <= 1 ? (
    <S t={t} />
  ) : (
    <>
      {Array.from({ length: samples }, (_, i) => (
        <AbsoluteFill key={i} style={{ opacity: 1 / (i + 1) }}>
          <S t={t + (((i + 0.5) / samples - 0.5) * shutter) / FPS} sub={i} />
        </AbsoluteFill>
      ))}
    </>
  );
