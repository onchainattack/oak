#!/usr/bin/env python3
"""build_coverage.py — read coverage/manifest.yml + tools/oak.json and emit
tools/coverage.json, the data the static site renders into the Coverage
Map page.

Output shape:
{
  "vendors": [
    { "key": "goplus", "name": "...", "product": "...", "url": "...",
      "type": "...", "chains": [...], "description": "...",
      "technique_ids": ["OAK-T1.001", ...] }
  ],
  "techniques": [
    { "id": "OAK-T1.001", "name": "Modifiable Tax Function",
      "parent_tactics": ["OAK-T1"] }
  ],
  "tactics": [ { "id": "OAK-T1", "name": "Token Genesis" } ],
  "matrix": {
    "goplus": {
      "OAK-T1.001": { "coverage": "partial", "field": "slippage_modifiable" }
    }
  },
  "stats": {
    "vendor_count": 37,
    "technique_count": 98,
    "edge_count": 326,
    "vendors_by_type": { "audit-firm": 8, "static-analyzer": 4, ... },
    "coverage_by_tier": { "full": N, "partial": N, "documented": N, ... }
  }
}

It also writes COVERAGE.md, the same matrix as a readable page. COVERAGE.md
was hand-written for v0.1 and went stale (57 Techniques listed against 145
live ones by 2026-11); it is now generated here and must not be edited by hand.

Usage:
    python3 tools/build_coverage.py
    python3 tools/build_coverage.py --check   # fail if COVERAGE.md is out of date
"""

from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "coverage" / "manifest.yml"
OAK_JSON = ROOT / "tools" / "oak.json"
OUT = ROOT / "tools" / "coverage.json"
COVERAGE_MD = ROOT / "COVERAGE.md"

VALID_TIERS = {"full", "partial", "documented", "gap", "na"}
VALID_TYPES = {
    "runtime-risk-engine",
    "token-security-api",
    "static-analyzer",
    "formal-verification",
    "fuzzer",
    "runtime-monitoring",
    "audit-firm",
    "audit-platform",
    "forensics",
    "analytics",
    "market-data",
    "explorer",
    "dfir",
    "threat-intel",
    "simulation-tool",
}


