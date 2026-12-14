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

## Resilience model

Section 11.3 models the loss of one specified service at every site under
one disruption. All probabilities are illustrative. Run from the repository
root with Python 3.9 or later. The model uses the standard library only.

```sh
python3 scripts/resilience.py             # print the 16 scenario rows
python3 scripts/resilience.py --check     # compare CSV and vector figures
make resilience                           # regenerate tracked outputs
make test check-sync                      # exercise the model and check sources
```

In [resilience.csv](./verification/resilience.csv), `|` separates sites and
`+` joins indispensable inputs at a site. Reusing a letter denotes one event.
The field `local` is the probability of a miss with all required inputs available.
Each distinct input has probability `input_outage` of being unavailable.
`site_miss` is the common marginal risk. `all_miss_exact` is the exact fraction
for simultaneous failure. Only the percent column is rounded. The sensitivity
rows change local risk to hold the site marginal fixed. Some rows coincide
with the reference designs.

To specify different risks at different sites, pass the input lists, local
miss probabilities and outage probabilities to `all_miss`. Use fractions to
avoid binary rounding. This example returns 11/200.

```python
from fractions import Fraction as F
from scripts.resilience import all_miss

risk = all_miss([("G",), ("G",)], [F(1, 20), F(1, 20)], {"G": F(1, 19)})
assert risk == F(11, 200)
```

The enumerator visits all 2^m states of m independent inputs and assumes
conditionally independent local misses. Use it for small networks. The
independent test calculation applies inclusion–exclusion to the union of
successful sites. It checks all 16 scenario rows and all 64 assignments of
two inputs to three sites at unequal local risks. No fitting or random
sampling is involved.

The generated files are the CSV, both `assets/resilience-*.svg` diagrams
and `latex/resilience-figure.tex`. Keep the latter next to `main.tex` when
copying the manuscript to Overleaf. The PDF requires TikZ (PGF).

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
