#!/usr/bin/env python3
"""
check_technique_names.py — a Technique ID and the name written next to it agree.

Why this exists: OAK renumbered Techniques more than once, and older examples
kept the old meaning of an ID. KuCoin, Liquid and AscendEX were filed as
"OAK-T4.003 (Private-Key Theft)" for months, while OAK-T4.003 is Address
Poisoning (corrected 2026-12-18, see CORRECTIONS.md). The ID is what the
site, oak.json, the coverage matrix and the quick card use, so a wrong ID
silently puts an incident on the wrong Technique page.

Rule: in `**OAK Techniques observed:**`, the parenthetical right after an
ID begins with the Technique's name, e.g. `OAK-T9.004 (Access-Control
Misconfiguration — …)`. A short paraphrase is fine (word overlap with the
real name). A name-like label that shares no word with the real name is a
mismatch. Free prose after the ID ("swap to ETH on CoW Settlement") is not a
name claim and is not checked, but write the name first in new examples.

Hard for examples dated HARD_FROM or later; older ones are reported as legacy
(`--legacy` lists them, with the Technique whose name the label matches best).

Usage:
    python3 tools/check_technique_names.py            # validate
    python3 tools/check_technique_names.py --legacy   # also list legacy mismatches
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
HARD_FROM = "2026-11"

FIELD = re.compile(r"\*\*OAK Techniques observed:\*\*(.*?)(?=\n\*\*|\n##|\Z)", re.S)
PAIR = re.compile(r"OAK-(T\d+\.\d{3}(?:\.\d{3})?)\**\s*\(([^()]+)")
TITLE = re.compile(r"^#\s+OAK-(T\d+\.\d{3}(?:\.\d{3})?)\s+—\s+(.+?)\s*$", re.M)
# The name segment ends at the first dash, comma, semicolon, colon or emphasis.
NAME_END = re.compile(r"\s+[—–-]\s+|[,;:*]")
STOP = {"the", "and", "for", "via", "with", "from", "into", "of", "on", "in", "to", "by", "a", "an", "or"}


def words(s: str) -> set[str]:
    out = set()
    for w in re.findall(r"[a-z0-9]+", s.lower()):
        if w in STOP or len(w) < 3:
            continue
        out.add(w[:5])  # crude stem: cascade/cascading, manipulation/manipulate
    return out


def technique_names() -> dict[str, str]:
    names = {}
    for p in (REPO / "techniques").glob("T*.md"):
        m = TITLE.search(p.read_text(encoding="utf-8"))
        if m:
            names[m.group(1)] = m.group(2)
    return names


def name_like(label: str) -> bool:
    """A label that reads as a Technique name, not as prose: short, and every
    word of four or more letters is capitalised (or an acronym)."""
    toks = re.findall(r"[A-Za-z][A-Za-z0-9'/\-]*", label)
    if not toks or len(toks) > 8:
        return False
    return all(t[0].isupper() for t in toks if len(t) >= 4)


def best_match(label: str, names: dict[str, str]) -> str:
    lw = words(label)
    scored = sorted(((len(lw & words(n)) / max(len(lw), 1), tid) for tid, n in names.items()), reverse=True)
    return scored[0][1] if scored and scored[0][0] >= 0.5 else ""


def mismatches(text: str, names: dict[str, str]) -> list[tuple[str, str, str]]:
    """(id, label, best-matching other id or '') for each mismatched pair."""
    f = FIELD.search(text)
    if not f:
        return []
    out = []
    for tid, raw in PAIR.findall(f.group(1)):
        label = NAME_END.split(raw.strip().strip("*"), 1)[0].strip()
        real = names.get(tid) or names.get(tid.rsplit(".", 1)[0])  # sub-technique → parent
        # Labels with no real word ("i", "ii") are list markers, not names.
        if not real or not words(label) or re.fullmatch(r"[ivx]+", label) or not name_like(label):
            continue
        if words(label) & words(real):
            continue
        out.append((tid, label, best_match(label, names)))
    return out


def main(argv: list[str]) -> int:
    show_legacy = "--legacy" in argv
    names = technique_names()
    hard, legacy = [], []
    for p in sorted((REPO / "examples").glob("*.md")):
        for tid, label, alt in mismatches(p.read_text(encoding="utf-8"), names):
            row = (p.name, tid, label, alt)
            is_hard = re.match(r"^\d{4}-\d{2}-", p.name) and p.name[:7] >= HARD_FROM
            (hard if is_hard else legacy).append(row)

    def show(prefix: str, rows: list) -> None:
        for name, tid, label, alt in rows:
            hint = f"; the label fits OAK-{alt} ({names[alt]})" if alt else ""
            print(f"  {prefix}{name}: OAK-{tid} is '{names.get(tid) or names.get(tid.rsplit('.', 1)[0])}', written as '{label}'{hint}")

    show("", hard)
    if show_legacy:
        show("legacy ", legacy)
    print(f"OAK technique names — {len(hard)} mismatched (dated {HARD_FROM}+); {len(legacy)} legacy mismatches")
    if hard:
        print("FAIL")
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
