---
card_id: gh-robtand-prismaquant
name: PrismaQuant
category: governance-eval
enterprise_pillars:
- models-and-tco
- ai-engineering
tags:
- cost-optimization
- fp4
- fp8
- inference
- llm
- mixed-precision
- quantization
- vllm
pm_score: 4.6
maturity: poc-ready
deployment_mode: self-hostable
license: NOASSERTION
github_repo: RobTand/prismaquant
github_stars: 105
primary_url: https://github.com/RobTand/prismaquant
first_seen: '2026-12-09'
last_updated: '2026-12-09'
---

# PrismaQuant

> **TL;DR**：結合 PACT v2 的混合精度 LLM 量化工具，支援 FP4、FP8 與 BF16 的動態分配；能在維持或超越原精度的情況下大幅縮減模型體積，並透過標準或外掛 vLLM 進行原生服務。

- **主連結**：[https://github.com/RobTand/prismaquant](https://github.com/RobTand/prismaquant)
- **PM 評分**：`4.6 / 5.0` | **成熟度**：`poc-ready` | **部署模式**：`self-hostable` | **授權**：`NOASSERTION`

## 解決的企業痛點
解決了傳統均勻量化（Uniform Quantization）常忽略模型中敏感線性層、導致特定任務精度崩潰的痛點，同時改善了手動調整量化配置耗時費力、部署時需修改推論引擎核心的限制。

## 技術優劣勢與評測對比
優勢：1. 採用 AURA 演算法（KL-Fisher 結合實際產出權重誤差），精準為每個權重矩陣選擇最佳格式（FP4/FP8/BF16），實測在 Qwen3.6-27B 5.5 bpp 下 ToolEvalBench 達到 91/100（優於全精度的 86）。2. 產出直接相容於未修改核心的 vLLM（透過 compressed-tensors），不需自訂核心就能在 Blackwell 等硬體上運行。3. 顯著縮減記憶體佔用（如 Ornith 35B 從 70GB 降至 23GB）。劣勢/限制：1. 依賴複雜的分配與驗證管線，硬體門檻與設定較高。2. GGUF 通道已宣告棄用。3. 超大模型（如 295B）驗證受限於硬體規模，品質需透過實機測試來確保。

## 應用場景的變化（Before → After）
Before：企業在部署大模型或 MoE 模型時，被迫在「全面量化導致準確度大跌（如 zero-shot 表現崩降）」或「維持高精度導致硬體成本高昂（需要更多 GPU 卡）」之間妥協。After：透過混合精度量化工具，企業能針對關鍵層保留高精度（如 BF16/FP8）、非關鍵層壓低至 FP4，在維持甚至提升特定任務能力（如 Tool Use）的同時，將顯存需求壓低數倍，使大模型能在單一或較少節點上經濟地正式運行。

## 企業 AI PM 視角（So What?）
對 AI PM 與架構師而言，這項技術提供了解決 TCO（總擁有成本）與模型精準度衝突的有效途徑。建議在導入高成本大模型或特定領域（如工具調用）代理時，評估混合精度量化方案來降低硬體支出，但需建立完善的端到端 KL 驗證流程以確保業務準確度。

## 建議應用場景
- 大型語言模型（LLM）與混合專家模型（MoE）的企業在地化（On-Premise）高成本效益部署
- 高要求的企業級 Agent 應用，透過混合精度保留工具調用（Tool-use）與推理 fidelity
- 在有限的硬體資源（如單一或少數 DGX Spark / Blackwell 節點）上運行超大型模型

## 導入風險與治理提醒
授權狀態不明（NOASSERTION），商用前需釐清基礎模型與量化產出之授權條款；此外，複雜的量化管線與運行環境（如特定 commit 的 vLLM plugin 依賴）可能增加維運與故障排除的複雜度。

## 版本與追蹤歷史
- 2026-12-09: 引入 PACT v2 混合精度率失真分配與 AURA 演算法，支援 FP4/FP8/BF16 混合配置，並整合 un-forked vLLM。

## 參考來源
- https://github.com/RobTand/prismaquant
