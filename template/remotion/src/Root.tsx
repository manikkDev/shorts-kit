/**
 * Register compositions here. A short lives in src/shorts/<slug>/ and adds ONE line per composition:
 *   <Composition id="BankCard" component={BankCardShort} durationInFrames={BANK_FRAMES} fps={60} width={1080} height={1920} />
 * Keep KitDemo: it is the smoke test for the kit (npx remotion still src/index.ts KitDemo out/kd.png --frame=60).
 */
import React from "react";
import { Composition } from "remotion";
import { KIT_DEMO_FRAMES, KitDemo } from "./demo/KitDemo";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="KitDemo" component={KitDemo} durationInFrames={KIT_DEMO_FRAMES} fps={60} width={1080} height={1920} />
  </>
);
