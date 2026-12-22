# Reference & Fact Audit — Cosmic Diaspora Hypothesis

[Working paper 4.0.1](./hypothesis-en.md) · 2026-12-15 · [正體中文](../zh-TW/VERIFICATION-REPORT-zh-TW.md)

Total references: **196**

This author-run, AI-assisted audit records selected citation corrections, numerical checks and changes to the interpretation of evidence. The working paper has not undergone independent peer review. This audit neither tests the hypotheses nor establishes that every citation supports its associated claim. Zenodo archives the [English PDF of version 4.0.1](https://doi.org/10.5281/zenodo.25203434).

## Unreleased revision: related work — 2026-12-22

This draft follows version 4.0.1 and is not part of the PDF archived on Zenodo. It adds references [182]–[196] and a related-work section (§0.6), and restores the paper's three claims to the abstract and one-page summary. The credence ratings and the numerical models are unchanged.

The draft also states that no order of migration between planets is assumed (§9.2). Mars → Venus → Earth is an example. One-way, return, dispersed and multiple-origin migration are all treated as possible. The existing Very Low rating applies to the example only.

- **Transfer of life [182]–[185].** Natural transfer within the solar system and the Galaxy, and earlier proposals for deliberate seeding.
- **Prior civilizations and artifacts [186], [187], [192]–[194].** Earlier work on technological species, probes and artifact searches in the solar system.
- **Fermi Paradox [188]–[191].** The Hart and Tipler arguments are cited together with published replies.
- **Venus habitats [195] and source types [196].** [195] is a conference paper. [196] appears in a philosophy journal, and its fourth category is not adopted here.

Title and first author were compared with Crossref for the 11 new DOI records and with the scanned source for [184] and [188]–[190]. The relevant passages were read in the full text or an author version for every new item except [182], for which only the abstract was available.

## Revision 4.0.1 — 2026-12-15

Version 4.0.1 updates the AI-assistance statement to the models the author now uses. The text, calculations, references and figures are otherwise unchanged from 4.0.0, and the reference audit snapshot is the one recorded on 2026-12-14.

## Integration summary — 2026-12-14

Version 4.0.0 incorporates the November AI-assisted review. Three revisions clarify what the evidence supports.

- **Origins, transfer and deployment.** Life could arise independently, spread naturally from another body or arrive through deliberate deployment. Evidence of rock transfer alone establishes neither the origin of life nor deliberate action.
- **Routes and ratings.** A Mars → Venus → Earth relay depends on a habitable period on Venus. A direct Mars → Earth route does not. The qualitative ratings rank plausibility on an ordinal scale. They cannot be multiplied to estimate the probability of a route.
- **Worked examples.** The non-detection and joint failure calculations illustrate how results depend on assumed detection probabilities and dependencies between events. They supply no empirical estimates for these scenarios.

## Selected citation corrections

Numbers refer to the [current bibliography](../../latex/references.bib).

| Reference | Correction and scope |
|---|---|
| [5] | Quan et al. (2025) authored the Research Square preprint previously attributed to Rivilla. Its reported glycine detection remains unconfirmed. |
| [20] | Freitas (1980) designed a large machine, about 10⁷ tonnes when fuelled. It supports self-replication and a replication time of roughly a thousand years. Miniaturization in §5.3 is now marked as an assumption of this paper. |
| [42] | Worth et al. (2013) modeled the movement of rock between planets. Microbial survival in §9.3 now cites [182]. |
| [56] | The authors are Lingam, Nichols and Balbi (2024). Their analysis concerns the probability of abiogenesis per suitable site. |
| [58] | The citation now points to Sheikh et al. (2025), *The Astronomical Journal* 169, 118. The arXiv identifier is retained for the preprint. |
| [62] | Jordan, Shorttle and Rimmer (2022) tested three proposed sulfur metabolisms against observations of Venus’s atmosphere. The previously cited Bains et al. (2021) paper addressed possible sources of phosphine. |
| [63] | The original [DOI](https://doi.org/10.1089/ast.2023.0082) was correct. The first author is M. D. Seager, and the corrected title identifies a study of 20 amino acids in concentrated sulfuric acid. Molecular stability alone cannot establish cloud habitability. |
| [67] | Licquia and Newman (2015) provide the Milky Way stellar mass estimate. An earlier December draft used this number for Sagan (1973), now [176]. |
| [169] | arXiv now lists a 2025 journal version. Its peer-review status is unconfirmed. |
| [87], [176] | Gray (2020) [87] gives the interpolation used below. Sagan (1973) [176] provides historical context only. The audit did not check the formula against the full 1973 article. |

## Numerical check — Kardashev scale

The interpolation in Gray [87] uses `K = (log₁₀ P − 6) / 10`, with power P in watts. The manuscript takes P = 19 TW = 1.9 × 10¹³ W.

`K = (log₁₀(1.9 × 10¹³) − 6) / 10 = 0.727875… ≈ 0.73`.

The earlier result of 0.33 used an incorrect offset of 10. This check covers the arithmetic only. It takes the energy-use figure as an input.

## Service recovery model in §11.3

The reliability literature [177, 178] motivates the method. The disruption, 100 kW target, 30-day horizon and probabilities are illustrative. [The calculation](../../scripts/resilience.py) enumerates outages, while [the tests](../../tests/test_resilience.py) independently compute the complement of the union of site successes. For any subset of sites, multiply their local success probabilities and the availability of each distinct required input exactly once. Inclusion–exclusion combines these terms.

Both methods agree for [16 scenario rows](../../verification/resilience.csv) and 64 additional dependency graphs. The three-site networks have identical marginal (10%) and pairwise (4.375%) miss probabilities, yet all-site risks of 103/2560 (4.0234%) and 149/20480 (0.7275%). Both figures follow from assumed inputs. The comparison holds neither input count nor cost fixed.

The [2010 ISS incident](https://ntrs.nasa.gov/api/citations/20150004079/downloads/20150004079.pdf) [179] involved 17 days on one external cooling loop. The [January 2014 report](https://www.nasa.gov/blogs/stationreport/2014/01/20/iss-daily-summary-report-01-20-14/) [180] and [July 2014 report](https://www.nasa.gov/blogs/stationreport/2014/07/18/iss-daily-summary-report-07-18-14/) [181] put failure and replacement work on a different pump 185 days apart. The endpoints differ, and cooling continued in degraded configuration. Neither case measures the proposed power endpoint or supplies a denominator for estimating joint failure.

## Reading the automated results

The [audit script](../../scripts/verify_references.py) compares declared totals with the BibTeX entry count. Online checks query Crossref for DOI records and compare titles and first-author surnames when available. URL, arXiv and fallback DOI requests can establish reachability alone. Offline checks skip network access.

See [verification.json](../../verification/verification.json) for status counts and [verification.csv](../../verification/verification.csv) for individual records. A successful request cannot establish scientific support. Access restrictions and failed requests call for follow-up before drawing conclusions about a source.

### Snapshot on 2026-12-22

Of 151 DOI, 43 URL and 2 arXiv checks, 190 returned `verified`, 5 returned `restricted` and 1 returned `manual_review_required`. The last category remains visible even after a separate human-readable check.

- **[93] ICNIRP.** Crossref omitted the group author. [PubMed](https://pubmed.ncbi.nlm.nih.gov/32167495/) lists the International Commission on Non-Ionizing Radiation Protection for the same DOI. The automated comparison remains incomplete.
- **[120] and [122] AARO.** The two report URLs restricted automated access. The snapshot cannot confirm their contents.
- **[10], [97] and [138].** The two ITER pages and one further page returned 403 in this run. All three had responded on 2026-12-14.
- **[9] and [20].** The bibliography now links to [Kardashev's article](https://adsabs.harvard.edu/pdf/1964SvA.....8..217K.pdf) and [Freitas's author copy](https://rfreitas.com/Astro/ReproJBISJuly1980.htm). Both responded during this run.

Run `make test` to reproduce the numerical examples in §§2, 11.3 and 12.7. Run `make check-sync` to check the bibliography, manuscript citation order and saved results. See [BUILD.md](../../BUILD.md) to rerun the network checks. A new run can yield different access results.

## Historical records

The [earlier claim tables and December revision notes](https://github.com/djchrisssssss/cosmic-diaspora-hypothesis/blob/8882eebedef99336d8f9a8011f8876fb32266e3a/markdown/en/VERIFICATION-REPORT.md) and [November AI review summary](https://github.com/djchrisssssss/cosmic-diaspora-hypothesis/blob/c7c385370e281ee0a9fd4f3bace673b94de839df/markdown/en/VERIFICATION-REPORT.md) document separate drafts. Their reference numbers and verdicts apply only to those drafts. This integration did not rerun the full set of historical checks.
