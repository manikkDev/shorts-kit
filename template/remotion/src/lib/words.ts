/**
 * Word times from the voice take. tools/words_ts.py writes src/shorts/<slug>/words.ts in exactly this shape:
 *   export const ESTIMATED = false;            // true = placeholder times; never build style frames on them
 *   export const WORDS: Word[] = [{ w: "Your", s: 0.0, e: 0.28, pause: 0.0, line: 0, seg: true }, ...];
 *   export const VOICE_END = 50.55;
 * Times are seconds. `pause` = silence after the word, `line` = script line, `seg` = first word of a sentence.
 * Never edit a generated words.ts by hand: re-run the tool (a new take moves every anchor with it).
 */
export type Word = { w: string; s: number; e: number; pause: number; line: number; seg: boolean };

/** lower case, trailing punctuation removed: how anchors are looked up */
export const clean = (w: string) => w.toLowerCase().replace(/[.,?!…:;"]+$/g, "");

/** Anchors on real word times: const A = anchors(WORDS); const T = { tap: A.s("tap"), gone: A.e("gone", 2) }.
 *  Throws (fails the render) when a word is missing, so a changed script can never silently shift a beat. */
export const anchors = (words: Word[], tag = "words.ts") => {
  const find = (txt: string, nth = 1) => {
    let k = 0;
    for (const x of words) if (clean(x.w) === txt && ++k === nth) return x;
    throw new Error(`${tag}: word "${txt}" #${nth} not found`);
  };
  return { s: (txt: string, nth = 1) => Math.max(0, find(txt, nth).s), e: (txt: string, nth = 1) => find(txt, nth).e };
};
