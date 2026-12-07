# Shorts Remotion template

1080 × 1920, 60 fps. Remotion pinned to **4.0.547** (exact versions in `package-lock.json`). The playbook is
`claude/skills/shorts-kit/references/build-render.md`; every number is in `references/house-numbers.md`.

## A channel uses it
1. Copy this folder to `$SHORTS_HOME/<Channel>/remotion/` (without `node_modules`, `out`, `build*`).
2. `npm ci` inside it (≈ 310 MB; the first `still`/`render` also fetches Chrome Headless Shell, ≈ 130 MB;
   on a fresh machine run `npx remotion browser ensure` once). No global installs.
3. `npx tsc --noEmit` must pass, then `node scripts/check-kit.mjs` must print `kit OK`.
4. Theme: in the short, `import brand from "../../../brand.json"` and `themeFrom(brand)` (`src/lib/theme.ts`).
   Palette keys must be Theme slots (unknown keys throw). Fonts live in `public/fonts/` (+ their OFL file) and load
   with `loadFont()`; Inter (variable) ships with the template.

## Where things go
```
src/index.ts               registerRoot (do not touch)
src/Root.tsx               one <Composition> line per short (+ KitDemo, the kit smoke test)
src/lib/                   the house library: import, never copy-and-edit per short
  motion-kit.ts            curves E.*, kf keyframes (pass keys), springPreset, arc, follow, anticipate, noiseDrift, q6
  motion.ts                closed-form springs (step, hit, track, indicator, win) - work at sub-frame t
  camera.ts                camera(), camArc, handheld, shake, plane/planeCss (parallax), screenOf, project3 (flat 3D)
  MotionBlur.tsx           sub-frame blur: MotionBlur, samplesFor, pxPerFrame, sid() for per-sample ids
  Captions.tsx             systems A|B|C|D from pages built by hand (buildPages)
  BandMask.tsx Grain.tsx   caption-band dimming; grain re-seeded at 12 fps
  words.ts theme.ts        Word type + anchors(); the Theme, loadFont, useFontsReady
src/shorts/<slug>/         ONE folder per short: words.ts (generated), core.ts (T anchors), scenes, <Name>Short.tsx
src/demo/                  KitDemo: the reference for code style (delete nothing here)
public/                    fonts/, sfx/ (node scripts/gen-sfx.mjs), per-short assets in public/<slug>/
scripts/                   stills-batch.mjs (one browser, many stills), gen-sfx.mjs, check-kit.mjs
```

## Register a short
```tsx
// src/Root.tsx
import { BankCardShort, BANK_FRAMES } from "./shorts/bank-card/BankCardShort";
<Composition id="BankCard" component={BankCardShort} durationInFrames={BANK_FRAMES} fps={60} width={1080} height={1920} />
```
`BANK_FRAMES = Math.round((VOICE_END + tail) * 60)` from the short's `words.ts`; ids are PascalCase, no spaces.

## Stills and renders (always through the kit's RAM guard)
- Stills: `python "$SHORTS_KIT/tools/stills.py" --comp BankCard --frames 0,60,130 --name hook --project remotion`
  (bundles once to `build2/`, renders in one browser with `scripts/stills-batch.mjs`, writes `out/stills/<name>/`
  and a sheet). Quick single still: `npx remotion still src/index.ts KitDemo out/kd.png --frame=60`.
- Video: `python "$SHORTS_KIT/tools/render_chunks.py" --comp BankCard --frames 3060 --out out/bank-card-v1.mp4`
  (chunks of 90 frames, fresh process each, ffmpeg join). Never `npx remotion render` of a whole short directly.
- Studio for looking only: `npm run dev`.
