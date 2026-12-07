// EXAMPLE in the shape tools/words_ts.py writes. Hand-made times for the KitDemo (there is no voice take).
export { type Word } from "../lib/words";
import type { Word } from "../lib/words";
export const ESTIMATED = true;
export const WORDS: Word[] = [
  { w: "Every", s: 0.1, e: 0.34, pause: 0.0, line: 0, seg: true },
  { w: "frame", s: 0.34, e: 0.66, pause: 0.0, line: 0, seg: false },
  { w: "is", s: 0.66, e: 0.78, pause: 0.0, line: 0, seg: false },
  { w: "math.", s: 0.78, e: 1.2, pause: 0.35, line: 0, seg: false },
  { w: "Time", s: 1.55, e: 1.85, pause: 0.0, line: 1, seg: true },
  { w: "goes", s: 1.85, e: 2.05, pause: 0.0, line: 1, seg: false },
  { w: "in.", s: 2.05, e: 2.4, pause: 0.42, line: 1, seg: false },
  { w: "Pictures", s: 2.82, e: 3.25, pause: 0.0, line: 2, seg: true },
  { w: "come", s: 3.25, e: 3.5, pause: 0.0, line: 2, seg: false },
  { w: "out.", s: 3.5, e: 3.9, pause: 0.4, line: 2, seg: false },
  { w: "The", s: 4.3, e: 4.42, pause: 0.0, line: 3, seg: true },
  { w: "camera", s: 4.42, e: 4.8, pause: 0.0, line: 3, seg: false },
  { w: "moves", s: 4.8, e: 5.1, pause: 0.0, line: 3, seg: false },
  { w: "through", s: 5.1, e: 5.32, pause: 0.0, line: 3, seg: false },
  { w: "real", s: 5.32, e: 5.55, pause: 0.0, line: 3, seg: false },
  { w: "depth.", s: 5.55, e: 5.95, pause: 0.0, line: 3, seg: false },
];
export const VOICE_END = 5.95;
