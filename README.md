[正體中文版](./README-zh-TW.md)

# Cosmic Diaspora Hypothesis · 宇宙播遷假說

**[Working paper 4.1.0](https://doi.org/10.5281/zenodo.25514215) · 2026-12-22 · Has not undergone peer review**

**Kris Lai** · [Aomi Labs](https://aomilabs.com/) · [ORCID 0009-0000-2223-4826](https://orcid.org/0009-0000-2223-4826) · contact@aomilabs.com

If two planets hosted life, what could distinguish independent origins, natural transfer and deliberate deployment? The paper assumes no order of migration between planets and allows for return journeys and dispersal. As an example, it compares a direct route from Mars to Earth with a speculative relay through Venus. It also asks what an unsuccessful search can tell us when detection is difficult. It reports no discovery of extraterrestrial technology or migration.

**[Start with the one-page summary](./markdown/en/SUMMARY.md)** · [Read the paper](./markdown/en/hypothesis-en.md) · [Inspect the audit](./markdown/en/VERIFICATION-REPORT.md)

![Cosmic Diaspora Hypothesis](./assets/cover.png)

## Reading guide

| Document | English | 正體中文 |
|---|---|---|
| One-page summary | [Summary](./markdown/en/SUMMARY.md) | [摘要](./markdown/zh-TW/SUMMARY-zh-TW.md) |
| Manuscript | [Full text](./markdown/en/hypothesis-en.md) | [全文](./markdown/zh-TW/hypothesis-zh-TW.md) |
| Reference & Fact Audit | [Selected checks](./markdown/en/VERIFICATION-REPORT.md) | [查核報告](./markdown/zh-TW/VERIFICATION-REPORT-zh-TW.md) |

Read §9.2 for competing routes, §11.3 for the recovery model and §12 for observational limits. Credence labels describe the author's qualitative judgments. They cannot be multiplied to estimate the probability of a migration.

## How much does another settlement help?

In §11.3, three sites each have a 10% chance of missing a power target after
resupply stops. Even with the same failure probability for every pair, the
three-site risk is **4.0234%** with one universal dependency and **0.7275%**
with pairwise sharing. These are constructed examples. The outcome measures
service recovery at one or more sites and cannot estimate extinction risk.

[Compare the diagrams](./assets/resilience-en.svg) · [Reproduce the model](./BUILD.md#resilience-model) · [Inspect the scenarios](./verification/resilience.csv)

## Reference audit

The author-run checks compare metadata or test link access. A successful response cannot establish whether a source supports a claim. The [audit report](./markdown/en/VERIFICATION-REPORT.md) explains the exceptions in the [JSON](./verification/verification.json) and [CSV](./verification/verification.csv) snapshot.

| Primary check | Entries |
|---|---:|
| DOI | 151 |
| URL | 43 |
| arXiv | 2 |
| **Total references** | **196** |

## Reproduce the checks

Follow [BUILD.md](./BUILD.md) for prerequisites, the online audit and Overleaf instructions. The English PDF uses [REVTeX](./latex/main.tex) and [BibTeX](./latex/references.bib). Each pull request builds a downloadable PDF in the `manuscript` artifact.

```sh
make setup
make test verify-references-offline check-sync
make pdf
```

## Cite this paper

Lai, K. (2026). *Cosmic Diaspora Hypothesis: A Structural Analysis Framework on Cosmic Life Diffusion, Civilization Evolution, and Extraterrestrial Phenomena* (Version 4.1.0) [Working paper]. Zenodo. [https://doi.org/10.5281/zenodo.25514215](https://doi.org/10.5281/zenodo.25514215)

Zenodo archived the English PDF on 2026-12-22. Version 4.1.0 adds a related-work section with 15 references, restores the three claims to the abstract and states that no order of migration between planets is assumed. Version 4.0.1 is [10.5281/zenodo.25203434](https://doi.org/10.5281/zenodo.25203434) and version 4.0.0 is [10.5281/zenodo.25200374](https://doi.org/10.5281/zenodo.25200374). See [CITATION.cff](./CITATION.cff) for citation metadata and [tag `v4.1.0`](https://github.com/djchrisssssss/cosmic-diaspora-hypothesis/tree/v4.1.0) for the source files used to build it. If you cite a different revision of the repository, include its commit ID.

The [concept DOI](https://doi.org/10.5281/zenodo.18965613) identifies all versions. [Version 1.0.0](https://doi.org/10.5281/zenodo.18965614) was published on 2026-03-12.

The author used GPT models (GPT-5, GPT-6.3 Astra) and Claude models (Opus, Fable), through Codex, Claude Code and OpenClaw, to help draft and check the text. The author takes responsibility for the hypotheses, ratings and conclusions.

[Contributing](./CONTRIBUTING.md) · [CC BY 4.0](./LICENSE)
