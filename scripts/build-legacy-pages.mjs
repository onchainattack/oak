// Give every URL OAK has ever published an answer other than 404.
//
// Pages are served from dist/<route>/index.html on GitHub Pages, which has no
// server-side redirects. When a source file is renamed, merged, withdrawn, or
// moved to an entity route (techniques/T1.001-*.md → /technique/OAK-T1.001/),
// its old /document/<path>/ URL stops existing, and Search Console reports the
// 404s Google keeps finding in its index and in other sites' links.
//
// For each Markdown path that has ever existed in git and no longer has a page:
//   - renamed or merged incident, or entity file  → redirect page (meta refresh
//     + canonical, which Google treats as a permanent redirect);
//   - incident withdrawn with no successor        → tombstone page saying why,
//     marked noindex so it leaves the index instead of being reported as 404;
//   - repository-only file (CLAUDE.md, tools/…)   → redirect to the file on GitHub.
// Also: /technique/OAK-Tn/ (a Tactic ID under the Technique route) → /tactic/OAK-Tn/.
//
// Runs after build-route-pages.mjs and never overwrites an existing page.

import { execFileSync } from "node:child_process";
import { existsSync } from "node:fs";
import { mkdir, readFile, writeFile } from "node:fs/promises";
import path from "node:path";

const root = process.cwd();
const dist = path.join(root, "dist");
const baseUrl = "https://onchainattack.org";
const repoBlob = "https://github.com/onchainattack/oak/blob/main/";
const oak = JSON.parse(await readFile(path.join(root, "tools/oak.json"), "utf8"));

