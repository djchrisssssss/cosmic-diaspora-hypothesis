# 引用與事實查核報告 — 宇宙播遷假說

[工作論文 4.0.0](./hypothesis-zh-TW.md) · 2026-12-14 · [English](../en/VERIFICATION-REPORT.md)

引用總數：**181**

作者在 AI 協助下進行查核。本報告記錄部分引文更正、數值驗算，以及證據解讀的調整。工作論文尚未經獨立同儕審查。本次查核沒有檢驗假說，也未逐一確認每筆文獻是否支持對應的主張。Zenodo 已典藏 [4.0.0 版英文 PDF](https://doi.org/10.5281/zenodo.25200374)。

## 2026-12-14 整合摘要

4.0.0 版納入 11 月的 AI 輔助審查意見。以下三項修訂釐清現有證據能支持哪些推論。

- **起源、轉移與部署。** 生命可能在當地獨立起源、從其他天體自然傳入，或由文明刻意部署。僅憑岩石可在天體之間轉移，無法判定生命起源於何處，也無法推論有文明介入。
- **路徑與評級。** 火星 → 金星 → 地球的接力路徑以金星曾有宜居時期為前提。火星 → 地球的直達路徑沒有這項前提。可信度標籤只表示相對排序，不能相乘來估計某條路徑的機率。
- **計算示例。** 未檢出與多項事件同時失敗的算例，說明假設的檢出機率及事件間的相依性如何影響結果。這些算例沒有提供各情境的實測機率。

## 主要引文更正

編號以[現行參考文獻](../../latex/references.bib)為準。

| 引用 | 更正內容與適用範圍 |
|---|---|
| [5] | 這篇 Research Square 預印本的作者是 Quan 等人（2025），舊稿誤列為 Rivilla。文中報告的甘胺酸偵測結果仍待確認。 |
| [56] | 作者更正為 Lingam、Nichols 與 Balbi（2024）。該研究以單一具備合適條件的地點為單位，分析生命自發形成的機率。 |
| [58] | 改引 Sheikh 等人（2025）的正式期刊版本，刊於 *The Astronomical Journal* 第 169 卷，文章編號 118。arXiv 識別碼可供查找預印本。 |
| [62] | Jordan、Shorttle 與 Rimmer（2022）以金星大氣觀測資料檢驗三種假設的硫代謝途徑。舊稿引用的 Bains 等人（2021）探討磷化氫的可能來源。 |
| [63] | 原 [DOI](https://doi.org/10.1089/ast.2023.0082) 正確。第一作者應為 M. D. Seager，更正後的篇名指明研究對象為濃硫酸中的 20 種胺基酸。僅憑分子穩定性無法判定金星雲層是否宜居。 |
| [67] | 銀河系恆星總質量的估計值出自 Licquia 與 Newman（2015）。12 月舊稿曾將此編號用於 Sagan（1973），該文現改列 [176]。 |
| [87]、[176] | 下方的內插公式依據 Gray（2020）[87]。Sagan（1973）[176] 僅供歷史背景參考。本次查核未對照 1973 年的論文全文核實公式。 |

## 卡爾達肖夫尺度驗算

Gray [87] 所列的內插公式為 `K = (log₁₀ P − 6) / 10`，功率 P 以瓦特計。正文算例採用 P = 19 TW = 1.9 × 10¹³ W。

`K = (log₁₀(1.9 × 10¹³) − 6) / 10 = 0.727875… ≈ 0.73`。

舊稿誤將減項寫成 10，因而得到 0.33。本次僅核對計算過程，能源使用量採用正文給定的數值。

## §11.3 服務復原模型

可靠度研究 [177, 178] 提供方法依據。中斷情境、100 kW 供電門檻、30 天期限與輸入機率皆為假設。[主程式](../../scripts/resilience.py) 列舉輸入失效狀態，[測試程式](../../tests/test_resilience.py) 則獨立求出至少一站成功的機率，再取補集。對任一組據點，將各站的局部成功機率相乘，再乘上每一項所需輸入的可用率。共用輸入只計一次，最後用容斥原理合併各項。

兩種方法在 [16 列算例](../../verification/resilience.csv) 與另外 64 種依賴關係上結果一致。兩個三站網路的單站失效率（10%）和任兩站同時失效機率（4.375%）相同，全站失效機率卻分別為 103/2560（4.0234%）與 149/20480（0.7275%）。兩項結果都來自假設參數，這項比較未固定輸入總數或成本。

[2010 年國際太空站事件](https://ntrs.nasa.gov/api/citations/20150004079/downloads/20150004079.pdf) [179] 中，太空站有 17 天僅靠一條外部冷卻迴路運作。另一具幫浦在 [2014 年 1 月紀錄](https://www.nasa.gov/blogs/stationreport/2014/01/20/iss-daily-summary-report-01-20-14/) [180] 與 [7 月紀錄](https://www.nasa.gov/blogs/stationreport/2014/07/18/iss-daily-summary-report-07-18-14/) [181] 中，故障日與更換作業日相隔 185 天。兩者的計時終點不同，設備降級時仍能維持冷卻。兩例皆未量測本文設定的供電指標，也沒有估計聯合失效率所需的事件總數。

## 如何解讀自動查核結果

[查核程式](../../scripts/verify_references.py)會比對文件標示的引用總數與 BibTeX 條目數。連線查核時，程式向 Crossref 查詢 DOI 紀錄，並在資料齊備時比對篇名與第一作者姓氏。網址、arXiv 及備援 DOI 連線測試只能確認能否存取。離線查核會略過網路請求。

各狀態的筆數見 [verification.json](../../verification/verification.json)，逐筆結果見 [verification.csv](../../verification/verification.csv)。連線成功無法證明文獻支持相關科學主張。遇到存取受限或連線失敗時，仍需另行查證來源。

### 2026-12-14 查核紀錄

本次查核涵蓋 140 筆 DOI、39 筆網址與 2 筆 arXiv。自動查核有 178 筆通過（`verified`）、2 筆存取受限（`restricted`）、1 筆需人工覆核（`manual_review_required`）。另查其他資料庫後，仍保留原始的自動查核狀態。

- **[93] ICNIRP**。Crossref 缺少團體作者。[PubMed](https://pubmed.ncbi.nlm.nih.gov/32167495/) 在相同 DOI 下列出國際非游離輻射防護委員會。自動比對仍缺這一項。
- **[120]、[122] AARO**。兩份報告的網址都限制自動存取，本次程式無法確認報告內容。
- **[9]、[20]**。書目改用 [Kardashev 原文](https://adsabs.harvard.edu/pdf/1964SvA.....8..217K.pdf) 和 [Freitas 作者保存的版本](https://rfreitas.com/Astro/ReproJBISJuly1980.htm)，本次都能連線。

執行 `make test` 可重現第 2 章、§11.3 與 §12.7 的算例。`make check-sync` 會核對書目、三份主稿的引文順序及已儲存的結果。重新連線的步驟見 [BUILD.md](../../BUILD.md)，網站存取結果可能隨時間變動。

## 歷史紀錄

[歷次主張查核表與 12 月修訂紀錄](https://github.com/djchrisssssss/cosmic-diaspora-hypothesis/blob/8882eebedef99336d8f9a8011f8876fb32266e3a/markdown/zh-TW/VERIFICATION-REPORT-zh-TW.md)及 [11 月 AI 審查摘要](https://github.com/djchrisssssss/cosmic-diaspora-hypothesis/blob/c7c385370e281ee0a9fd4f3bace673b94de839df/markdown/zh-TW/VERIFICATION-REPORT-zh-TW.md)分別對應不同草稿。當時的引用編號與查核判定僅適用於各自的草稿。本次整合未重新執行全部歷史查核項目。
