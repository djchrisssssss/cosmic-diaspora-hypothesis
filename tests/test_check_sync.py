import tempfile
import unittest
from pathlib import Path

from scripts import check_sync


class ManuscriptTests(unittest.TestCase):
    def test_bibtex_numbering(self):
        bib = "% [1]\n@misc{A,\n}\n% [2]\n@misc{B,\n}"
        self.assertEqual(check_sync.bibliography(bib), {"A": 1, "B": 2})
        for invalid in ("[1]", "[3]", ""):
            with self.subTest(label=invalid), self.assertRaises(ValueError):
                check_sync.bibliography(bib.replace("[2]", invalid))
        with self.assertRaises(ValueError):
            check_sync.bibliography(bib.replace("{B,", "{A,"))

    def test_markdown_identifiers_and_coverage(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "paper.md"
            text = "[2][1][2]\n## References\n[1] https://a\n[2] https://b"
            urls = ["https://a", "https://b"]
            path.write_text(text, encoding="utf-8")
            self.assertEqual(check_sync.markdown_citations(path, "References", urls), [2, 1, 2])
            for invalid in (text.replace("://a", "://abc"), text.replace("[1]", "[2]", 1),
                            text.replace("[2] https", "[1] https"), text.replace("[2][1]", "[3][1]")):
                path.write_text(invalid, encoding="utf-8")
                with self.subTest(text=invalid), self.assertRaises(ValueError):
                    check_sync.markdown_citations(path, "References", urls)

    def test_nocite_is_separate_from_citations(self):
        numbers = {"A": 1, "B": 2}
        tex = "\\nocite{%\n A,B%\n}\n\\cite{B, A} % \\cite{A}\n\\cite{B}"
        self.assertEqual(check_sync.tex_citations(tex, numbers), [2, 1, 2])
        with self.assertRaises(ValueError):
            check_sync.tex_citations(tex.replace("A,B", "B,A"), numbers)
        with self.assertRaises(KeyError):
            check_sync.tex_citations(tex + r"\cite{C}", numbers)


class BuildTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.directory = Path(temp.name)
        (self.directory / "main.pdf").write_bytes(b"%PDF-1.5")
        (self.directory / "main.aux").write_text(r"\bibcite{A}{{1}{2020}{}{}}", encoding="utf-8")
        (self.directory / "main.blg").touch()
        self.log = self.directory / "main.log"
        self.log.write_text(r"Overfull \hbox (3.0pt too wide)", encoding="utf-8")

    def test_compiled_mapping(self):
        check_sync.check_pdf(self.directory, {"A": 1})
        for wrong in ({"A": 2}, {"B": 1}, {"A": 1, "B": 2}):
            with self.subTest(mapping=wrong), self.assertRaises(ValueError):
                check_sync.check_pdf(self.directory, wrong)

    def test_build_warnings(self):
        for warning in (
            r"Overfull \hbox (3.01pt too wide)",
            r"Overfull \vbox (0.01pt too high)",
            "LaTeX Warning: Float too large for page",
            "LaTeX Warning: There were undefined references.",
            "Package natbib Warning: There were undefined citations.",
            "Missing character: There is no X",
            "Warning--I didn't find a database entry for C",
        ):
            self.log.write_text(warning, encoding="utf-8")
            with self.subTest(warning=warning), self.assertRaises(ValueError):
                check_sync.check_pdf(self.directory, {"A": 1})
