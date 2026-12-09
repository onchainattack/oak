import { cp, mkdir } from "node:fs/promises";
import path from "node:path";
import { PUBLISHED_PATHS } from "./site-links.mjs";

const root = process.cwd();
const outDir = path.join(root, "dist");

const copyTargets = PUBLISHED_PATHS;

await mkdir(outDir, { recursive: true });

for (const target of copyTargets) {
  await cp(path.join(root, target), path.join(outDir, target), {
    recursive: true,
    force: true,
  });
}