const escapeHtml = (v) =>
  String(v ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");

const pageExists = (route) => existsSync(path.join(dist, route, "index.html"));

const git = (...args) => {
  try {
    return execFileSync("git", args, { cwd: root, encoding: "utf8", maxBuffer: 64 * 1024 * 1024 });
  } catch {
    return "";
  }
};

// Every Markdown path that has ever existed, and every rename old → new.
const everPaths = new Set(
  git("log", "--all", "--name-only", "--format=", "--", "*.md")
    .split("\n")
    .map((l) => l.trim())
    .filter(Boolean),
);
const renames = new Map();
for (const line of git("log", "--all", "-M", "--diff-filter=R", "--name-status", "--format=").split("\n")) {
  const [status, from, to] = line.split("\t");
  if (status?.startsWith("R") && from && to) renames.set(from, to);
}
const followRename = (p) => {
  const seen = new Set();
  while (renames.has(p) && !seen.has(p)) {
    seen.add(p);
    p = renames.get(p);
  }
  return p;
};

const withdrawn = new Map((oak.withdrawn_examples ?? []).map((w) => [w.id, w]));
const ids = (key) => new Set((oak[key] ?? []).map((x) => x.id));
const techniqueIds = ids("techniques");
const tacticIds = ids("tactics");
const mitigationIds = ids("mitigations");
const softwareIds = ids("software");
const groupIds = ids("groups");

const docRoute = (mdPath) => `/document/${mdPath.replace(/\.md$/, "")}/`;

// Where an entity file lives now, by the ID in its file name.
const entityRoute = (mdPath) => {
  let m;
  if ((m = mdPath.match(/^techniques\/(T\d+\.\d{3}(?:\.\d{3})?)-/)) && techniqueIds.has(`OAK-${m[1]}`))
    return `/technique/OAK-${m[1]}/`;
  if ((m = mdPath.match(/^tactics\/(T\d+)-/)) && tacticIds.has(`OAK-${m[1]}`)) return `/tactic/OAK-${m[1]}/`;
  if (mdPath === "tactics/README.md") return "/matrix/";
  if ((m = mdPath.match(/^mitigations\/(OAK-M\d+)-/)) && mitigationIds.has(m[1])) return `/mitigation/${m[1]}/`;
  if (mdPath.startsWith("mitigations/")) return "/mitigations/";
  if ((m = mdPath.match(/^software\/(OAK-S\d+)-/)) && softwareIds.has(m[1])) return `/software/${m[1]}/`;
  if (mdPath.startsWith("software/")) return "/software/";
  if ((m = mdPath.match(/^actors\/(OAK-G\d+)-/)) && groupIds.has(m[1])) return `/group/${m[1]}/`;
  if (mdPath.startsWith("actors/")) return "/actors/";
  if (mdPath.startsWith("data-sources/")) return "/datasources/";
  if (mdPath === "README.md") return "/";
  return null;
};

const redirectPage = (target) => {
  const abs = target.startsWith("http") ? target : `${baseUrl}${target}`;
  return `<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Moved — OAK</title>
<link rel="canonical" href="${escapeHtml(abs)}">
<meta http-equiv="refresh" content="0; url=${escapeHtml(abs)}">
<script>location.replace(${JSON.stringify(abs)} + location.hash)</script>
</head><body><p>This page has moved to <a href="${escapeHtml(abs)}">${escapeHtml(abs)}</a>.</p></body></html>
`;
};

const tombstonePage = (slug, record) => {
  const title = record?.title ?? slug;
  const reason = record?.reason ?? "removed from the corpus";
  const date = record?.withdrawn ? ` on ${record.withdrawn}` : "";
  return `<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, follow">
<title>Withdrawn entry: ${escapeHtml(title)} — OAK</title>
<style>body{font:16px/1.55 system-ui,sans-serif;max-width:44rem;margin:3rem auto;padding:0 1rem;color:#1d2433}a{color:#2a5bd7}code{font-size:.9em}</style>
</head><body>
<p><a href="/">OAK — OnChain Attack Knowledge</a></p>
<h1>This entry was withdrawn</h1>
<p><strong>${escapeHtml(title)}</strong> (<code>${escapeHtml(slug)}</code>) was withdrawn from OAK${escapeHtml(date)}: ${escapeHtml(reason.replace(/[.\s]+$/, ""))}.</p>
<p>OAK publishes only incidents it can trace to a source. Entries that fail that test are withdrawn, not silently deleted; each one is recorded in the <a href="/document/CORRECTIONS/">correction log</a>.</p>
<p><a href="/incidents/">Browse the incidents OAK documents</a></p>
</body></html>
`;
};

const counts = { redirect: 0, tombstone: 0, github: 0, skipped: 0 };
const write = async (route, html, kind) => {
  if (pageExists(route)) return;
  const dir = path.join(dist, route);
  await mkdir(dir, { recursive: true });
  await writeFile(path.join(dir, "index.html"), html);
  counts[kind] += 1;
};

for (const mdPath of [...everPaths].sort()) {
  if (/^(node_modules|dist|quarantine|vendor-outreach)\//.test(mdPath)) continue;
  const route = docRoute(mdPath);
  if (pageExists(route)) continue;

  const current = followRename(mdPath);
  if (current !== mdPath && pageExists(docRoute(current))) {
    await write(route, redirectPage(docRoute(current)), "redirect");
    continue;
  }
  const entity = entityRoute(current);
  if (entity && pageExists(entity === "/" ? "" : entity)) {
    await write(route, redirectPage(entity), "redirect");
    continue;
  }
  if (mdPath.startsWith("examples/")) {
    const slug = path.basename(current, ".md");
    const record = withdrawn.get(slug) ?? withdrawn.get(path.basename(mdPath, ".md"));
    const successor = record?.superseded_by && docRoute(`examples/${record.superseded_by}.md`);
    if (successor && pageExists(successor)) await write(route, redirectPage(successor), "redirect");
    else await write(route, tombstonePage(slug, record), "tombstone");
    continue;
  }
  if (existsSync(path.join(root, current))) {
    await write(route, redirectPage(`${repoBlob}${current}`), "github");
    continue;
  }
  counts.skipped += 1;
}

// A Tactic ID under the Technique route, as earlier builds emitted.
for (const id of tacticIds) {
  if (pageExists(`/tactic/${id}/`)) await write(`/technique/${id}/`, redirectPage(`/tactic/${id}/`), "redirect");
}

// Detection specs were linked as /document/specs/<file>.yml/, a route that never
// rendered; send those to the Technique page that carries the spec.
for (const file of git("log", "--all", "--name-only", "--format=", "--", "specs/*.yml").split("\n")) {
  const m = file.trim().match(/^specs\/(T\d+\.\d{3}(?:\.\d{3})?)-.*\.yml$/);
  if (m && techniqueIds.has(`OAK-${m[1]}`)) {
    await write(`/document/${file.trim()}/`, redirectPage(`/technique/OAK-${m[1]}/`), "redirect");
  }
}

// Candidate IDs (TAXONOMY-GAPS) used to be auto-linked as /technique/<id>/
// although no page exists. Send a candidate sub-Technique to its parent, and
// any other candidate to the gaps document that describes it.
const mentioned = new Set(
  git("grep", "-hoE", "OAK-T[0-9]+\\.[0-9]{3}(\\.[0-9]{3})?", "--", "*.md").split("\n").filter(Boolean),
);
for (const id of mentioned) {
  if (techniqueIds.has(id)) continue;
  const parent = id.split(".").slice(0, 2).join(".");
  const target = parent !== id && techniqueIds.has(parent) ? `/technique/${parent}/` : "/document/TAXONOMY-GAPS/";
  if (pageExists(target)) await write(`/technique/${id}/`, redirectPage(target), "redirect");
}

console.log(
  `OK: legacy URLs — ${counts.redirect} redirect(s), ${counts.tombstone} withdrawn-entry page(s), ` +
    `${counts.github} sent to GitHub, ${counts.skipped} with no successor left as 404.`,
);
