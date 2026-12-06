// "Saturday 5 December 2026 in one image": make.fun news-image-20261205 entry. Node 22, no packages.
//
// The picture is drawn ahead of time by tools/render.py (src/*.py builds an HTML page of hand-made SVG scenes,
// Playwright screenshots it at 1024x1024) and committed as entry.png. At run time this program only copies that
// file into the output folder, so every run writes exactly the same bytes.
//
// Local run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const source = fileURLToPath(new URL('./entry.png', import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

copyFileSync(source, target);

// Warn (on stderr only) if the committed picture breaks the contest's limits: 1 MiB, 1024x1024 at most.
const png = readFileSync(source);
const isPng = png.length > 24 && png.toString('latin1', 1, 4) === 'PNG';
if (!isPng) {
  console.error('entry.png: not a PNG file');
} else {
  const width = png.readUInt32BE(16);
  const height = png.readUInt32BE(20);
  if (png.length > 1024 * 1024) console.error(`entry.png: ${png.length} bytes, over the 1 MiB cap`);
  if (width > 1024 || height > 1024) console.error(`entry.png: ${width}x${height}, over 1024x1024`);
}
