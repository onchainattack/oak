#!/usr/bin/env python3
"""Defender quick card: the top-of-page summary of an incident, generated.

A defender opening an incident wants four answers before reading the timeline:
what broke, which control would have stopped it, how to look for it in their
own system, and which addresses to watch. Each answer already lives in the
example file (title, Key teaching point, Techniques, Fund flow, Root-cause
evidence) or on the Technique pages that cite it. The card is derived from
those, never written by hand, so it cannot drift from the text below it.

Used by tools/export_json.py (the `quick_card` field in oak.json, which the
site renders) and by tools/check_quick_card.py (the gate).
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TECH_FIELD_RE = re.compile(r"\*\*OAK Techniques observed:\*\*(.*?)(?=\n\*\*|\n##|\Z)", re.S)
TECH_ID_RE = re.compile(r"OAK-(T\d+\.\d{3}(?:\.\d{3})?)")
LOSS_RE = re.compile(r"^\*\*Loss:\*\*\s*(.+)$", re.M)
TEACH_RE = re.compile(r"^\*\*Key teaching point:\*\*\s*\*\*(.+?)\*\*", re.M)
H1_RE = re.compile(r"^#\s+(.+?)\s*$", re.M)
MITIGATIONS_RE = re.compile(r"^## Mitigations\s*$(.*?)(?=^## |\Z)", re.S | re.M)

# Fund-flow roles a defender would put on a watch list. Victims, venues and
# infrastructure (DEX pools, bridges, mixers, exchanges) are left out: they are
# shared by thousands of unrelated users.
WATCH_ROLES = ("attacker-eoa", "attack-contract", "attacker-receiver", "attacker-holding", "intermediary", "unknown")

# Card fields every example in scope must yield. `watch` is not required:
# many incidents publish no address, and the card says so.
REQUIRED = ("mechanism", "primary_technique", "control", "confidence")
# Same start as the Fund flow rule: examples dated 2026-11 or later.
SCOPE_FROM = "2026-11"


def _plain(md: str) -> str:
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", md)
    s = s.replace("**", "").replace("\\$", "$").replace("\\~", "~").replace("`", "")
    return re.sub(r"\s+", " ", s).strip()


def _first_sentence(s: str, limit: int = 220) -> str:
    m = re.match(r"(.+?[.!?])(\s|$)", s)
    out = m.group(1) if m else s
    return out if len(out) <= limit else out[: limit - 1].rstrip() + "…"


def mechanism_from_title(title: str) -> str:
    """Titles are `Project — what happened — venue / chain — date`."""
    parts = [p.strip() for p in title.split(" — ")]
    return parts[1] if len(parts) >= 4 else ""


def _technique_files() -> dict[str, Path]:
    out = {}
    for p in (ROOT / "techniques").glob("T*.md"):
        m = re.match(r"(T\d+\.\d{3}(?:\.\d{3})?)-", p.name)
        if m:
            out[f"OAK-{m.group(1)}"] = p
    return out


_CASE_CONTROLS: dict[str, list[dict]] | None = None


def case_controls_index() -> dict[str, list[dict]]:
    """example file name → mitigation bullets (on any Technique page) that cite it."""
    global _CASE_CONTROLS
    if _CASE_CONTROLS is not None:
        return _CASE_CONTROLS
    idx: dict[str, list[dict]] = {}
    for tid, path in sorted(_technique_files().items()):
        m = MITIGATIONS_RE.search(path.read_text(encoding="utf-8"))
        if not m:
            continue
        for line in m.group(1).splitlines():
            if not line.startswith("- "):
                continue
            head = re.match(r"- \*\*(.+?)\*\*", line)
            if not head:
                continue
            for f in set(re.findall(r"examples/([\w.\-]+\.md)", line)):
                idx.setdefault(f, []).append({"technique": tid, "control": _plain(head.group(1)).rstrip(":")})
    _CASE_CONTROLS = idx
    return idx


def detection_specs(technique_id: str) -> list[str]:
    t = technique_id.removeprefix("OAK-")
    return sorted(f"specs/{p.name}" for p in (ROOT / "specs").glob(f"{t}-*.yml"))


def build(text: str, file: str, root_cause: list[dict], flow: dict) -> dict:
    mh = H1_RE.search(text)
    title = mh.group(1) if mh else ""
    field = TECH_FIELD_RE.search(text)
    ordered = list(dict.fromkeys(f"OAK-{t}" for t in TECH_ID_RE.findall(field.group(1)))) if field else []
    primary = ordered[0] if ordered else ""
    # "none — no existing OAK Technique fits" is an honest answer (a taxonomy
    # gap), not a missing field.
    gap = bool(field) and not ordered and field.group(1).strip().lower().startswith("none")
    loss = LOSS_RE.search(text)
    teach = TEACH_RE.search(text)
    rc = root_cause[0] if root_cause else {}
    watch = [
        {"address": n["address"], "chain": n.get("chain", ""), "role": n.get("role", ""), "label": n.get("label", "")}
        for n in (flow or {}).get("nodes", [])
        if n.get("address") and n.get("role") in WATCH_ROLES
    ]
    return {
        "mechanism": mechanism_from_title(title),
        "loss": _first_sentence(_plain(loss.group(1))) if loss else "",
        "primary_technique": primary,
        "techniques": ordered,
        "taxonomy_gap": gap,
        "control": _plain(teach.group(1)) if teach else "",
        "case_controls": case_controls_index().get(file, []),
        "detection_specs": detection_specs(primary) if primary else [],
        "watch": watch,
        "confidence": rc.get("confidence", ""),
        "source_type": rc.get("source_type", ""),
    }


def in_scope(file: str) -> bool:
    """Single-incident examples (YYYY-MM-slug) dated SCOPE_FROM or later."""
    m = re.match(r"(\d{4}-\d{2})-", file)
    return bool(m) and m.group(1) >= SCOPE_FROM


def missing(card: dict) -> list[str]:
    return [
        k for k in REQUIRED
        if not card.get(k) and not (k == "primary_technique" and card.get("taxonomy_gap"))
    ]
