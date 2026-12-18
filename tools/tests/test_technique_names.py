import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import check_technique_names as c  # noqa: E402

NAMES = {
    "T4.003": "Address Poisoning",
    "T11.014": "Operator Privileged-Key Compromise",
    "T7.001": "Mixer-Routed Hop",
    "T9.016": "Contract Accounting / State-Invariant Flaw",
}


def field(s: str) -> str:
    return f"# X\n\n**OAK Techniques observed:** {s}\n\n## Summary\n"


class TechniqueNamesTest(unittest.TestCase):
    def test_old_numbering_label_is_caught(self):
        rows = c.mismatches(field("**OAK-T4.003** (Private-Key Theft — primary)"), NAMES)
        self.assertEqual([(t, l) for t, l, _ in rows], [("T4.003", "Private-Key Theft")])

    def test_real_name_and_paraphrase_pass(self):
        text = field("**OAK-T11.014** (Operator Privileged-Key Compromise — primary). "
                     "**OAK-T9.016** (Contract Accounting-State Invariant Flaw — *primary*)")
        self.assertEqual(c.mismatches(text, NAMES), [])

    def test_prose_after_id_is_not_a_name_claim(self):
        self.assertEqual(c.mismatches(field("OAK-T7.001 (onward 160 ETH transfers)"), NAMES), [])

    def test_list_markers_are_skipped(self):
        self.assertEqual(c.mismatches(field("OAK-T7.001 (i) and (ii)"), NAMES), [])

    def test_best_match_suggests_the_intended_technique(self):
        self.assertEqual(c.best_match("Operator Key Compromise", NAMES), "T11.014")


if __name__ == "__main__":
    unittest.main()
