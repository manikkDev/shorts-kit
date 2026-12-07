/**
 * House captions, four systems (research/04 §3, playbook captions.md, geometry in house-numbers "Captions"/"Layout").
 *   A "Ink line"      default: Inter 800, 72 px (shrinks to fit 700 px, min 56), stroke in the deepest tone, one line.
 *   B "Key-term lift" A + one marked word per page in its meaning colour with a 6 px underline drawn on in 10 f.
 *   C "Hook headline" 0-3 s only: 110-130 px, weight 900, ≤ 2 lines; the first page after it steps down to A
 *                     with a 12 f io scale transform (same font, same band: not a style swap).
 *   D "Paper"         serif ink on paper worlds, no stroke, optional flat strip.
 * Common: fixed band centre y 1150 (bottom ≤ 1250), symmetric about x 540, WHOLE page laid out from its first word,
 * active word = colour only (no weight/size/box/bounce, so no layout shift), hard cuts between pages, a page holds
 * through pauses < 0.7 s, soft 4 f entry only after real silence. Pages are written by hand from words.ts:
 *
 *   const PAGES = buildPages(WORDS, [["C", "Your bank card"], ["C", "has no battery"], "So how does it talk", ...]);
 *   <Captions t={t} pages={PAGES} th={TH} system="A" terms={{ field: TH.accent2 }} hide={[[12.1, 14.3]]} />
 *
 * Page text must equal the words (punctuation optional at the end of a word). Mark the B key term as *field*.
 * A page entry is a string (uses the `system` prop) or [system, text]. Mismatches throw: the render fails loudly.
 */
import React from "react";
import { AbsoluteFill } from "remotion";
import { BAND } from "./BandMask";
import { E, lerp, seg } from "./motion-kit";
import { useFontsReady, type Theme } from "./theme";
import { clean, type Word } from "./words";

export type CaptionSystem = "A" | "B" | "C" | "D";
export type Page = { words: Word[]; s: number; e: number; key: number; sys?: CaptionSystem };

const strip = (w: string) => clean(w.replace(/\*/g, ""));
export const buildPages = (words: Word[], texts: (string | [CaptionSystem, string])[]): Page[] => {
  const out: Page[] = [];
  let i = 0;
  for (const entry of texts) {
    const [sys, text] = typeof entry === "string" ? [undefined, entry] : entry;
    const want = text.split(/\s+/).filter(Boolean);
    const ws = want.map((tok) => {
      const w = words[i++];
      if (!w) throw new Error(`captions: ran out of words at page "${text}"`);
      if (strip(tok) !== clean(w.w)) throw new Error(`captions: page "${text}": "${tok}" != spoken "${w.w}"`);
      return w;
    });
    out.push({ words: ws, s: Math.max(0, ws[0].s), e: ws[ws.length - 1].e, key: want.findIndex((x) => x.includes("*")), sys });
  }
  if (i !== words.length) throw new Error(`captions: ${words.length - i} words not on any page`);
  return out;
};

// drop full stops, end commas, colons and semicolons (keep … and ?); voice-only CAPS go back to sentence case
const show = (w: string) => {
  const x = w.replace(/[.,:;]$/, "");
  return x.length > 3 && x === x.toUpperCase() && /[A-Z]/.test(x) ? x.toLowerCase() : x;
};

const GAP = 0.26; // word gap in em
let ctx: CanvasRenderingContext2D | null = null;
/** rendered width of one row of words (flex gap + letter-spacing included) */
const rowW = (ws: string[], size: number, weight: number, family: string, track: number) => {
  ctx = ctx ?? document.createElement("canvas").getContext("2d")!;
  ctx.font = `${weight} ${size}px ${family}`;
  const chars = ws.reduce((n, w) => n + w.length, 0);
  return ws.reduce((s, w) => s + ctx!.measureText(w).width, 0) + size * GAP * (ws.length - 1) + size * track * chars;
};
/** largest size in [min, max] that fits `width` */
const fit = (ws: string[], max: number, min: number, weight: number, family: string, track: number, width: number = BAND.maxWidth) =>
  Math.max(min, Math.min(max, (max * width) / rowW(ws, max, weight, family, track)));

type Look = { size: number; weight: number; track: number; family: string; lines: string[][]; lh: number };
const lookOf = (sys: CaptionSystem, ws: string[], th: Theme): Look => {
  if (sys === "C") {
    const one = fit(ws, 130, 0, 900, th.sans, -0.02);
    if (one >= 110 || ws.length < 2) return { size: Math.max(110, one), weight: 900, track: -0.02, family: th.sans, lines: [ws], lh: 1.02 };
    let best = 1, bestW = Infinity; // balanced two-line split
    for (let j = 1; j < ws.length; j++) {
      const w = Math.max(rowW(ws.slice(0, j), 100, 900, th.sans, -0.02), rowW(ws.slice(j), 100, 900, th.sans, -0.02));
      if (w < bestW) [best, bestW] = [j, w];
    }
    const size = Math.max(110, Math.min(130, (100 * BAND.maxWidth) / bestW)); // shortcut: a hook that overflows at 110 px needs fewer words
    return { size, weight: 900, track: -0.02, family: th.sans, lines: [ws.slice(0, best), ws.slice(best)], lh: 1.02 };
  }
  if (sys === "D") return { size: fit(ws, 70, 56, 600, th.serif, 0), weight: 600, track: 0, family: th.serif, lines: [ws], lh: 1.15 };
  return { size: fit(ws, 72, 56, 800, th.sans, -0.005), weight: 800, track: -0.005, family: th.sans, lines: [ws], lh: 1.1 };
};

