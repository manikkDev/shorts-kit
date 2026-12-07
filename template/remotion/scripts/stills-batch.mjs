// Render several still frames with ONE browser (stills.ps1 used to start a new browser + CLI process per frame).
// Usage (from remotion/): node scripts/stills-batch.mjs <bundleDir> <Comp> <outDir> <scale> <f1,f2,...>
// Writes <outDir>/f<frame>.png. The Node API ignores remotion.config.ts, so the GPU setting is repeated here.
import { openBrowser, renderStill, selectComposition } from "@remotion/renderer";
import path from "node:path";

const [bundle, comp, outDir, scaleArg, framesArg] = process.argv.slice(2);
if (!framesArg) throw new Error("usage: stills-batch.mjs <bundleDir> <Comp> <outDir> <scale> <f1,f2,...>");
const serveUrl = path.resolve(bundle);
const scale = Number(scaleArg);
const frames = framesArg.split(",").map(Number);
if (!(scale > 0) || frames.some((f) => !Number.isInteger(f) || f < 0)) throw new Error(`bad scale or frames: ${scaleArg} ${framesArg}`);

const chromiumOptions = { gl: "angle" }; // same as Config.setChromiumOpenGlRenderer('angle'): RTX 3060 for Three.js
const browser = await openBrowser("chrome", { chromiumOptions });
try {
  const composition = await selectComposition({ serveUrl, id: comp, puppeteerInstance: browser, chromiumOptions, logLevel: "error" });
  for (const frame of frames) {
    const t0 = Date.now();
    const output = path.resolve(outDir, `f${frame}.png`);
    await renderStill({ serveUrl, composition, frame, output, scale, puppeteerInstance: browser, chromiumOptions, overwrite: true, logLevel: "error" });
    console.log(`f${frame} ${((Date.now() - t0) / 1000).toFixed(1)}s`);
  }
} finally {
  await browser.close({ silent: true });
}
