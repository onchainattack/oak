#!/usr/bin/env python3
"""Gate: every recent incident yields a complete defender quick card.

The card (tools/quick_card.py) is generated from the example file. This check
fails when an example dated 2026-11 or later lacks a source field the card
needs: a title with a mechanism segment (`Project — what happened — venue /
chain — date`), a primary Technique (or an explicit "none" taxonomy gap), a
bold Key teaching point, and a Root-cause evidence confidence. Older examples
are counted in a legacy report and do not fail the build.

Usage: python3 tools/check_quick_card.py [--legacy]
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_flow import parse_flow  # noqa: E402
from check_root_cause import parse_entries  # noqa: E402
import quick_card  # noqa: E402

FIELD_HELP = {
    "mechanism": "title needs four ' — ' parts: Project — what happened — venue / chain — date",
    "primary_technique": "**OAK Techniques observed:** names no OAK-Tn.nnn (write 'none — …' for a taxonomy gap)",
    "control": "no **Key teaching point:** **<control in bold>** line",
    "confidence": "## Root-cause evidence has no Confidence",
}


def card_for(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    try:
        flow = parse_flow(text) or {}
    except ValueError:
        flow = {}
    rc = [{"confidence": e.get("confidence", ""), "source_type": e.get("source type", "")} for e in parse_entries(text)]
    return quick_card.build(text, path.name, rc, flow)


def main(argv: list[str]) -> int:
    legacy = "--legacy" in argv
    failing, legacy_count = [], 0
    for path in sorted((quick_card.ROOT / "examples").glob("*.md")):
        if path.name == "README.md":
            continue
        miss = quick_card.missing(card_for(path))
        if not miss:
            continue
        if quick_card.in_scope(path.name):
            failing.append((path.name, miss))
        else:
            legacy_count += 1
            if legacy:
                print(f"  legacy {path.name}: {', '.join(miss)}")
    for name, miss in failing:
        for k in miss:
            print(f"  {name}: {FIELD_HELP[k]}")
    print(f"OAK quick cards — {len(failing)} failing (dated {quick_card.SCOPE_FROM}+); {legacy_count} legacy examples with an incomplete card")
    if failing:
        print("FAIL")
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
