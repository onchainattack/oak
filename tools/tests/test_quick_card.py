import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import quick_card  # noqa: E402

EXAMPLE = """# Acme — a stale allowance was drained through an upgraded proxy — Acme / Ethereum — 2026-12-15

**Loss:** **~\\$100K** per the operator. More text.

**OAK Techniques observed:** **OAK-T11.014** (primary). **OAK-T6.005** (secondary).

**Key teaching point:** **Put proxy upgrades behind a timelocked multisig.** Extra prose.
"""

FLOW = {
    "nodes": [
        {"id": "v", "chain": "ethereum", "address": "0x1111111111111111111111111111111111111111", "role": "victim"},
        {"id": "a", "chain": "ethereum", "address": "0x2222222222222222222222222222222222222222", "role": "attacker-eoa", "label": "Attacker"},
        {"id": "m", "chain": "ethereum", "address": "0x3333333333333333333333333333333333333333", "role": "mixer"},
    ]
}


class QuickCardTest(unittest.TestCase):
    def test_fields_come_from_the_example(self):
        card = quick_card.build(EXAMPLE, "x.md", [{"confidence": "reported", "source_type": "security-firm"}], FLOW)
        self.assertEqual(card["mechanism"], "a stale allowance was drained through an upgraded proxy")
        self.assertEqual(card["primary_technique"], "OAK-T11.014")
        self.assertEqual(card["techniques"], ["OAK-T11.014", "OAK-T6.005"])
        self.assertEqual(card["control"], "Put proxy upgrades behind a timelocked multisig.")
        self.assertEqual(card["loss"], "~$100K per the operator.")
        self.assertEqual(card["confidence"], "reported")
        self.assertEqual(quick_card.missing(card), [])

    def test_watch_list_skips_victims_and_infrastructure(self):
        card = quick_card.build(EXAMPLE, "x.md", [], FLOW)
        self.assertEqual([w["address"] for w in card["watch"]], ["0x2222222222222222222222222222222222222222"])

    def test_three_part_title_has_no_mechanism(self):
        card = quick_card.build(EXAMPLE.replace(" — Acme / Ethereum", ""), "x.md", [{"confidence": "reported"}], {})
        self.assertIn("mechanism", quick_card.missing(card))

    def test_taxonomy_gap_satisfies_technique(self):
        text = EXAMPLE.replace("**OAK-T11.014** (primary). **OAK-T6.005** (secondary).", "none — no Technique fits.")
        card = quick_card.build(text, "x.md", [{"confidence": "reported"}], {})
        self.assertTrue(card["taxonomy_gap"])
        self.assertEqual(quick_card.missing(card), [])

    def test_scope(self):
        self.assertTrue(quick_card.in_scope("2026-11-foo.md"))
        self.assertFalse(quick_card.in_scope("2026-10-foo.md"))
        self.assertFalse(quick_card.in_scope("2026-q1-q2-cohort.md"))


if __name__ == "__main__":
    unittest.main()
