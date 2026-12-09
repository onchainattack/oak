// Root-level markdown documents published as routes (/document/<NAME>/).
// Shared by build-site-data.mjs (renders the body), build-route-pages.mjs
// (writes the entrypoint) and build-sitemap.mjs (lists the URL) so the three
// cannot drift — a route without a sitemap entry, or a sitemap entry without a
// page, is the failure this list exists to prevent.
//
// README.md is deliberately absent: it is the home route, "/".
export const TOP_LEVEL_DOCUMENTS = [
  "METHODOLOGY",
  "CHANGELOG",
  "ROADMAP",
  "TAXONOMY-GAPS",
  "TAXONOMY-AUDIT",
  "GLOSSARY",
  "PRIOR-ART",
  "COVERAGE",
  "COVERAGE-TARGETS",
  "CROSSWALK",
  "CALIBRATION",
  "PLS",
  "DSR",
  "SPECS",
  "STATS",
  "BACKLOG",
  "RESEARCH-CADENCE",
  "CONTRIBUTING",
  "CODE_OF_CONDUCT",
  "SECURITY",
  "PEER-REVIEW",
  "DISCLAIMER",
  "CORRECTIONS",
  "VERSIONING",
];

// Documents about running the project rather than about attacks. They stay
// published for contributors, but are noindex and left out of the sitemap:
// nobody searches for them, and to a search engine they are thin pages that
// lower its opinion of the site as a whole.
export const UNINDEXED_DOCUMENTS = new Set([
  "ROADMAP",
  "TAXONOMY-AUDIT",
  "COVERAGE-TARGETS",
  "CALIBRATION",
  "PLS",
  "DSR",
  "STATS",
  "BACKLOG",
  "RESEARCH-CADENCE",
  "CODE_OF_CONDUCT",
  "SECURITY",
  "PEER-REVIEW",
]);

// An investigation whose own status line says it is superseded is kept as a
// record but not offered to search; the corrected example is.
export const isSupersededInvestigation = (markdown) => /^\*\*Status:\*\*\s*SUPERSEDED/m.test(markdown);
