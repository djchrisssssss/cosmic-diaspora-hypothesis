#!/usr/bin/env python3
"""Check source and audit consistency offline, or inspect a completed REVTeX build."""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET
from itertools import zip_longest
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
MAX_HBOX_PT = 3.0


def compare(label, actual, expected):
    for index, (found, wanted) in enumerate(zip_longest(actual, expected), 1):
        if found != wanted:
            raise ValueError(f"{label}, item {index}: expected {wanted!r}, got {found!r}")


def bibliography(raw):
    pairs = re.findall(r"^%[ \t]*\[(\d+)\]\s*\n@\w+\{([^,]+),", raw, re.M)
    keys = [key.strip() for _, key in pairs]
    if not keys or len(keys) != len(set(keys)):
        raise ValueError("Expected a nonempty bibliography with unique BibTeX keys")
    entries = re.findall(r"^@\w+\{([^,]+),", raw, re.M)
    compare("Numbered BibTeX entries", keys, (key.strip() for key in entries))
    sequence = range(1, len(keys) + 1)
    compare("BibTeX numbering", (int(n) for n, _ in pairs), sequence)
    labels = re.findall(r"^%[ \t]*\[(\d+)\]", raw, re.M)
    compare("BibTeX labels", map(int, labels), sequence)
    return {key: i for i, key in enumerate(keys, 1)}


def markdown_citations(path, heading, identifiers):
    body, separator, refs = path.read_text(encoding="utf-8").partition(f"\n## {heading}\n")
    if not separator:
        raise ValueError(f"{path}: missing {heading} heading")
    rows = re.findall(r"^\[(\d+)\](.*)$", refs, re.M)
    expected = range(1, len(identifiers) + 1)
    compare(f"{path.name} references", (int(n) for n, _ in rows), expected)
    for (number, text), identifier in zip(rows, identifiers):
        if identifier and identifier not in text.split():
            raise ValueError(f"{path.name} [{number}]: expected {identifier}")
    cited = [int(n) for n in re.findall(r"\[(\d+)\]", body)]
    compare(f"{path.name} citation coverage", sorted(set(cited)), expected)
    return cited


def tex_citations(tex, numbers):
    tex = re.sub(r"(?<!\\)%.*", "", tex)
    order, cited = [], []
    for command, group in re.findall(r"\\(nocite|cite[pt]?)\s*(?:\[[^]]*\]\s*)*\{([^}]+)\}", tex):
        keys = [key.strip() for key in group.split(",")]
        if command == "nocite":
            if cited:
                raise ValueError("Place the numbering block before the first citation")
            order.extend(keys)
        else:
            cited.extend(numbers[key] for key in keys)
    compare(r"main.tex \nocite order", order, numbers)
    return cited


def check_sources(root, raw, numbers):
    # The PDF-only path needs no third-party Python dependencies.
    if __package__:
        from . import verify_references as audit
    else:
        import verify_references as audit

    entries = audit.load_entries(root / audit.DEFAULT_BIB)
    compare("BibTeX entries", (e["ID"] for e in entries), numbers)
    sources = [audit.normalize_source(entry) for entry in entries]
    identifiers = [
        "https://doi.org/" + row["doi"] if row["doi"] else row["checked_url"]
        for row in sources
    ]
    en = markdown_citations(root / "markdown/en/hypothesis-en.md", "References", identifiers)
    zh = markdown_citations(root / "markdown/zh-TW/hypothesis-zh-TW.md", "參考文獻", identifiers)
    tex = (root / "latex/main.tex").read_text(encoding="utf-8")
    compare("zh-TW vs English citations", zh, en)
    compare("LaTeX vs English citations", tex_citations(tex, numbers), en)
    print(f"Matched {len(numbers)} references and {len(en)} in-text citations across three manuscripts.")

    declared = audit.extract_declared_counts(root, len(entries))
    for item in declared:
        if not item["matches_bib_count"]:
            raise ValueError(f"{item['path']}: missing or incorrect reference total, expected {len(entries)}")
    snapshot = json.loads((root / audit.DEFAULT_JSON).read_text(encoding="utf-8"))
    if snapshot["bib_sha256"] != hashlib.sha256(raw.encode("utf-8")).hexdigest():
        raise ValueError("Stale bibliography checksum, rerun make verify-references")
    rows = snapshot["entries"]
    compare("Audit keys", (row["key"] for row in rows), numbers)
    for entry, source, row in zip(entries, sources, rows):
        expected = {
            **source,
            "reference_number": numbers[entry["ID"]],
            "entry_type": entry["ENTRYTYPE"],
            "title": entry.get("title"),
            "year": entry.get("year"),
        }
        for field, value in expected.items():
            if row[field] != value:
                raise ValueError(f"Audit mismatch for {entry['ID']} field {field}")
    if snapshot["summary"] != audit.build_summary(rows, declared, offline=False):
        raise ValueError("Audit summary disagrees with its rows or document counts")
    with TemporaryDirectory() as directory:
        regenerated = Path(directory) / "verification.csv"
        audit.write_csv(regenerated, rows)
        recorded = (root / audit.DEFAULT_CSV).read_text(encoding="utf-8")
        if regenerated.read_text(encoding="utf-8") != recorded:
            raise ValueError("CSV audit does not match the JSON audit")
    print("Verified the bibliography checksum, document totals, audit rows and summary.")


