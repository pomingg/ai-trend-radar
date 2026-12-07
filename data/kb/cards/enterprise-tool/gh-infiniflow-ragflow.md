---
card_id: gh-infiniflow-ragflow
name: RAGFlow
category: enterprise-tool
enterprise_pillars:
- enterprise-rag
- enterprise-integration
tags:
- agent
- enterprise-ai
- knowledge-base
- minimax
- ocr
- rag
- ragflow
pm_score: 4.8
maturity: production-ready
deployment_mode: self-hostable
license: unknown
github_repo: infiniflow/ragflow
github_stars: 0
primary_url: https://github.com/infiniflow/ragflow/releases/tag/v1.1.0
first_seen: '2026-12-07'
last_updated: '2026-12-07'
---

# RAGFlow

> **TL;DR**：RAGFlow 是一個基於開源的 RAG（檢索增強生成）與 Agent 引擎，v1.1.0 版本帶來全新 UI、支援新型 OCR（如 PaddleOCR-VL-1.8）與多模型供應商，並新增單行程部署模式以降低資源門檻。

- **主連結**：[https://github.com/infiniflow/ragflow/releases/tag/v1.1.0](https://github.com/infiniflow/ragflow/releases/tag/v1.1.0)
- **PM 評分**：`4.8 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`未註明`

## 解決的企業痛點
企業導入 RAG 時常面臨複雜文檔解析不精準（特別是表格與雜訊）、部署維護成本高、以及整合多種 LLM 供應商與 Web 搜尋的繁瑣度。

## 技術優劣勢與評測對比
優勢：1. 支援最新 PaddleOCR-VL 與 Unlimited-OCR-2，大幅提升圖表與複雜文件的解析力。2. 新增 standalone 單行程部署模式，顯著降低資源消耗與地端維護門檻。3. 廣泛整合 12 家模型供應商與 Web 搜尋提供者。劣勢/限制：相較於輕量級向量檢索工具，其完整 Agent 結合 RAG 的架構在自架時仍需調校基礎設施與資源配置。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：過去企業建置企業級知識庫常因複雜文件（如財報、規格書）解析錯誤而導致幻覺頻生，且部署門檻高；現在透過升級的 OCR 解析與輕量化單行程部署模式，企業能更低成本、更高精準度地將龐大非結構化文件轉為生產級 AI 知識庫。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發（So What?）：v1.1.0 的單行程部署與豐富的模型/OCR 支援，大幅降低了PoC到生產環境的TCO。建議團隊在評估企業內部知識庫或智能客服底座時，可優先考慮此方案以加速落地。

## 建議應用場景
- 企業內部多源文件知識庫與智能問答系統
- 複雜格式（含表格、圖表）之財報與技術手冊自動化解析
- 結合 Web 搜尋與私有知識的混合式企業 Agent 應用

## 導入風險與治理提醒
採用 Apache-2.0 開源授權，但在地端部署時需注意資料隱私、API 金鑰管理，以及多模型供應商切換時的輸出穩定性與資料合規風險。

## 版本與追蹤歷史
- 2026-12-07: 釋出 v1.1.0，重構 UI、支援 MiniMax 等新模型與 PaddleOCR-VL、並推出降低資源門檻的單行程部署模式。

## 參考來源
- https://github.com/infiniflow/ragflow/releases/tag/v1.1.0
