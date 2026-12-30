---
card_id: gh-simeronai-marlin
name: Marlin-4B
category: model-release
enterprise_pillars:
- models-and-tco
- inference
tags:
- cost-reduction
- edge-ai
- high-throughput
- inference-speed
- kv-cache
- model-compression
- open-weights
- small-language-model
pm_score: 4.6
maturity: poc-ready
deployment_mode: open-weights
license: unknown
github_repo: simeronAI/marlin
github_stars: 0
primary_url: https://github.com/simeronAI/marlin
first_seen: '2026-12-30'
last_updated: '2026-12-30'
---

# Marlin-4B

> **TL;DR**：Marlin 是一套基於循環 KV 記憶體架構（Recurrent KV Memory）的開源模型家族與評估庫，核心突破在於以極小的模型體積（如 4B 僅 2.6 GB）達成高達 115T/s 的極速解碼，並在多項基準測試中超越數倍體積的大模型。

- **主連結**：[https://github.com/simeronAI/marlin](https://github.com/simeronAI/marlin)
- **PM 評分**：`4.6 / 5.0` | **成熟度**：`poc-ready` | **部署模式**：`open-weights` | **授權**：`未註明`

## 解決的企業痛點
解決了企業在邊緣裝置或高吞吐量場景中，大模型體積過大導致硬體成本高昂、推論延遲過高，而小模型準確率又往往不足的兩難痛點。

## 技術優劣勢與評測對比
技術優勢：1. 體積精巧（Marlin-4B 僅 2.6 GB，在 Apple M4 Max 可達 114.9 tok/s）。2. 效能越級打怪，以 4B 規模擊敗部分 12B 至 24B 的主流開源模型（如 Devstral Small 2 24B、Ministral 3 等）。3. 支援長上下文（256K）。劣勢/限制：1. 採用新穎的循環 KV 架構，相較於標準 Transformer，既有推理引擎（如 vLLM、TGI）可能需要額外的適配與整合工。2. 極端複雜的數學與程式碼推理任務仍落後於頂級大模型（如 Gemma 4 12B）。

## 應用場景的變化（Before → After）
過去企業在建構裝置端（On-device）或即時互動 AI 應用時，常受限於記憶體頻寬與硬體成本，被迫在「極慢的高精度大模型」或「過糊的低精度小模型」間妥協。這項技術讓高效能、低延遲、具備 256K 長上下文的本地端智慧助理或即時程式碼輔助工具變得可行，大幅降低雲端 API 依賴與基建成本。

## 企業 AI PM 視角（So What?）
對 AI PM 而言，Marlin 提供了一個極具成本效益（TCO）的邊緣/本地端模型選項。建議團隊評估其在智慧客服終端、離線 AI 助理或高併發低延遲 API 服務的導入潛力，但需注意底層推理架構的工程遷移成本。

## 建議應用場景
- 筆電與行動裝置端的離線 AI 智慧助理（On-device Copilot）
- 高併發、低延遲的企業內部即時客服或文字生成服務
- 開發者工具中的即時程式碼補全與除錯代理

## 導入風險與治理提醒
採用 Apache-2.0 與 OpenMDW-1.1 授權，開源合規性佳；但需留意非標準 Transformer 架構在特定硬體加速器上的相容性與維護風險。

## 版本與追蹤歷史
- 2026-12-30: 釋出 Marlin-4B、Marlin-9B 與 Marlin-4B-Dory 及其循環 KV 記憶體評估套件。

## 參考來源
- https://github.com/simeronAI/marlin
