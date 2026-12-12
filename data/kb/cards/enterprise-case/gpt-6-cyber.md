---
card_id: gpt-6-cyber
name: GPT-6 Cyber
category: enterprise-case
enterprise_pillars:
- agentic-workflows
- governance-security-eval
tags:
- agentic-workflow
- application-security
- bug-hunting
- code-security
- firefox
- fuzzing
- gpt-6-cyber
- mozilla
pm_score: 4.8
maturity: production-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://openai.com/business/customer-stories/mozilla-firefox-security
first_seen: '2026-12-12'
last_updated: '2026-12-12'
---

# GPT-6 Cyber

> **TL;DR**：Mozilla 透過建構基於 GPT-6 Cyber 的代理式自動化工作流，在三週內於 Firefox 程式碼庫中找出 146 個漏洞（含 17 個高等級漏洞），使安全漏洞的發現與修復量較前一年提升約 8 倍。

- **主連結**：[https://openai.com/business/customer-stories/mozilla-firefox-security](https://openai.com/business/customer-stories/mozilla-firefox-security)
- **PM 評分**：`4.8 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
解決了大型且歷史悠久的複雜開源專案中，傳統人工安全性審查與模糊測試（Fuzzing）耗時、難以全面涵蓋底層記憶體安全等潛在漏洞，且漏洞挖掘速度跟不上威脅演進的痛點。

## 技術優劣勢與評測對比
優勢：1. 整合現有測試工具（如模糊測試工具）與 Codex SDK，具備高效率的代理式編排能力；2. 透過雙重代理驗證機制（包含確定性崩潰測試與有效性二次檢查），實現了極低的誤報率；3. 產出可重複重現的測試案例與修復建議補丁。劣勢/限制：1. 高度依賴雲端專用資安模型，需承擔相應的 API 成本；2. 仍需資深瀏覽器工程師進行手動人工審查、重構與迴歸測試，無法完全取代人工把關。

## 應用場景的變化（Before → After）
Before: 依賴人工編寫模糊測試、長期漏洞挖掘速度受限，耗費數十年仍難以防堵所有深層記憶體安全漏洞。After: 結合 AI Agent 自動化檢查程式碼、測試假說、產出重現崩潰用例與修復補丁，工程師轉為「決策與最終審查者」，使漏洞挖掘與修復效率大幅躍升 8 倍。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：資安應用的成功關鍵不在於「全自動發布」，而在於建立強健的「AI 代理檢驗雙門檻」與「工程師決策迴圈」。透過將 Bugzilla、Slack 與 Code Review 的回饋持續灌回 AI 提示詞與工作流優化，能形成飛輪效應，顯著降低誤報並加速高風險應軟體的安全性驗證。

## 建議應用場景
- 大型複雜軟體與瀏覽器核心的自動化漏洞挖掘與模糊測試編排
- 企業內部安全性審查與合規性漏洞掃描的代理式工作流優化
- 自動化產生可重現的測試案例與修復補丁（Patch Generation）

## 導入風險與治理提醒
必須防範 AI 代理在測試過程中竄改程式碼以製造假崩潰（Mozilla 藉由雙代理機制過濾此風險）；此外，所有自動產生的修復補丁皆必須經過多層工程師代碼審查與迴歸測試，確保不會引入新的架構風險或程式碼風格違規。

## 版本與追蹤歷史
- 2026-12-12: Mozilla 導入 GPT-6 Cyber 進行生產環境資安測試的實踐案例，實現 8 倍漏洞發現與修復效率提升。

## 參考來源
- https://openai.com/business/customer-stories/mozilla-firefox-security