def fail(msg: str) -> None:
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def main() -> int:
    if not MANIFEST.exists():
        fail(f"manifest not found: {MANIFEST}")
    if not OAK_JSON.exists():
        fail(f"oak.json not found: {OAK_JSON} (run `python3 tools/export_json.py` first)")

    manifest = yaml.safe_load(MANIFEST.read_text(encoding="utf-8"))
    oak = json.loads(OAK_JSON.read_text(encoding="utf-8"))

    technique_ids = {t["id"]: t for t in oak.get("techniques", [])}
    tactic_ids = {t["id"]: t for t in oak.get("tactics", [])}

    vendors_out = []
    matrix: dict[str, dict] = {}
    edge_count = 0
    coverage_counts: Counter = Counter()
    type_counts: Counter = Counter()
    seen_keys: set[str] = set()

    for v in manifest.get("vendors", []):
        key = v.get("key")
        if not key:
            fail(f"vendor missing 'key': {v.get('name', 'unknown')}")
        if key in seen_keys:
            fail(f"duplicate vendor key: {key}")
        seen_keys.add(key)

        vtype = v.get("type", "")
        if vtype and vtype not in VALID_TYPES:
            fail(f"vendor {key}: unknown type '{vtype}' "
                 f"(allowed: {sorted(VALID_TYPES)})")

        techniques = v.get("techniques") or []
        per_tech: dict[str, dict] = {}
        tech_ids_for_vendor: list[str] = []
        for entry in techniques:
            tid = entry.get("id")
            if not tid:
                fail(f"vendor {key}: technique entry missing 'id'")
            if tid not in technique_ids:
                fail(f"vendor {key}: references unknown technique {tid}")
            tier = entry.get("coverage", "documented")
            if tier not in VALID_TIERS:
                fail(f"vendor {key} / {tid}: invalid coverage tier '{tier}' "
                     f"(allowed: {sorted(VALID_TIERS)})")
            cell: dict = {"coverage": tier}
            if entry.get("detector_id"):
                cell["detector_id"] = entry["detector_id"]
            if entry.get("field"):
                cell["field"] = entry["field"]
            if entry.get("note"):
                cell["note"] = entry["note"]
            per_tech[tid] = cell
            tech_ids_for_vendor.append(tid)
            edge_count += 1
            coverage_counts[tier] += 1

        matrix[key] = per_tech
        type_counts[vtype or "unknown"] += 1

        vendors_out.append({
            "key": key,
            "name": v.get("name", key),
            "product": v.get("product", ""),
            "url": v.get("url", ""),
            "type": vtype,
            "chains": v.get("chains", []),
            "description": v.get("description", ""),
            "technique_ids": tech_ids_for_vendor,
        })

    techniques_out = []
    for tid, t in sorted(technique_ids.items(), key=lambda kv: _sort_key(kv[0])):
        techniques_out.append({
            "id": tid,
            "name": t.get("name", ""),
            "parent_tactics": t.get("parent_tactics", []) or [],
            "maturity": t.get("maturity", ""),
            "chains": t.get("chains", []) or [],
        })

    tactics_out = []
    for tact_id, tact in sorted(tactic_ids.items(), key=lambda kv: _sort_key(kv[0])):
        tactics_out.append({
            "id": tact_id,
            "name": tact.get("name", ""),
            "techniques": tact.get("techniques", []) or [],
        })

    payload = {
        "vendors": sorted(vendors_out, key=lambda v: (v["type"] or "zzz", v["name"])),
        "techniques": techniques_out,
        "tactics": tactics_out,
        "matrix": matrix,
        "stats": {
            "vendor_count": len(vendors_out),
            "technique_count": len(techniques_out),
            "edge_count": edge_count,
            "vendors_by_type": dict(sorted(type_counts.items())),
            "coverage_by_tier": dict(sorted(coverage_counts.items())),
        },
        "generated_at": _now_iso(),
    }

    md = render_markdown(payload, oak)
    if "--check" in sys.argv[1:]:
        current = COVERAGE_MD.read_text(encoding="utf-8") if COVERAGE_MD.exists() else ""
        if current != md:
            print("FAIL: COVERAGE.md is out of date with coverage/manifest.yml and the "
                  "Technique list. Run `npm run site:data` and commit the result.",
                  file=sys.stderr)
            return 1
        print("OK: COVERAGE.md matches coverage/manifest.yml")
        return 0

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    COVERAGE_MD.write_text(md, encoding="utf-8")

    s = payload["stats"]
    print(
        f"OK: wrote {OUT} — {s['vendor_count']} vendors, "
        f"{s['edge_count']} vendor-technique edges across {s['technique_count']} OAK Techniques"
    )
    print(f"  by tier:  {s['coverage_by_tier']}")
    print(f"  by type:  {s['vendors_by_type']}")
    return 0


TIER_RANK = {"full": 0, "partial": 1, "documented": 2}


