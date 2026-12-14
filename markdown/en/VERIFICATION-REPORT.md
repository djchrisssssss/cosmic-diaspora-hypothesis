# Reference & Fact Audit — Cosmic Diaspora Hypothesis

[Working paper 4.0.0](./hypothesis-en.md) · 2026-12-14 · [正體中文](../zh-TW/VERIFICATION-REPORT-zh-TW.md)

Total references: **176**

This author-run, AI-assisted audit records selected citation corrections, a numerical check and changes to the interpretation of evidence. The working paper has not undergone independent peer review. This audit neither tests the hypotheses nor establishes that every citation supports its associated claim. Version 4.0.0 identifies the working draft. It has not been released on Zenodo.

## Integration summary — 2026-12-14

The December draft incorporates the November AI-assisted review. Three revisions clarify what the evidence supports.

- **Origins, transfer and deployment.** Life could arise independently, spread naturally from another body or arrive through deliberate deployment. Evidence of rock transfer alone establishes neither the origin of life nor deliberate action.
- **Routes and ratings.** A Mars → Venus → Earth relay depends on a habitable period on Venus. A direct Mars → Earth route does not. The qualitative ratings rank plausibility on an ordinal scale. They cannot be multiplied to estimate the probability of a route.
- **Worked examples.** The non-detection and joint failure calculations illustrate how results depend on assumed detection probabilities and dependencies between events. They supply no empirical estimates for these scenarios.

## Selected citation corrections

Numbers refer to the [current bibliography](../../latex/references.bib).

| Reference | Correction and scope |
|---|---|
| [5] | Quan et al. (2025) authored the Research Square preprint previously attributed to Rivilla. Its reported glycine detection remains unconfirmed. |
| [56] | The authors are Lingam, Nichols and Balbi (2024). Their analysis concerns the probability of abiogenesis per suitable site. |
| [58] | The citation now points to Sheikh et al. (2025), *The Astronomical Journal* 169, 118. The arXiv identifier is retained for the preprint. |
| [62] | Jordan, Shorttle and Rimmer (2022) tested three proposed sulfur metabolisms against observations of Venus’s atmosphere. The previously cited Bains et al. (2021) paper addressed possible sources of phosphine. |
| [63] | The original [DOI](https://doi.org/10.1089/ast.2023.0082) was correct. The first author is M. D. Seager, and the corrected title identifies a study of 20 amino acids in concentrated sulfuric acid. Molecular stability alone cannot establish cloud habitability. |
| [67] | Licquia and Newman (2015) provide the Milky Way stellar mass estimate. The December draft used this number for Sagan (1973), now [176]. |
| [87], [176] | Gray (2020) [87] gives the interpolation used below. Sagan (1973) [176] provides historical context only. The audit did not check the formula against the full 1973 article. |

## Numerical check — Kardashev scale

The interpolation in Gray [87] uses `K = (log₁₀ P − 6) / 10`, with power P in watts. The manuscript takes P = 19 TW = 1.9 × 10¹³ W.

`K = (log₁₀(1.9 × 10¹³) − 6) / 10 = 0.727875… ≈ 0.73`.

The earlier result of 0.33 used an incorrect offset of 10. This check covers the arithmetic only. It takes the energy-use figure as an input.

## Reading the automated results

The [audit script](../../scripts/verify_references.py) compares declared totals with the BibTeX entry count. Online checks query Crossref for DOI records and compare titles and first-author surnames when available. URL, arXiv and fallback DOI requests can establish reachability alone. Offline checks skip network access.

See [verification.json](../../verification/verification.json) for status counts and [verification.csv](../../verification/verification.csv) for individual records. A successful request cannot establish scientific support. Access restrictions and failed requests call for follow-up before drawing conclusions about a source.

### Snapshot on 2026-12-14

Of 138 DOI, 36 URL and 2 arXiv checks, 173 returned `verified`, 2 returned `restricted` and 1 returned `manual_review_required`. The last category remains visible even after a separate human-readable check.

- **[93] ICNIRP.** Crossref omitted the group author. [PubMed](https://pubmed.ncbi.nlm.nih.gov/32167495/) lists the International Commission on Non-Ionizing Radiation Protection for the same DOI. The automated comparison remains incomplete.
- **[120] and [122] AARO.** The two report URLs restricted automated access. The snapshot cannot confirm their contents.
- **[9] and [20].** The bibliography now links to [Kardashev's article](https://adsabs.harvard.edu/pdf/1964SvA.....8..217K.pdf) and [Freitas's author copy](https://rfreitas.com/Astro/ReproJBISJuly1980.htm). Both responded during this run.

Run `make test` to reproduce the numerical examples in §§2, 11.3 and 12.7. Run `make check-sync` to check the bibliography, manuscript citation order and saved results. See [BUILD.md](../../BUILD.md) to rerun the network checks. A new run can yield different access results.

## Historical records

The [earlier claim tables and December revision notes](https://github.com/djchrisssssss/cosmic-diaspora-hypothesis/blob/8882eebedef99336d8f9a8011f8876fb32266e3a/markdown/en/VERIFICATION-REPORT.md) and [November AI review summary](https://github.com/djchrisssssss/cosmic-diaspora-hypothesis/blob/c7c385370e281ee0a9fd4f3bace673b94de839df/markdown/en/VERIFICATION-REPORT.md) document separate drafts. Their reference numbers and verdicts apply only to those drafts. This integration did not rerun the full set of historical checks.
