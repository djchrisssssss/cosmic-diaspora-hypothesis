"""Offline cases for Crossref matching and source selection."""
import unittest
from unittest.mock import Mock

import requests

from scripts import verify_references as audit


class ReferenceTests(unittest.TestCase):
    def setUp(self):
        self.entry = {"title": "A working paper", "author": "Li, A."}
        self.record = {"title": ["A working paper"], "author": [{"family": "Li"}]}

    def test_missing_metadata_is_inconclusive(self):
        for field in ("author", "title"):
            with self.subTest(field=field):
                reason = audit.check_doi_metadata(self.entry, {**self.record, field: []})
                self.assertIn("unavailable", reason)

    def test_similar_surname_is_not_a_match(self):
        self.record["author"] = [{"family": "Ling"}, {"family": "Li"}]
        self.assertIn("first-author mismatch", audit.check_doi_metadata(self.entry, self.record))

    def test_corporate_name_and_subtitle(self):
        group = "Space and Science Council"
        self.entry.update(author="{" + group + "}", title="A working paper: open questions")
        self.record.update(author=[{"name": group}], subtitle=["Open questions"])
        self.assertIsNone(audit.check_doi_metadata(self.entry, self.record))

    def test_doi_then_arxiv_then_url(self):
        entry = {"doi": "10.1234/a", "archiveprefix": "arXiv", "eprint": "1234.5678",
                 "url": r"https://example.org/a\%20b"}
        self.assertEqual(audit.normalize_source(entry)["source_type"], "doi")
        del entry["doi"]
        self.assertEqual(audit.normalize_source(entry)["checked_url"], "https://arxiv.org/abs/1234.5678")
        del entry["eprint"]
        self.assertEqual(audit.normalize_source(entry)["checked_url"], "https://example.org/a%20b")

    def test_doi_fallback_requires_review(self):
        session = Mock()
        session.get.side_effect = [requests.HTTPError("no metadata"), Mock(status_code=200)]
        result = audit.verify_doi("10.1234/a", "https://example.org", session, 5)
        self.assertEqual(result["verification_status"], "manual_review_required")

    def test_missing_count_is_a_mismatch(self):
        self.assertFalse(audit.build_summary([], [{"matches_bib_count": False}], True)
                         ["document_count_consistency"]["all_matched"])

    def test_signed_storage_redirects(self):
        url = "https://storage.example.org/file.pdf"
        self.assertEqual(audit.public_redirect(url + "?ref=normal"), url + "?ref=normal")
        for key in ("AWSAccessKeyId", "Signature", "X-Amz-Signature"):
            self.assertEqual(audit.public_redirect(url + "?expires=123&" + key + "=example"), url)
