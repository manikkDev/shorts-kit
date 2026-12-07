/**
 * Keeps the caption band calm: everything inside dims to `dim` (default 25 %) between y 1080 and 1220, with soft
 * ramps from y 900 and to y 1400 (house-numbers: caption band centre y 1150, bottom ≤ 1250).
 * It works by alpha, so put an opaque, dark (or paper) base UNDER it: <AbsoluteFill style={{background: th.bg}}>.
 * Works for SVG, DOM and ThreeCanvas children. Wrap the art only, never the captions.
 */
import React from "react";
import { AbsoluteFill } from "remotion";

export const BAND = { centre: 1150, top: 1080, bottom: 1220, rampTop: 900, rampBottom: 1400, maxBottom: 1250, maxWidth: 700 } as const;

export const BandMask: React.FC<{ dim?: number; children: React.ReactNode }> = ({ dim = 0.25, children }) => {
  const a = `rgba(0,0,0,${dim})`;
  const g = `linear-gradient(to bottom, #000 0px, #000 ${BAND.rampTop}px, ${a} ${BAND.top}px, ${a} ${BAND.bottom}px, #000 ${BAND.rampBottom}px, #000 1920px)`;
  return <AbsoluteFill style={{ maskImage: g, WebkitMaskImage: g }}>{children}</AbsoluteFill>;
};
