---
card_id: gh-xerj-org-xerj
name: xerj
category: mcp-tool
enterprise_pillars:
- enterprise-rag
- enterprise-integration
- agentic-workflows
tags:
- agent-memory
- hybrid-search
- mcp
- mcp-server
- rag
- rust
- search
- search-engine
pm_score: 4.6
maturity: production-ready
deployment_mode: self-hostable
license: Apache-2.0
github_repo: xerj-org/xerj
github_stars: 25066
primary_url: https://github.com/xerj-org/xerj
first_seen: '2026-12-06'
last_updated: '2026-12-06'
---

# xerj

> **TL;DR**：這是一個基於 Rust 開發的高效 AI 原生搜尋引擎與 MCP 伺服器，單一執行檔即可索引多種格式並提供混合檢索。核心突破在於支援 BM25、向量與混合查詢，並具備強大的 Agent 記憶與程式碼搜尋能力。

- **主連結**：[https://github.com/xerj-org/xerj](https://github.com/xerj-org/xerj)
- **PM 評分**：`4.6 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`Apache-2.0`

## 解決的企業痛點
解決了企業在導入 RAG 與 AI 代理時，傳統搜尋引擎（如 Elasticsearch）部署沈重、依賴 JVM 或 GPU，以及跨多格式文件（代碼、日誌、PDF）檢索效能低落、缺乏原生 Agent 記憶整合的痛點。

## 企業 AI PM 視角（So What?）
對 AI PM 而言，該工具大幅降低了企業內部知識庫與 Agent 記憶系統的 TCO（總擁有成本），無需昂貴的 GPU 即可實現高效離線檢索，且具備 Elasticsearch 相容 API，極易整合至現有架構中。

## 建議應用場景
- 企業內部代碼庫與技術文件的智慧化檢索（取代傳統 grep）
- AI Agent 與 Bot 的長期記憶儲存與檢索（MCP 伺服器整合）
- 大規模結構化與非結構化日誌、JSONL/CSV 的混合檢索與 RAG 增強

## 導入風險與治理提醒
採用 Apache-2.0 開源授權，商業友好。主要技術門檻在於團隊需熟悉 Rust 相關生態或維運獨立二進位服務，且離線/神經元嵌入模型的效果仍需依企業實際資料集進行基準測試評估。

## 版本與追蹤歷史
- 2026-12-06: 支援原生 MCP、BM25+kNN 混合檢索，並推出 RC.101 版本的高效單一 Rust 二進位部署。

## 參考來源
- https://github.com/xerj-org/xerj
