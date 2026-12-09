// Fail the build when a built page links to a URL the site does not serve.
//
// Search Console reports every internal 404 Google follows. This walks every
// dist/**/index.html, reads internal href targets, JSON-LD @id URLs and
// redirect targets, and checks each one against the files in dist/.
// Runs last in `npm run build`, so a broken link blocks the deploy.

import { existsSync, statSync } from "node:fs";
import { readdir, readFile } from "node:fs/promises";
import path from "node:path";

const dist = path.join(process.cwd(), "dist");
const site = "https://onchainattack.org";

const htmlFiles = [];
const walk = async (dir) => {
  for (const entry of await readdir(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) await walk(full);
    else if (entry.name === "index.html") htmlFiles.push(full);
  }
};
await walk(dist);

const serves = (urlPath) => {
  const clean = decodeURIComponent(urlPath.split("#")[0].split("?")[0]);
  if (clean === "/" || clean === "") return true;
  const target = path.join(dist, clean);
  if (existsSync(path.join(target, "index.html"))) return true;
  // A file, with or without an extension (LICENSE-code). A bare directory does
  // not count: GitHub Pages answers 404 for a directory with no index.html.
  return existsSync(target) && statSync(target).isFile();
};

const broken = new Map();
for (const file of htmlFiles) {
  const html = await readFile(file, "utf8");
  const targets = [
    ...[...html.matchAll(/href="(\/[^"#?]*)/g)].map((m) => m[1]),
    ...[...html.matchAll(/"@id":"https:\/\/onchainattack\.org(\/[^"#]*)"/g)].map((m) => m[1]),
    ...[...html.matchAll(/http-equiv="refresh" content="0; url=https:\/\/onchainattack\.org(\/[^"]*)"/g)].map((m) => m[1]),
  ];
  for (const t of targets) {
    if (t.startsWith("//") || serves(t)) continue;
    if (!broken.has(t)) broken.set(t, path.relative(dist, file));
  }
}

// The sitemap lists only pages meant for the index: each must exist and must
// not say noindex. A mismatch tells Google two opposite things about one URL.
const sitemap = await readFile(path.join(dist, "sitemap.xml"), "utf8");
const sitemapProblems = [];
for (const [, loc] of sitemap.matchAll(/<loc>https:\/\/onchainattack\.org(\/[^<]*)<\/loc>/g)) {
  const page = path.join(dist, loc, "index.html");
  if (!existsSync(page)) sitemapProblems.push(`${loc} (no page)`);
  else if (/<meta name="robots" content="noindex/.test(await readFile(page, "utf8"))) sitemapProblems.push(`${loc} (noindex)`);
}
if (sitemapProblems.length) {
  console.error(`FAIL: ${sitemapProblems.length} sitemap URL(s) are not indexable pages:`);
  for (const p of sitemapProblems.slice(0, 40)) console.error(`  ${p}`);
  process.exit(1);
}

if (broken.size) {
  console.error(`FAIL: ${broken.size} internal link target(s) are not served by the site:`);
  for (const [t, from] of [...broken].slice(0, 40)) console.error(`  ${site}${t}  <- ${from}`);
  process.exit(1);
}
console.log(`OK: every internal link in ${htmlFiles.length} pages resolves; every sitemap URL is an indexable page.`);