export const Captions: React.FC<{
  t: number;
  pages: Page[];
  th: Theme;
  system?: CaptionSystem; // default for pages without their own
  terms?: Record<string, string>; // B: key word (cleaned) → meaning colour; default th.accent
  paperStrip?: boolean; // D: flat strip behind the line when art passes under the band
  hide?: [number, number][]; // windows where a big title shows the same words
}> = ({ t, pages, th, system = "A", terms = {}, paperStrip = false, hide = [] }) => {
  useFontsReady(); // widths are measured: wait for the real font
  if (hide.some(([a, b]) => t >= a && t < b)) return null;
  const idx = pages.findIndex((p, k) => {
    const next = pages[k + 1];
    const end = next && next.s - p.e < 0.7 ? next.s - 0.05 : p.e + 0.3;
    return t >= p.s - 0.05 && t < end;
  });
  if (idx < 0) return null;
  const p = pages[idx], prev = pages[idx - 1], next = pages[idx + 1];
  const sys = p.sys ?? system;
  const texts = p.words.map((w) => show(w.w));
  const look = lookOf(sys, texts, th);

  // C → A step-down: the first page after a hook page arrives at hook size/weight and settles in 12 f (io)
  const { size, weight } = look;
  let scale = 1; // a transform, so nothing re-lays out; capped so the line never passes 900 px
  if (prev && (prev.sys ?? system) === "C" && sys !== "C") {
    const s0 = Math.max(1, Math.min(120 / size, 900 / rowW(texts, size, weight, look.family, look.track)));
    scale = lerp(s0, 1, E.io(seg(t, p.s - 0.05, p.s - 0.05 + 12 / 60)));
  }
  // soft entry only after real silence (≥ 0.7 s); frame 0 is the loop point, so no fade there
  const afterSilence = prev ? p.s - prev.e >= 0.7 : p.s > 0.05;
  const kIn = afterSilence ? E.out(seg(t, p.s - 0.05, p.s - 0.05 + 4 / 60)) : 1;
  const kOut = next && next.s - p.e < 0.7 ? 1 : 1 - seg(t, p.e + 0.3 - 3 / 60, p.e + 0.3);

  const paper = sys === "D";
  const ink = paper ? th.paperInk : th.capInk;
  const dim = paper ? `color-mix(in srgb, ${th.paperInk} 55%, transparent)` : th.capDim;
  const h = look.lines.length * size * look.lh;
  const centre = Math.min(BAND.centre, BAND.maxBottom - h / 2); // two hook lines grow upward, never past y 1250
  let wi = 0;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: 0, right: 0, top: centre, transform: `translateY(calc(-50% + ${(1 - kIn) * 10}px))`, display: "flex", justifyContent: "center", opacity: kIn * kOut }}>
        <div
          style={{
            display: "flex", flexDirection: "column", alignItems: "center", transform: `scale(${scale})`,
            padding: paper && paperStrip ? "6px 22px" : 0, borderRadius: 4, background: paper && paperStrip ? th.paperStrip : "transparent",
            fontFamily: look.family, fontWeight: weight, fontSize: size, lineHeight: look.lh, letterSpacing: `${look.track}em`,
            fontVariantNumeric: "tabular-nums", whiteSpace: "nowrap",
            WebkitTextStroke: paper ? undefined : `${sys === "C" ? 12 : 9}px ${th.capStroke}`, paintOrder: "stroke fill",
            textShadow: paper ? undefined : "0 4px 12px rgba(0,0,0,0.35)",
          }}
        >
          {look.lines.map((line, li) => (
            <div key={li} style={{ display: "flex", gap: `${GAP}em` }}>
              {line.map((txt) => {
                const i = wi++;
                const w = p.words[i];
                const said = t >= w.s - 0.03;
                const active = said && t < w.e + w.pause * 0.5 + 0.03;
                const isKey = sys === "B" && i === p.key;
                const keyCol = terms[clean(w.w)] ?? th.accent;
                return (
                  <span key={i} style={{ position: "relative", color: isKey && said ? keyCol : active ? ink : dim }}>
                    {txt}
                    {isKey ? (
                      <span style={{ position: "absolute", left: 0, right: 0, bottom: "-0.06em", height: 6, borderRadius: 3, background: keyCol, transformOrigin: "0 50%", transform: `scaleX(${E.out(seg(t, w.s, w.s + 10 / 60))})` }} />
                    ) : null}
                  </span>
                );
              })}
            </div>
          ))}
        </div>
      </div>
    </AbsoluteFill>
  );
};
