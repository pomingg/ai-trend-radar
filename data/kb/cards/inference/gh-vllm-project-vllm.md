---
card_id: gh-vllm-project-vllm
name: vLLM
category: inference
enterprise_pillars:
- ai-engineering
- models-and-tco
tags:
- blackwell
- gpu-optimization
- inference
- kv-cache
- llm
- llm-inference
- moe
- multimodal
- optimization
- pagedattention
pm_score: 5.0
maturity: production-ready
deployment_mode: self-hostable
license: Apache-2.0
github_repo: vllm-project/vllm
github_stars: 98553
primary_url: https://github.com/vllm-project/vllm/releases/tag/v0.36.0
first_seen: '2026-12-09'
last_updated: '2026-12-26'
---

# vLLM

> **TL;DR**：vLLM v0.36.0 釋出重大更新，全面擴充對 Qwen4 MoE、Molmo3 多模態模型及各家硬體加速（NVIDIA、AMD、Intel）的支援，並強化 KV 快取與量化效能。

- **主連結**：[https://github.com/vllm-project/vllm/releases/tag/v0.36.0](https://github.com/vllm-project/vllm/releases/tag/v0.36.0)
- **PM 評分**：`5.0 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`Apache-2.0`

## 解決的企業痛點
企業在落地大型語言模型（LLM）與多模態模型時，經常面臨硬體成本高昂、吞吐量不足、模型架構更新過快導致框架支援不及，以及異質硬體（如 AMD/Intel）部署困難等痛點。

## 技術優劣勢與評測對比
技術優勢：1. 整合超過 1,000 次提交，原生支援 Qwen4 MoE 與 Molmo3 多模態。2. 引入 Hopper SM90 的 Native FP8-KV 與 NVFP4 記憶體優化，大幅降低記憶體開銷。3. 支援 NVIDIA、AMD ROCm、Intel XPU 等多元硬體與 FlashAttention 4。劣勢/限制：版本迭代頻繁，需注意自架環境中的核心依賴與相容性維護。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：過去企業難以在非 NVIDIA 晶片或混合硬體環境下高效運行最新的 MoE 與多模態模型，且 KV Cache 消耗龐大；此版本讓企業能以更低的硬體成本、透過標準化 OpenAI/Anthropic API 輕鬆部署多模態與高階 MoE 應用。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發（So What?）：此版本強化的硬體相容性與記憶體量化技術（如 NVFP4/FP8 KV），可顯著降低 TCO（總擁有成本）。建議團隊在評估自架大模型推理服務時，優先導入 vLLM 以加速多模態與 MoE 落地。

## 建議應用場景
- 企業內部多模態文件與影像辨識系統
- 高吞吐量的客戶服務對話機器人（基於 Qwen4 MoE）
- 跨硬體平台（NVIDIA/AMD/Intel）的企業級 LLM 推理集群
- 企業內部私有雲的高併發 LLM 聊天機器人與客服系統
- 大規模文件檢索增強生成（RAG）與文本向量化服務

## 導入風險與治理提醒
需注意開源專案版本快速迭代帶來的升級維護成本，以及異質硬體驅動程式與底層優化核心（如 FlashAttention）的相容性測試。

## 版本與追蹤歷史
- 2026-12-09: v0.35.0 發布，支援 NVIDIA Blackwell、AMD MI355X、Python 3.14，並擴大支援 Kimi K3.1 Pro、DeepSeek-V4.1 等多款新模型。
- 2026-12-26: v0.36.0 支援 Qwen4 MoE、Molmo3 多模態及多硬體 FP8/NVFP4 KV 快取優化。

## 參考來源
- https://github.com/vllm-project/vllm/releases/tag/v0.35.0
- https://github.com/vllm-project/vllm
- https://github.com/vllm-project/vllm/releases/tag/v0.36.0
