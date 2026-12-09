---
card_id: gh-vllm-project-vllm
name: vLLM
category: inference
enterprise_pillars:
- models-and-tco
- ai-engineering
tags:
- blackwell
- inference
- llm
- optimization
- pagedattention
- self-hosting
- tco
- vllm
pm_score: 4.95
maturity: production-ready
deployment_mode: self-hostable
license: Apache-2.0
github_repo: vllm-project/vllm
github_stars: 98553
primary_url: https://github.com/vllm-project/vllm/releases/tag/v0.35.0
first_seen: '2026-12-09'
last_updated: '2026-12-09'
---

# vLLM

> **TL;DR**：vLLM 是一套高效能、記憶體省優化的大型語言模型推論與服務引擎。v0.35.0 版本全面升級，支援 NVIDIA Blackwell 與 AMD MI355X 硬體架構，並擴大支援多款全新大型與多模態模型。

- **主連結**：[https://github.com/vllm-project/vllm/releases/tag/v0.35.0](https://github.com/vllm-project/vllm/releases/tag/v0.35.0)
- **PM 評分**：`4.95 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`Apache-2.0`

## 解決的企業痛點
解決企業在自建地端或雲端 AI 時，面臨的大模型推論成本高昂、吞吐量低、記憶體碎片化（KV Cache 浪費），以及新硬體（如 Blackwell）與新穎 MoE/多模態模型支援落後的問題。

## 技術優劣勢與評測對比
優勢：
1. PagedAttention 專利技術大幅提升記憶體使用效率與高吞吐量。
2. 支援連續批次處理（Continuous Batching）、前綴快取（Prefix Caching）與分散式推論（Disaggregated Prefill/Decode）。
3. 支援超過 200 種模型架構及多種量化格式（FP8、INT8/4、GGUF 等）。
4. 提供 OpenAI 相容 API 與多 LoRA 支援。
劣勢/限制：
1. 針對特定最新硬體（如 Blackwell、AMD MI355X）需要精細的依賴與驅動配合。
2. 隨著功能繁雜與支援硬體增加，編譯與依賴管理門檻依然偏高。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：過去企業自架開源大模型常因記憶體利用率低而導致 GPU 成本過高、吞吐量瓶頸明顯，且難以順暢部署最新架構（如 DeepSeek、多模態、MoE）；現在透過 vLLM 0.35.0，企業能以極高性價比在最新硬體（如 NVIDIA Blackwell、AMD MI355X）上直接部署高階 MoE 與多模態模型，實現企業級高併發生成式 AI 應用。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：vLLM 已成為企業自建 LLM 推論的事實標準（De facto standard）。在產品選型上，優先採用 vLLM 作為地端或私有雲推論後端，能大幅降低 TCO（總擁有成本），並無縫銜接最新的開源與閉源架構生態。

## 建議應用場景
- 企業內部私有雲的高併發 LLM 聊天機器人與客服系統
- 大規模文件檢索增強生成（RAG）與文本向量化服務
- 多模態（語音、視覺、文本）AI 智慧助理與自動化工作流

## 導入風險與治理提醒
需注意底層硬體驅動（CUDA/ROCm）與 Python 運行環境升級（v0.35.0 預設改為 Python 3.14）可能帶來的相容性風險；同時企業導入時須評估開源授權（Apache-2.0）與資安防護機制（如配合 Guardrails 模型）。

## 版本與追蹤歷史
- 2026-12-09: v0.35.0 發布，支援 NVIDIA Blackwell、AMD MI355X、Python 3.14，並擴大支援 Kimi K3.1 Pro、DeepSeek-V4.1 等多款新模型。

## 參考來源
- https://github.com/vllm-project/vllm/releases/tag/v0.35.0
- https://github.com/vllm-project/vllm
