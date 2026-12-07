---
card_id: gh-hkuds-lightrag
name: LightRAG
category: enterprise-tool
enterprise_pillars:
- enterprise-rag
tags:
- emnlp
- graphrag
- knowledge-graph
- lightrag
- llm
- rag
- vector-search
pm_score: 4.6
maturity: production-ready
deployment_mode: self-hostable
license: MIT
github_repo: HKUDS/LightRAG
github_stars: 41062
primary_url: https://github.com/HKUDS/LightRAG
first_seen: '2026-12-07'
last_updated: '2026-12-07'
---

# LightRAG

> **TL;DR**：LightRAG 是一個結合知識圖譜與向量檢索的輕量化 RAG 框架（獲 EMNLP 2025 發表），透過雙層檢索結構大幅提升企業文件的上下文理解與問答精準度。核心突破在於兼顧了傳統知識圖譜的高複雜關聯分析與向量檢索的高效率。

- **主連結**：[https://github.com/HKUDS/LightRAG](https://github.com/HKUDS/LightRAG)
- **PM 評分**：`4.6 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`MIT`

## 解決的企業痛點
解決了傳統向量檢索（Vector RAG）容易在跨文件、深層邏輯或複雜實體關係查詢時「見樹不見林」，以及傳統 Graph RAG 建置成本極高、維護複雜且速度緩慢的痛點。

## 技術優劣勢與評測對比
優勢：兼具圖譜的高關聯推理能力與向量搜尋的低延遲，建置與查詢成本比傳統 Graph RAG 更低且速度更快，具備高達 4 萬以上的社群星星見證。劣勢/限制：圖譜萃取過程仍需依賴 LLM API 進行實體與關係抽取，初始建置階段的 Token 消耗與前置處理時間較高，且對非結構化雜亂資料的清洗品質有一定依賴。

## 應用場景的變化（Before → After）
Before：企業導入 RAG 時，面對多份文件的交叉比對與複雜實體（如供應鏈上下游、法規條文與合約關聯），常因向量切片（Chunking）導致語意斷裂或關聯遺失。After：LightRAG 讓企業能以輕量化架構快速建立具備全域與局部雙重檢索能力的智慧知識庫，使複雜的多跳（Multi-hop）商業查詢與合約審查自動化變得高度可行。

## 企業 AI PM 視角（So What?）
對 AI PM 而言，LightRAG 提供了一個高 CP 值的 Graph RAG 落地路徑，適合應用於合約分析、研發文件庫與客服知識庫。建議在 POC 階段評估初始圖譜萃取的 Token 成本與維護開銷，並作為提升現有向量 RAG 準確度的升級選型重點方案。

## 建議應用場景
- 複雜企業合約與跨部門規章的交叉比對與合規檢索
- 研發與產品文件庫的多跳（Multi-hop）知識問答系統
- 供應鏈與客戶關係網路的智慧化洞察與問答

## 導入風險與治理提醒
採用 MIT 授權，開源商用友善；主要風險在於圖譜自動化抽取時可能產生幻覺實體，且若企業內部資料涉及高度機敏性，需確保底層使用的 LLM 支援地端部署（Self-hosted）以符合資安合規。

## 版本與追蹤歷史
- 2026-12-07: 收錄自 EMNLP 2025 發表之輕量化雙層檢索 RAG 框架，具備極高的社群熱度與開源成熟度。

## 參考來源
- https://github.com/HKUDS/LightRAG
