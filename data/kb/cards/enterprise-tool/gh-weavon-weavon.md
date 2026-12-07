---
card_id: gh-weavon-weavon
name: weavon
category: enterprise-tool
enterprise_pillars:
- enterprise-rag
tags:
- document-converter
- mcp
- pandoc
- pdf-engine
- rag
- rust
pm_score: 4.5
maturity: production-ready
deployment_mode: self-hostable
license: Apache-2.0
github_repo: weavon/weavon
github_stars: 846
primary_url: https://github.com/weavon/weavon
first_seen: '2026-12-07'
last_updated: '2026-12-07'
---

# weavon

> **TL;DR**：以安全 Rust 打造的高效能文件轉換工具，作為 Pandoc 3.14 的無縫替代方案。核心亮點包含 99.93% 相容性、內建免 TeX 的 PDF 引擎以及原生 RAG 切塊與文件解析能力。

- **主連結**：[https://github.com/weavon/weavon](https://github.com/weavon/weavon)
- **PM 評分**：`4.5 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`Apache-2.0`

## 解決的企業痛點
解決企業在導入 RAG 與文件自動化流程時，常面臨傳統文件轉換工具（如 Pandoc）依賴龐大且難以維護的 TeX 環境、效能低落、記憶體安全隱患，以及缺乏原生 RAG 專用文件切塊（chunking）機制的痛點。

## 技術優劣勢與評測對比
技術優勢：1. 達到 Pandoc 3.14 的 99.93% 測試基準相容性（66,073/66,119 測試單位），且零回歸。2. 僅 9.00 MB 的單一 Rust 執行檔，免安裝沉重的 TeX 即可生成 PDF。3. 內建 RAG 專用切塊、MCP/HTTP 伺服器、WebAssembly 濾鏡。4. 支援 56 種輸入與 83 種輸出格式。劣勢/限制：1. 雖為無縫替換，但極少數（0.07%）涉及 GPL 授權的 upstream 程式碼被刻意移除或改寫。2. 雖效能極佳，但在高度複雜的企業客製化排版腳本上仍需進行相容性驗證。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：過去企業在處理多格式文件轉檔、PDF 生成與 RAG 知識庫前置處理時，常因需維護龐大的 TeX/Python 依賴鏈導致部署困難且速度緩慢；現在透過單一輕量級 Rust 執行檔，即可即時完成大規模文件清洗、智慧切塊與多格式出版，大幅降低基礎設施複雜度。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：這是一項能顯著優化企業 RAG 管道前置處理（ETL/Parsing）效率的關鍵基礎工具。極低的部署門檻（單一 Binary）與強大的格式支援，有助於降低 AI 系統的資料前置處理成本與維運 TCO。

## 建議應用場景
- 企業內部多格式知識庫（Word、HTML、Markdown、PDF）自動化清洗與 RAG 智慧切塊
- 無需依賴 TeX 環境的自動化合約、報告與文件 PDF 批次生成
- 透過內建 MCP 與 HTTP 服務將文件轉換能力直接嵌入 AI Agent 工作流

## 導入風險與治理提醒
採用 MIT 或 Apache-2.0 雙授權，企業商用友善。需注意在升級版本時，仍需針對企業內部特殊的巨型文件或複雜排版進行迴歸測試，以確保 0.07% 的刻意行為差異不會影響特定業務邏輯。

## 版本與追蹤歷史
- 2026-12-07: v0.3.0 發布：達到 Pandoc 3.14 99.93% 相容性，強化 PDF 引擎、RAG 支援與 MCP 整合。

## 參考來源
- https://github.com/weavon/weavon
