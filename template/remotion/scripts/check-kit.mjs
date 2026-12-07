// Self-check of the pure motion helpers (no browser): node scripts/check-kit.mjs  -> "kit OK" or a failed assert.
// Bundles src/lib/motion-kit.ts with the esbuild that Remotion already installs.
import { buildSync } from "esbuild";
import assert from "node:assert/strict";
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
import { pathToFileURL } from "node:url";

const dir = mkdtempSync(path.join(tmpdir(), "kitcheck-"));
const out = path.join(dir, "mk.mjs");
buildSync({ entryPoints: ["src/lib/motion-kit.ts"], bundle: true, format: "esm", platform: "node", outfile: out, logLevel: "error" });
const K = await import(pathToFileURL(out).href);
rmSync(dir, { recursive: true, force: true });
const near = (a, b, eps, msg) => assert.ok(Math.abs(a - b) <= eps, `${msg}: ${a} vs ${b}`);

// keyframes hit their values; hold keys stop; a pass key keeps the same speed on both sides
const keys = [{ t: 0, v: 0 }, { t: 1, v: 100, ease: "out", pass: true }, { t: 2, v: 300, ease: "io" }];
near(K.kf(0, keys), 0, 1e-9, "kf start"); near(K.kf(1, keys), 100, 1e-6, "kf key"); near(K.kf(2, keys), 300, 1e-9, "kf end");
const h = 1e-4, vL = (K.kf(1, keys) - K.kf(1 - h, keys)) / h, vR = (K.kf(1 + h, keys) - K.kf(1, keys)) / h;
near(vL, vR, Math.abs(vR) * 0.02 + 0.5, "pass key speed matches"); assert.ok(vR > 50, "pass key keeps moving");
const hold = [{ t: 0, v: 0 }, { t: 1, v: 100 }, { t: 2, v: 300 }];
near((K.kf(1 + h, hold) - K.kf(1, hold)) / h, 0, 1, "hold key stops");
const peak = [{ t: 0, v: 0 }, { t: 1, v: 100, pass: true }, { t: 2, v: 0 }];
for (let t = 0; t <= 2; t += 0.01) assert.ok(K.kf(t, peak) <= 100 + 1e-6, "monotone: no overshoot at a peak");

// springPreset = the house Remotion configs (house-numbers: 816/46, 247/27, 130/23, 322/23)
for (const [n, s, d] of [["snappy", 816, 46], ["smooth", 247, 27], ["heavy", 130, 23], ["lively", 322, 23]]) {
  const c = K.springPreset(n); near(c.stiffness, s, 2, `${n} stiffness`); near(c.damping, d, 1, `${n} damping`);
}
let maxHeavy = 0; for (let t = 0; t < 3; t += 0.001) maxHeavy = Math.max(maxHeavy, K.step(t, "heavy"));
assert.ok(maxHeavy <= 1 + 1e-9, "heavy has no overshoot");
let maxLively = 0; for (let t = 0; t < 3; t += 0.001) maxLively = Math.max(maxLively, K.step(t, "lively"));
near(maxLively, 1.07, 0.02, "lively ~7 % overshoot");

near(K.q6(0.43), 0.4, 1e-9, "q6"); near(K.q6(0.01), 0.1, 1e-9, "q6 min 6 f");
assert.equal(K.noiseDrift("a", 1.3, 5), K.noiseDrift("a", 1.3, 5), "noise is deterministic");
const a = K.arc([0, 0], [100, 0], 0.5, 0.2); near(a.x, 50, 1e-9, "arc mid x"); assert.ok(a.y > 0, "arc bows");
console.log("kit OK");
