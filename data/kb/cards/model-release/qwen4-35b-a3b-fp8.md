---
card_id: qwen4-35b-a3b-fp8
name: Qwen4-35B-A3B-FP8
category: model-release
enterprise_pillars:
- models-and-tco
tags:
- apache-2.0
- fp8
- moe
- multimodal
- qwen4
- vllm
pm_score: 4.35
maturity: production-ready
deployment_mode: hybrid
license: apache-2.0
github_repo: ''
github_stars: 0
primary_url: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
first_seen: '2026-12-07'
last_updated: '2026-12-07'
---

# Qwen4-35B-A3B-FP8

> **TL;DR**：阿里巴巴 Qwen 推出之 35B MoE 圖像文字多模態開源模型，具備 FP8 量化版本與原生 100 萬 Token 上下文視窗。
核心架構採用線性注意力與稀疏注意力的混合設計，並導入多Token預測（MTP）模組以提升生成速度。

- **主連結**：[https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8)
- **PM 評分**：`4.35 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`hybrid` | **授權**：`apache-2.0`

## 解決的企業痛點
解決了企業在處理長文本、超長多模態脈絡與複雜代理人（Agentic）任務時，面臨的運算成本高昂、KV Cache 記憶體耗盡、以及推論速度過慢的痛點。

## 技術優劣勢與評測對比
優勢：1. 採用 35B 參數、僅 3B 啟動的 MoE 架構（搭配 256 位專家、8 個啟用專家 + 1 個共享專家），兼顧高效能與低推論成本。2. 支援原生 1,000,000 Token 長上下文，快取佔用顯著降低。3. 支援 vLLM、SGLang 等主流高效推論框架，並提供 FP8 量化權重。4. 授權友善（Apache-2.0）。劣勢/限制：1. 具有特定硬體與量化部署需求（FP8），對傳統地端硬體配置仍有一定門檻。2. MoE 架構在調校與分分散式部署時，維運複雜度高於傳統密集模型。

## 應用場景的變化（Before → After）
Before：過去企業處理海量視覺與長文本合約、跨頁圖表分析或長週期軟體開發任務時，常因上下文視窗不足或推論成本過高而難以落地，僅能依賴昂貴的雲端巨型閉源 API。
After：企業現在可透過自架開源的 Qwen4-35B-A3B-FP8 模型，低成本、高速度地實現原生長脈絡的視覺與文字多模態分析，並支援長週期的智慧代理人自動化工作流程。

## 企業 AI PM 視角（So What?）
對 AI PM 而言，這是一顆適合用來替換高成本商業 API 的極佳開源中型多模態模型選擇。透過 MoE 與 FP8 量化，能大幅壓低地端或私有雲部署的 TCO。建議優先導入於「長文本合約審閱」、「多模態視覺編程輔助」以及「自動化長週期 Agent 任務」等場景。

## 建議應用場景
- 長篇圖文報告與多模態文件深度解析
- 企業內部智慧軟體開發與視覺化介面協作代理人
- 大規模長上下文法律與合約合規審查

## 導入風險與治理提醒
採用 Apache-2.0 授權，商用相對安全。但身為 MoE 與視覺多模態混合模型，部署時需確保推論框架（如 vLLM/SGLang）完美支援其特殊的混合架構與 FP8 權重。此外，處理機敏視覺與文字資料時，需做好地端/私有雲資安隔離防護。

## 版本與追蹤歷史
- 2026-12-07: 釋出 Qwen4-35B-A3B-FP8 多模態開源模型，支援 FP8 量化與 MTP 模組加速。

## 參考來源
- https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
