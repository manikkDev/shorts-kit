/**
 * The ONE theme object every component reads. Palette slots are filled from the channel's brand.json by import:
 *   import brand from "../../../brand.json";            // channel root (tsconfig has resolveJsonModule)
 *   export const TH = themeFrom(brand);                   // unknown palette keys throw (catches typos)
 * Colour = meaning: ≤ 3 accents per short, each with one job written in PLAN.md. No pure #000 / #FFF backgrounds.
 *
 * Fonts load LOCALLY from public/fonts (offline renders work; Google at render time does not). A channel adds a
 * font with loadFont("Source Serif 4", "SourceSerif4-Variable.woff2", { weight: "200 900" }) and its OFL file.
 */
import { useEffect, useState } from "react";
import { cancelRender, continueRender, delayRender, staticFile } from "remotion";

// ---------------------------------------------------------------- fonts
const pending: Promise<unknown>[] = [];
let loaded = 0;
/** Register a font file from public/fonts and hold the render until it is ready. Returns the family name. */
export const loadFont = (family: string, file: string, descriptors?: FontFaceDescriptors) => {
  if (typeof document === "undefined") return family;
  const h = delayRender(`font ${family}`);
  const face = new FontFace(family, `url("${staticFile(`fonts/${file}`)}")`, descriptors);
  pending.push(
    face.load().then(
      () => { document.fonts.add(face); loaded++; continueRender(h); },
      (e) => cancelRender(e),
    ),
  );
  return family;
};
/** For components that MEASURE text (captions): re-render once fonts are in, and hold the frame until then. */
export const useFontsReady = () => {
  const [ready, setReady] = useState(() => loaded === pending.length);
  const [h] = useState(() => (ready ? null : delayRender("measure after fonts")));
  useEffect(() => { if (!ready) Promise.all(pending).then(() => setReady(true)); }, [ready]);
  useEffect(() => { if (ready && h !== null) continueRender(h); }, [ready, h]);
  return ready;
};

/** Inter variable (wght 100-900, OFL): captions A-C and titles. */
export const SANS = loadFont("Inter", "Inter-Variable.woff2", { weight: "100 900" });

// ---------------------------------------------------------------- theme
export type Theme = {
  // world values, back → front (OKLCH L: background 0.08-0.20, mid set 0.20-0.35, hero 0.40-0.75)
  bg: string; bg2: string; mid: string; edge: string;
  ink: string; inkSoft: string;
  accent: string; accent2: string; accent3: string; // one meaning each
  light: string; shadow: string; // the one key light; neutral one-direction shadow
  capInk: string; capDim: string; capStroke: string; // caption systems A-C (stroke = the scene's deepest tone)
  paper: string; paperInk: string; paperStrip: string; // caption system D and paper worlds
  sans: string; serif: string; // font families (loaded with loadFont)
};
type PaletteKey = Exclude<keyof Theme, "sans" | "serif">;

/** Neutral defaults for the kit demo only. Every channel overrides the palette from brand.json. */
export const THEME: Theme = {
  bg: "#0F1418", bg2: "#16202A", mid: "#22303B", edge: "#3A4C59",
  ink: "#F4F1EA", inkSoft: "#A9B4BC",
  accent: "#F2B45A", accent2: "#5FC4B8", accent3: "#E5574B",
  light: "#FFE3B0", shadow: "rgba(0,0,0,0.45)",
  capInk: "#FFFFFF", capDim: "#B4BEC6", capStroke: "#070A0C",
  paper: "#E9DCC2", paperInk: "#3B2F25", paperStrip: "#DBCDB2",
  sans: SANS, serif: "Georgia, 'Times New Roman', serif", // vendor Source Serif 4 or Literata for system D
};

export type Brand = { palette?: Partial<Record<string, string>>; fonts?: { sans?: string; serif?: string } };
/** Theme from brand.json: palette keys must be Theme slots; fonts are family names already loaded with loadFont. */
export const themeFrom = (brand: Brand, base: Theme = THEME): Theme => {
  const out: Theme = { ...base };
  for (const [k, v] of Object.entries(brand.palette ?? {})) {
    if (!(k in base) || k === "sans" || k === "serif") throw new Error(`brand.json: unknown palette slot "${k}"`);
    if (v) out[k as PaletteKey] = v;
  }
  if (brand.fonts?.sans) out.sans = brand.fonts.sans;
  if (brand.fonts?.serif) out.serif = brand.fonts.serif;
  return out;
};
