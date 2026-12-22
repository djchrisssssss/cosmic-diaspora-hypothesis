[English](./README.md)

# 宇宙播遷假說 · Cosmic Diaspora Hypothesis

**[工作論文 4.1.0](https://doi.org/10.5281/zenodo.25514215) · 2026-12-22 · 尚未經同儕審查**

**Kris Lai** · [Aomi Labs](https://aomilabs.com/) · [ORCID 0009-0000-2223-4826](https://orcid.org/0009-0000-2223-4826) · contact@aomilabs.com

如果在兩顆行星都找到生命，怎麼分辨是各自起源、自然傳播，還是文明主動部署？本文不預設行星間的遷移順序，往返與離散也都列入考慮，並以火星直達地球與經金星中繼為例比較路徑。本文也探討偵測困難時，搜尋無果能告訴我們什麼。本文沒有發現外星技術或文明遷移的證據。

**[先讀一頁摘要](./markdown/zh-TW/SUMMARY-zh-TW.md)** · [閱讀主稿](./markdown/zh-TW/hypothesis-zh-TW.md) · [檢視查核報告](./markdown/zh-TW/VERIFICATION-REPORT-zh-TW.md)

![宇宙播遷假說](./assets/cover.png)

## 閱讀指南

| 文件 | 正體中文 | English |
|---|---|---|
| 一頁摘要 | [摘要](./markdown/zh-TW/SUMMARY-zh-TW.md) | [Summary](./markdown/en/SUMMARY.md) |
| 論文主稿 | [全文](./markdown/zh-TW/hypothesis-zh-TW.md) | [Full text](./markdown/en/hypothesis-en.md) |
| 引文與事實查核 | [查核報告](./markdown/zh-TW/VERIFICATION-REPORT-zh-TW.md) | [Selected checks](./markdown/en/VERIFICATION-REPORT.md) |

想比較遷移路徑，可從 §9.2 讀起。§11.3 說明多節點文明存續模型，第十二章討論觀測限制。信度標籤代表作者的定性判斷，不能相乘來估計文明遷移的機率。

## 多一個據點能幫多少忙？

在 §11.3 的算例中，補給中斷後，每站未達供電目標的機率都是 10%。即使任兩站同時失效的機率相同，三站共用一項必需輸入時，全站失效機率仍可達 **4.0234%**，只有兩兩共用時則為 **0.7275%**。這些假設情境只評估能否至少有一站恢復服務，無法估計文明滅絕的機率。

[比較兩種依賴關係](./assets/resilience-zh-TW.svg) · [重現模型](./BUILD.md#resilience-model) · [檢視情境數據](./verification/resilience.csv)

## 文獻查核

作者執行的自動查核會比對書目資料或測試連結是否可用。連線成功無法證明文獻支持文中的主張。[查核報告](./markdown/zh-TW/VERIFICATION-REPORT-zh-TW.md) 說明 [JSON](./verification/verification.json) 與 [CSV](./verification/verification.csv) 紀錄中的例外。

| 主要查核方式 | 筆數 |
|---|---:|
| DOI | 151 |
| 網址 | 43 |
| arXiv | 2 |
| **引用總數** | **196** |

## 重現查核

環境需求、線上查核與 Overleaf 操作見 [BUILD.md](./BUILD.md)。英文 PDF 使用 [REVTeX 原稿](./latex/main.tex) 與 [BibTeX 書目](./latex/references.bib)。每個 PR 都會編譯 PDF，可從 GitHub Actions 的 `manuscript` 成品下載。

```sh
make setup
make test verify-references-offline check-sync
make pdf
```

## 引用本論文

Lai, K. (2026). *Cosmic Diaspora Hypothesis: A Structural Analysis Framework on Cosmic Life Diffusion, Civilization Evolution, and Extraterrestrial Phenomena* (Version 4.1.0) [Working paper]. Zenodo. [https://doi.org/10.5281/zenodo.25514215](https://doi.org/10.5281/zenodo.25514215)

Zenodo 於 2026-12-22 典藏英文版 PDF。4.1.0 版新增「相關研究」一節與 15 筆文獻，把三項主張放回摘要，並寫明不預設行星間的遷移順序。4.0.1 版為 [10.5281/zenodo.25203434](https://doi.org/10.5281/zenodo.25203434)，4.0.0 版為 [10.5281/zenodo.25200374](https://doi.org/10.5281/zenodo.25200374)。書目資料見 [CITATION.cff](./CITATION.cff)，編譯該 PDF 所用的原始檔見 [Git 標籤 `v4.1.0`](https://github.com/djchrisssssss/cosmic-diaspora-hypothesis/tree/v4.1.0)。若引用其他修訂稿，請附上該稿的 Git 提交識別碼。

[概念 DOI](https://doi.org/10.5281/zenodo.18965613) 代表整個典藏系列。[1.0.0 版](https://doi.org/10.5281/zenodo.18965614) 於 2026-03-12 發布。

作者使用 GPT（GPT-5、GPT-6.3 Astra）與 Claude（Opus、Fable）模型，透過 Codex、Claude Code 與 OpenClaw 協助起草和查核，並對假說、信度判斷及結論負責。

[貢獻指南](./CONTRIBUTING.md) · [CC BY 4.0 授權](./LICENSE)
