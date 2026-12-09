---
card_id: gh-promptfoo-promptfoo
name: promptfoo
category: enterprise-tool
enterprise_pillars:
- governance-security-eval
- ai-engineering
tags:
- ci-cd
- evaluation
- governance
- llm-eval
- rag
- red-teaming
- security
- vulnerability-scanning
pm_score: 4.85
maturity: production-ready
deployment_mode: self-hostable
license: MIT
github_repo: promptfoo/promptfoo
github_stars: 28182
primary_url: https://github.com/promptfoo/promptfoo
first_seen: '2026-12-09'
last_updated: '2026-12-09'
---

# promptfoo

> **TL;DR**：一套用於 LLM 提示詞、Agent 與 RAG 應用的自動化評測與紅隊測試（Red Teaming）開源工具，支援多模型交叉比較與 CI/CD 整合。

- **主連結**：[https://github.com/promptfoo/promptfoo](https://github.com/promptfoo/promptfoo)
- **PM 評分**：`4.85 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`MIT`

## 解決的企業痛點
解決企業在導入 LLM 時依賴手動憑感覺測試、難以量化提示詞改版成效，以及缺乏自動化資安漏洞掃眠與合規檢查的痛點。

## 技術優劣勢與評測對比
優勢：1. 支援宣告式配置，可無縫整合進現有 CI/CD 流程與 PR 審查；2. 評測過程100% 本地執行，確保企業資料與提示詞隱私；3. 支援 OpenAI、Anthropic、Azure、Bedrock、Ollama 等多種主流模型。劣勢/限制：1. 自動化紅隊測試與漏洞掃描產出的報告需要人工進一步審查與修補；2. 針對高度客製化的 Agent 互動邏輯，撰寫測試案例的學習曲線較陡峭。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：過去企業修改提示詞或更換底層模型只能靠人工隨機抽測、憑感覺上線，容易發生非預期的幻覺或安全漏洞；導入後，能在 CI/CD 階段自動化執行數百個測試案例與紅隊攻擊模擬，以量化指標決定是否核准上線。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：這是建立企業級 LLM 治理（Governance）與 MLOps 品質門禁的關鍵基礎建設。建議將其納入所有生成式 AI 專案的標準開發流程中，作為管控輸出品質與資安風險的自動化防線。

## 建議應用場景
- LLM 提示詞（Prompt）變更的自動化迴歸測試與效能對比
- 企業內部 RAG 系統與 AI Agent 的資安紅隊測試與弱點掃描
- CI/CD 流程中的 AI 應用合規檢查與 Pull Request 程式碼安全掃描

## 導入風險與治理提醒
採用 MIT 開源授權，程式碼與評測資料可在地端運行，資安風險低。但需注意紅隊測試生成的攻擊向量可能無法涵蓋所有企業特定業務邏輯的惡意輸入，仍需搭配人工合規審查。

## 版本與追蹤歷史
- 2026-12-09: 基於 GitHub 超過 28k Stars 的成熟開源專案，目前已廣泛應用於生產環境並支援主流多模態與文字大模型評測。

## 參考來源
- https://github.com/promptfoo/promptfoo
