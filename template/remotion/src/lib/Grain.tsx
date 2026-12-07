/**
 * Film grain over everything (overlay, 0.08-0.12). Re-seeded at 12 fps (every 5th frame at 60 fps): static grain over a
 * moving camera reads as dirt on the screen, no grain brings back banding after YouTube's re-encode. Draw it OUTSIDE
 * MotionBlur and under the captions.
 */
import React from "react";

export const Grain: React.FC<{ t: number; opacity?: number }> = ({ t, opacity = 0.1 }) => (
  <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, mixBlendMode: "overlay", pointerEvents: "none" }}>
    <filter id="kitGrain" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency={0.82} numOctaves={2} seed={Math.floor(Math.max(0, t) * 12)} stitchTiles="stitch" />
      <feColorMatrix type="saturate" values="0" />
    </filter>
    <rect width={1080} height={1920} filter="url(#kitGrain)" opacity={opacity} />
  </svg>
);
