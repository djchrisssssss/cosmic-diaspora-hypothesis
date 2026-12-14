PYTHON ?= python3
VENV ?= .venv
TEXFLAGS := -interaction=nonstopmode -halt-on-error
VENV_PIP := $(VENV)/bin/pip
VENV_PYTHON := $(VENV)/bin/python
VERIFY_SCRIPT := scripts/verify_references.py
VERIFY_JSON := verification/verification.json
VERIFY_CSV := verification/verification.csv
VERIFY_JSON_OFFLINE := verification/verification-offline.json
VERIFY_CSV_OFFLINE := verification/verification-offline.csv

ifeq ("$(wildcard $(VENV_PYTHON))","")
RUN_PYTHON := $(PYTHON)
else
RUN_PYTHON := $(VENV_PYTHON)
endif

.PHONY: setup verify-references verify-references-offline check-sync test resilience pdf clean

setup:
	$(PYTHON) -m venv $(VENV)
	$(VENV_PIP) install -r requirements.txt

verify-references:
	$(RUN_PYTHON) $(VERIFY_SCRIPT) --json-output $(VERIFY_JSON) --csv-output $(VERIFY_CSV)

verify-references-offline:
	$(RUN_PYTHON) $(VERIFY_SCRIPT) --offline --json-output $(VERIFY_JSON_OFFLINE) --csv-output $(VERIFY_CSV_OFFLINE)

check-sync:
	$(RUN_PYTHON) scripts/check_sync.py
	$(RUN_PYTHON) scripts/resilience.py --check

resilience:
	$(RUN_PYTHON) scripts/resilience.py --write

test:
	$(RUN_PYTHON) -m unittest discover -s tests

pdf:
	@if command -v pdflatex >/dev/null 2>&1 && command -v bibtex >/dev/null 2>&1; then \
		cd latex || exit 1; \
		if command -v latexmk >/dev/null 2>&1; then \
			latexmk -pdf $(TEXFLAGS) main.tex; \
		else \
			pdflatex $(TEXFLAGS) main.tex && bibtex main && \
			pdflatex $(TEXFLAGS) main.tex && pdflatex $(TEXFLAGS) main.tex; \
		fi; \
	elif command -v tectonic >/dev/null 2>&1; then \
		cd latex && tectonic --untrusted --keep-logs --keep-intermediates main.tex; \
	else \
		echo "Install TeX Live with REVTeX and BibTeX, or Tectonic."; \
		exit 1; \
	fi
	$(RUN_PYTHON) scripts/check_sync.py --pdf
	@cp latex/main.pdf cosmic_diaspora_hypothesis.pdf

clean:
	@rm -f latex/*.aux latex/*.bbl latex/*.blg latex/*.fdb_latexmk latex/*.fls latex/*.log latex/*.out latex/*.synctex.gz latex/*.toc latex/mainNotes.bib latex/main.pdf
