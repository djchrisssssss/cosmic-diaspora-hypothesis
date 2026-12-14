# Build and Verification

Run commands from the repository root. Python 3.9+ and pip are required for
reference checks. PDF generation also requires a TeX toolchain.

## Python Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

`make setup` performs the same installation. Make targets use `.venv/bin/python`
when present. For the optional scientific stack mentioned in the Reference &
Fact Audit, run `pip install -r requirements-full.txt`.

## Offline checks

```bash
make test
make check-sync
```

Without Make, use `python3 -m unittest discover -s tests` and
`python3 scripts/check_sync.py`. These commands leave the tracked audit intact.

The sync check derives the reference order from `latex/references.bib`. Each
entry needs a unique key and a sequential `% [n]` line immediately above it.
In both Markdown reference lists, keep each numbered entry on one line with
its DOI link or source URL. In the body, use adjacent numbers such as `[1][2]`
for grouped citations. Keep the leading LaTeX `\nocite` block in bibliography
order. The checker compares the sequence of body citations across all three
manuscripts and requires each reference to be cited.

It also checks the totals in both READMEs and both verification reports, the
bibliography checksum, the recorded source fields, the JSON summary and the
CSV export. These checks cannot establish whether a source supports a claim.

To export an offline identifier inventory, use `make verify-references-offline`
or run

```bash
python3 scripts/verify_references.py --offline \
  --json-output verification/verification-offline.json \
  --csv-output verification/verification-offline.csv
```

## Reference Verification

To refresh the tracked online audit, run `make verify-references` or
`python3 scripts/verify_references.py`. This updates
`verification/verification.json` and `verification/verification.csv`.
Review the changes, check any manual review items and run `make check-sync`
before committing.

The verifier queries Crossref for DOI metadata and checks URL and arXiv
endpoints over HTTP. Rate limits, redirects and access restrictions can change
between runs. To compare current results without overwriting the snapshot, use

```bash
make verify-references VERIFY_JSON=verification/verification-live.json \
  VERIFY_CSV=verification/verification-live.csv
```

## PDF Build

The Overleaf workflow remains available. Sync the files under `latex/` to
Overleaf, compile `main.tex` and export the PDF. Compiled PDFs stay out of Git.

For a local build, run `make pdf`. The target prefers `latexmk` with pdfLaTeX,
then uses pdfLaTeX and BibTeX directly, then tries Tectonic in untrusted mode.
Install MacTeX, TeX Live with REVTeX 4.2, or Tectonic. On Ubuntu 24.04 the
following packages provide the CI toolchain.

```bash
sudo apt-get update
sudo apt-get install -y --no-install-recommends latexmk texlive-publishers \
  texlive-science texlive-latex-extra texlive-fonts-recommended poppler-utils
```

The target runs `python3 scripts/check_sync.py --pdf` before copying the result
to `cosmic_diaspora_hypothesis.pdf`. This check reads the final TeX and BibTeX
logs and compares the compiled `\bibcite` numbers in `latex/main.aux` with the
BibTeX order. Missing glyphs, unresolved citations or references, oversized or
lost floats, vertical overflow and horizontal overflow above 3 pt fail the
build. Run `make clean` before switching engines to clear intermediate files.

When Poppler is available, the PDF check also runs `pdftotext -bbox`.
It checks that every page has extractable text and that the words stay
at least 12 pt from the page edges. CI installs Poppler. Inspect the
rendered tables separately for legibility and correct row breaks.

## Continuous integration

Pull requests and manual runs of **Reference Audit** execute the offline checks
and PDF build in separate jobs. Download the `reference-audit` and `manuscript`
artifacts to inspect the offline inventory and build diagnostics. A separate,
non-blocking job publishes current network results as `reference-audit-live`
when available. Review differences against the tracked audit before refreshing it.
