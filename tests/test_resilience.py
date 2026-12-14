"""Independent checks of the recovery model in section 11.3."""
from datetime import date
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from pathlib import Path
import unittest

from scripts import resilience as model

ROOT = Path(__file__).resolve().parents[1]


def inclusion_exclusion(needs, local, outages):
    """Complement of the union of site successes, with shared inputs counted once."""
    risk = F(1)
    for count in range(1, len(needs) + 1):
        for group in combinations(range(len(needs)), count):
            union = set().union(*(needs[i] for i in group))
            success = prod(1 - outages[j] for j in union) * prod(1 - local[i] for i in group)
            risk += (-1) ** count * success
    return risk


class RecoveryTests(unittest.TestCase):
    def test_every_scenario_by_inclusion_exclusion(self):
        for design, needs, local, c in model.scenarios():
            with self.subTest(design=design, sites=len(needs), c=c):
                independent = inclusion_exclusion(
                    needs, [local] * len(needs), {key: c for key in set().union(*needs)})
                self.assertEqual(model.homogeneous(needs, local, c), independent)

    def test_heterogeneous_networks(self):
        # Exhaust all 64 graphs on three sites and two distinct upstream inputs.
        local = [F(1, 20), F(2, 7), F(3, 10)]
        for needs in product(("", "A", "B", "AB"), repeat=3):
            outages = {k: c for k, c in (("A", F(1, 9)), ("B", F(1, 4)))
                       if k in set().union(*needs)}
            self.assertEqual(model.all_miss(needs, local, outages),
                             inclusion_exclusion(needs, local, outages))

    def test_limits(self):
        self.assertEqual(model.all_miss([(), ()], [F(1, 3), F(1, 2)], {}), F(1, 6))
        self.assertEqual(model.all_miss([("G",), ("G",)], [0, 0], {"G": 1}), 1)
        self.assertEqual(model.all_miss([("G",), ()], [1, 0], {"G": 1}), 0)
        self.assertEqual(model.all_miss([("G",)], [0], {"G": 0}), 0)

    def test_invalid_models(self):
        for args in [([], [], {}), ([()], [], {}), ([("G",)], [0], {}),
                     ([()], [1], {"extra": 1}), ([()], [-1], {}), ([("G",)], [1], {"G": 2})]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                model.all_miss(*args)

    def test_same_marginals_and_every_pair_but_different_triples(self):
        a, c = F(3, 128), F(1, 25)
        for name, layout in model.LAYOUTS.items():
            for site in layout:
                self.assertEqual(model.homogeneous([site], a, c), F(1, 10))
            for pair in combinations(layout, 2):
                joint = model.homogeneous(pair, a, c)
                self.assertEqual(joint, F(7, 160))
                self.assertEqual((joint - F(1, 100)) / F(9, 100), F(3, 8))
            expected = {"global": F(103, 2560), "pairwise": F(149, 20480)}
            self.assertEqual(model.homogeneous(layout, a, c), expected[name])

    def test_added_site_and_redundant_supply(self):
        a, c = F(1, 20), F(1, 19)
        risks = [model.homogeneous([("G",)] * n, a, c) for n in range(1, 5)]
        for n, risk in enumerate(risks, 1):
            self.assertEqual(risk, c + (1 - c) * a ** n)
            self.assertGreaterEqual(risk, c)
        self.assertEqual(risks[1] - risks[2], F(225, 100000))
        self.assertEqual(risks[1] - model.homogeneous(["A", "B"], a, c), F(45, 1000))
        self.assertEqual(model.homogeneous(["A", "A", "B", "B"], a, c), F(121, 40000))

    def test_conditional_backup_and_precision(self):
        baseline = F(1, 10)
        risks = (F(1, 100), F(11, 200), F(1, 10))
        self.assertEqual([1 - joint / baseline for joint in risks], [F(9, 10), F(9, 20), 0])
        self.assertLess(1 - 0.05 ** (1 / 29956), 0.0001)
        self.assertGreaterEqual(1 - 0.05 ** (1 / 29955), 0.0001)

    def test_reported_values(self):
        triple = [f"{float(model.homogeneous(s, model.LOCAL_RISK, model.INPUT_RISK)):.4%}"
                  for s in model.LAYOUTS.values()]
        days = (date(2014, 7, 18) - date(2014, 1, 14)).days
        limit = f"{1 - 0.05 ** (1 / 100):.2%}"
        for name, start, stop in (
            ("markdown/en/hypothesis-en.md", "### 11.3 ", "### 11.4 "),
            ("markdown/zh-TW/hypothesis-zh-TW.md", "### 11.3 ", "### 11.4 "),
            ("latex/main.tex", "{sec:critical-conditions}", "{sec:structural-conclusion}"),
        ):
            text = (ROOT / name).read_text(encoding="utf-8").split(start)[1].split(stop)[0]
            text = text.replace(r"\%", "%")
            for value in [*triple, "29,956", "45%", "4.375%", "0.375", "5.26375%", "5.275%", "0.3025%",
                          "1.0068%", "9.0000%", "0.225", str(days), limit]:
                with self.subTest(file=name, value=value):
                    self.assertIn(value, text)
        for name in ("markdown/en/SUMMARY.md", "markdown/zh-TW/SUMMARY-zh-TW.md"):
            summary = (ROOT / name).read_text(encoding="utf-8")
            for value in triple:
                self.assertIn(value, summary)