def render_markdown(payload: dict, oak: dict) -> str:
    """COVERAGE.md: one row per live Technique, built from the manifest.

    No timestamp, so the file only changes when the content does.
    """
    vendors = {v["key"]: v for v in payload["vendors"]}
    matrix = payload["matrix"]
    live = [t for t in payload["techniques"] if t.get("maturity") != "deprecated"]
    deprecated = len(payload["techniques"]) - len(live)

    def cells(tid: str) -> dict[str, list[str]]:
        out: dict[str, list[str]] = {"full": [], "partial": [], "documented": []}
        for key in sorted(matrix, key=lambda k: vendors[k]["name"].lower()):
            cell = matrix[key].get(tid)
            if not cell or cell["coverage"] not in out:
                continue
            label = vendors[key]["name"]
            if cell.get("detector_id"):
                label += f" ({cell['detector_id']})"
            out[cell["coverage"]].append(label)
        return out

    def best(c: dict[str, list[str]]) -> str:
        for tier in ("full", "partial", "documented"):
            if c[tier]:
                return tier
        return "gap"

    rows = []
    by_tactic: dict[str, Counter] = defaultdict(Counter)
    for t in live:
        c = cells(t["id"])
        status = best(c)
        tactic = t["id"].split(".")[0]
        by_tactic[tactic][status] += 1
        tiered = [f"{n} — full" for n in c["full"]] + [f"{n} — partial" for n in c["partial"]]
        rows.append(
            f"| {t['id']} — {t['name']} | {status} | {'; '.join(tiered) or '—'} "
            f"| {', '.join(c['documented']) or '—'} |"
        )

    tactic_names = {t["id"]: t["name"] for t in payload["tactics"]}
    tactic_rows = []
    total: Counter = Counter()
    for tactic in sorted(by_tactic, key=_sort_key):
        n = by_tactic[tactic]
        total.update(n)
        tactic_rows.append(
            f"| {tactic} — {tactic_names.get(tactic, '')} | {sum(n.values())} | {n['full']} "
            f"| {n['partial']} | {n['documented']} | {n['gap']} |"
        )
    tactic_rows.append(
        f"| **Total** | **{sum(total.values())}** | **{total['full']}** | **{total['partial']}** "
        f"| **{total['documented']}** | **{total['gap']}** |"
    )

    ref = matrix.get("mg-detectors-rs", {})
    live_ids = {t["id"] for t in live}
    ref_counts = Counter(c["coverage"] for tid, c in ref.items() if tid in live_ids)
    edges = sum(1 for key in matrix for tid, c in matrix[key].items()
                if tid in live_ids and c["coverage"] in TIER_RANK)

    axes = [
        ("Mitigations (`OAK-MNN`)", len(oak.get("mitigations", []))),
        ("Software (`OAK-SNN`)", len(oak.get("software", []))),
        ("Threat Actors (`OAK-Gnn`)", len(oak.get("groups", []))),
        ("Data Sources (`OAK-DS-NN`)", len(oak.get("data_sources", []))),
        ("Worked Examples", len(oak.get("examples", []))),
    ]

    lines = [
        "# OAK — Coverage Matrix",
        "",
        "<!-- GENERATED by tools/build_coverage.py from coverage/manifest.yml. Do not edit by hand:",
        "     change the manifest (and the Technique's `## Reference implementations` section),",
        "     then run `npm run site:data`. `npm run check` fails when this file is out of date. -->",
        "",
        "Which tools are known to detect each OAK Technique. This page is generated from "
        "[`coverage/manifest.yml`](./coverage/manifest.yml) on every build, so it always lists "
        "the Techniques that are live today.",
        "",
        f"**{len(live)}** live Techniques ({deprecated} deprecated ones are left out) · "
        f"**{len(vendors)}** tools and firms · **{edges}** tool-to-Technique entries.",
        "",
        "## What the statuses mean",
        "",
        "Each tool-to-Technique entry in the manifest carries one tier:",
        "",
        "- **full** — the tool states and shows coverage of the Technique (a detector ID, an API field, "
        "an audit-checklist item).",
        "- **partial** — the tool surfaces a related signal or covers the Technique under restricted "
        "conditions.",
        "- **documented** — the tool is named in the Technique's Reference implementations section, but "
        "no coverage level has been established. It is a pointer, not a coverage claim.",
        "- **gap** — no tool is recorded for the Technique at any of the three tiers above.",
        "",
        "A Technique's status below is the best tier any tool has for it. OAK has not tested these "
        "tools: the tiers record what each tool's own documentation and the Technique pages say.",
        "",
        "## Tactic-level summary",
        "",
        "| Tactic | Techniques | Full | Partial | Documented | Gap |",
        "|---|---:|---:|---:|---:|---:|",
        *tactic_rows,
        "",
        "## Per-Technique status",
        "",
        "| Technique | Status | Tools with a stated tier | Tools named without a tier |",
        "|---|---|---|---|",
        *rows,
        "",
        "## Reference implementation",
        "",
        "`mg-detectors-rs` is OAK's first reference implementation, written by the same maintainer. "
        "It detects operator behaviour, so protocol-layer, bridge, custody and off-chain Techniques "
        "are outside its scope. Of the live Techniques it is recorded as "
        f"**full** on {ref_counts['full']}, **partial** on {ref_counts['partial']}, named without a tier "
        f"on {ref_counts['documented']}, and out of scope or not implemented on the rest.",
        "",
        "## Other axes",
        "",
        "Mitigations, Software, Threat Actors, Data Sources and Worked Examples are catalogue entries; "
        "they have no detection-coverage status. Current counts (see [`STATS.md`](./STATS.md) for the "
        "breakdown):",
        "",
        "| Axis | Entries |",
        "|---|---:|",
        *[f"| {name} | {n} |" for name, n in axes],
        "",
        "## Adding or correcting an entry",
        "",
        "Edit `coverage/manifest.yml` and the `## Reference implementations` section of the Technique "
        "page together (`tools/check_coverage.py` fails when they disagree), then run "
        "`npm run site:data`. See `CONTRIBUTING.md`.",
        "",
    ]
    return "\n".join(lines)


def _sort_key(tech_id: str) -> tuple:
    """`OAK-T1.001` → (1, 1); `OAK-T13.001.003` → (13, 1, 3)."""
    body = tech_id.removeprefix("OAK-T")
    parts = []
    for chunk in body.split("."):
        try:
            parts.append(int(chunk))
        except ValueError:
            parts.append(0)
    return tuple(parts)


def _now_iso() -> str:
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")


if __name__ == "__main__":
    sys.exit(main())
