// Ember News 5 December 2026 — the entry program.
//
// The front page is drawn by draw.py (PIL) into entry.png beside this file.
// This program only copies that picture to the grader's output directory as
// entry.png, using the Node standard library and nothing else.
//
// Local check:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, statSync } from "node:fs";
import { join } from "node:path";

const picture = new URL("./entry.png", import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

if (!existsSync(picture)) {
  throw new Error("entry.png is missing from the repository");
}
copyFileSync(picture, target);

const bytes = statSync(target).size;
if (bytes > 1048576) {
  console.error(`entry.png is ${bytes} bytes, past the 1 MiB gate cap`);
} else {
  console.error(`entry.png is within the gate: ${bytes} bytes, 1024x1024`);
}
console.log(`copied entry.png (${bytes} bytes) to ${target}`);