def check_text_bounds(xml):
    """Inspect Poppler's word boxes for clipping at the page edges."""
    # Poppler can emit C0 characters for TeX extensible delimiters. Replace
    # only disallowed control characters in text, preserving all word boxes.
    if isinstance(xml, bytes):
        xml = xml.decode("utf-8")
    xml = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "\ufffd", xml)
    pages = ET.fromstring(xml).findall(".//{*}page")
    if not pages:
        raise ValueError("PDF contains no pages")
    for index, page in enumerate(pages, 1):
        width, height = float(page.attrib["width"]), float(page.attrib["height"])
        words = page.findall(".//{*}word")
        if not words:
            raise ValueError(f"No extractable text on page {index}")
        for word in words:
            x0, y0, x1, y1 = (float(word.attrib[k]) for k in ("xMin", "yMin", "xMax", "yMax"))
            if not (12 <= x0 <= x1 <= width - 12 and 12 <= y0 <= y1 <= height - 12):
                raise ValueError(f"Text near page edge on page {index}: {word.text!r}")
    print(f"Verified text boundaries on {len(pages)} PDF pages.")


def check_pdf(directory, numbers):
    with (directory / "main.pdf").open("rb") as pdf:
        if pdf.read(5) != b"%PDF-":
            raise ValueError("Invalid PDF output")
    log = (directory / "main.log").read_text(encoding="utf-8", errors="replace")
    log += "\n" + (directory / "main.blg").read_text(encoding="utf-8", errors="replace")
    problems = re.compile(
        r"undefined (?:citations?|references?)|(?:Citation|Reference) .*undefined|"
        r"Missing character:|Float too large|Float\(s\) lost|Overfull \\vbox|"
        r"I didn't find a database entry|I couldn't open database file|"
        r"No file main\.bbl|multiply defined|Citations? may have changed", re.I
    )
    failures = []
    for line in log.splitlines():
        overflow = re.search(r"Overfull \\hbox \(([0-9.]+)pt", line)
        if problems.search(line) or (overflow and float(overflow[1]) > MAX_HBOX_PT):
            failures.append(line)
    if failures:
        raise ValueError("TeX build warnings:\n" + "\n".join(failures))
    aux = (directory / "main.aux").read_text(encoding="utf-8")
    labels = re.findall(r"^\\bibcite\{([^}]+)\}\{\{(\d+)\}", aux, re.M)
    compare("Compiled bibliography", ((key, int(n)) for key, n in labels), numbers.items())
    print(f"Verified final TeX log and compiled citation labels ({len(numbers)}).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", action="store_true", help="Check PDF build products only")
    args = parser.parse_args()
    raw = (ROOT / "latex/references.bib").read_text(encoding="utf-8")
    numbers = bibliography(raw)
    if args.pdf:
        check_pdf(ROOT / "latex", numbers)
        if shutil.which("pdftotext"):
            xml = subprocess.check_output(["pdftotext", "-bbox", str(ROOT / "latex/main.pdf"), "-"])
            check_text_bounds(xml)
        else:
            print("Skipping page boundaries. Install Poppler to enable this check.")
    else:
        check_sources(ROOT, raw, numbers)


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, ValueError, ET.ParseError, subprocess.CalledProcessError) as exc:
        raise SystemExit(f"Sync check failed: {exc}")
