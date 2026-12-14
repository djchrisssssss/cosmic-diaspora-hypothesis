"""Recompute the manuscript's worked examples and compare the reported values."""
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
ARTICLES = ("markdown/en/hypothesis-en.md", "markdown/zh-TW/hypothesis-zh-TW.md", "latex/main.tex")
SUMMARIES = ("markdown/en/SUMMARY.md", "markdown/zh-TW/SUMMARY-zh-TW.md")


class Examples(unittest.TestCase):
    def check_reported(self, paths, *values):
        for path in paths:
            with self.subTest(path=path):
                text = (ROOT / path).read_text(encoding="utf-8").replace(r"\%", "%")
                self.assertTrue(any(all(v in line for v in values) for line in text.splitlines()),
                                f"Missing example values {values}")

    def test_power_scale(self):
        k = (math.log10(19e12) - 6) / 10
        self.assertAlmostEqual(k, 0.72787536, places=7)
        self.check_reported(ARTICLES, "19", "TW", f"{k:.2f}")

    def test_no_detections(self):
        n = 100
        bounds = [min(1, (1 - 0.05 ** (1 / n)) / q) for q in (0.90, 0.10, 0.01)]
        for q, bound in zip((0.90, 0.10), bounds):
            self.assertAlmostEqual((1 - q * bound) ** n, 0.05)
        self.assertEqual(bounds[2], 1)
        self.check_reported(ARTICLES + SUMMARIES, "100", *(f"{v:.2%}" for v in bounds[:2]))

    def test_joint_failures(self):
        p = 0.10
        risks = [p ** 2 + rho * p * (1 - p) for rho in (0, 0.5, 1)]
        self.assertAlmostEqual(risks[0], p ** 2)
        self.assertAlmostEqual(risks[-1], p)
        self.check_reported(ARTICLES + SUMMARIES, *(f"{100 * v:g}%" for v in risks))
