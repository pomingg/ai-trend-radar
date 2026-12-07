---
card_id: gh-langfuse-langfuse
name: langfuse
category: agent-skill
enterprise_pillars:
- governance-security-eval
- ai-engineering
tags:
- ai-gateway
- evals
- evaluation
- langfuse
- llmops
- observability
- open-source
- opentelemetry
pm_score: 4.45
maturity: production-ready
deployment_mode: hybrid
license: NOASSERTION
github_repo: langfuse/langfuse
github_stars: 38317
primary_url: https://github.com/langfuse/langfuse
first_seen: '2026-12-07'
last_updated: '2026-12-07'
---

# langfuse

> **TL;DR**：開源 AI 工程平台，集成了 AI Gateway、智能體可觀測性、評估與提示詞管理。基於 OpenTelemetry 建構，支援企業自架或使用雲端服務。

- **主連結**：[https://github.com/langfuse/langfuse](https://github.com/langfuse/langfuse)
- **PM 評分**：`4.45 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`hybrid` | **授權**：`NOASSERTION`

## 解決的企業痛點
解決企業在導入多模型、大型語言模型（LLM）與複雜智能體（Agent）時，面臨的成本失控、難以追蹤除錯、缺乏系統化評估機制以及提示詞版本混亂等痛點。

## 技術優劣勢與評測對比
優勢：1. 社群活躍度高（超過 38k Stars），具備大規模生產環境驗證的實戰經驗；2. 提供完整的 AI Gateway、追蹤（Tracing）與評估（Evals）一站式功能；3. 支援彈性自架（Self-host）符合企業資安需求。劣勢/限制：部分進階管理與企業級多租戶功能需依賴雲端版或企業授權方案，且需在應用程式中埋入 SDK 進行整合。

## 應用場景的變化（Before → After）
Before：企業呼叫 LLM 宛如黑盒子，成本與 token 消耗無法精確歸戶，發生幻覺或錯誤時難以回溯除錯，提示詞散落各處難以版本控管。After：透過集中式 AI Gateway 與可觀測性平台，所有 AI 互動皆可追蹤、評估與成本控管，實現基於數據驅動的 AI 產品反覆運算流程。

## 企業 AI PM 視角（So What?）
對 AI PM 而言，Langfuse 是建構企業內部 LLMOps 基礎設施的絕佳開源選型。它能有效降低 TCO（透過 Gateway 進行負載平衡與快取）、加速除錯並確保合規性，建議列為導入生成式 AI 產品線的核心監控與治理工具。

## 建議應用場景
- 企業內部 LLM 應用之 API 呼叫統一閘道與成本監控
- 複雜 Agent 執行過程的追蹤、除錯與效能評估
- 多團隊協作之提示詞（Prompt）版本管理與實驗

## 導入風險與治理提醒
若採用自架模式，企業需自行維護底層資料庫與擴展性；若使用雲端版本，則需注意敏感資料傳輸與隱私合規問題，建議優先評估資安政策後決定部署模式。

## 版本與追蹤歷史
- 2026-12-07: 提供全方位開源 AI 工程平台，強化智能體可觀測性與評估功能。

## 參考來源
- https://github.com/langfuse/langfuse
