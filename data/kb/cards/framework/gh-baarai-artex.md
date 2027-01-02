---
card_id: gh-baarai-artex
name: ARTEX
category: framework
enterprise_pillars:
- governance-security-eval
- agentic-workflows
tags:
- autonomous-agents
- golang
- penetration-testing
- red-teaming
- sandboxing
- security
pm_score: 4.0
maturity: production-ready
deployment_mode: self-hostable
license: AGPL-3.0
github_repo: BaaRai/ARTEX
github_stars: 62083
primary_url: https://github.com/BaaRai/ARTEX
first_seen: '2027-01-02'
last_updated: '2027-01-02'
---

# ARTEX

> **TL;DR**：ARTEX 是一個基於 Go 語言開發的自主滲透測試平台，結合多代理（Multi-agent）架構、確定性驗證器與隔離沙盒，提供可重放的資安攻擊證明與自動化資安檢測能力。

- **主連結**：[https://github.com/BaaRai/ARTEX](https://github.com/BaaRai/ARTEX)
- **PM 評分**：`4.0 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`AGPL-3.0`

## 解決的企業痛點
解決了傳統 AI 漏洞掃描器容易產生「幻覺」與無法驗證真偽的痛點，並避免將企業敏感程式碼或內部網路拓樸傳送到外部雲端資安服務的隱私風險。

## 技術優劣勢與評測對比
優勢：
1. 具備確定性 Go 語言驗證引擎（處理 SQLi、Race Condition、JWT 等），不依賴 LLM 做最後決策，確保結果準確。
2. 支援可重放的 PoC 證件包（內含封包與執行腳本），便於開發團隊進行修復驗證。
3. 高度企業安全隔離：支援 Docker/K8s 沙盒、Linux Landlock 與網路出口白名單。
4. 模型無關（Model-agnostic）：支援 Anthropic、OpenAI、Ollama 等本地或雲端模型。

劣勢/限制：
1. 採用 AGPL-3.0 授權，企業內部修改並作為 SaaS 服務對外提供時需注意開源合規風險。
2. 自主滲透測試若設定失當或缺乏預算控制（Token/Turn budgets），可能對目標系統造成效能衝擊或阻斷服務。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：
過去：企業資安檢測依賴人工滲透測試（耗時且昂貴）或傳統自動化掃描器（誤報率高、僅輸出報表無法直接重現）。
現在：透過 ARTEX 自主代理進行日常持續性紅隊演練，自動化產生可重放的 HTTP 流量驗證包，並在隔離沙盒中安全執行，大幅降低漏洞確認與修復的時間成本。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：這是一個展示「LLM 做規劃/意圖拆解 + 確定性傳統程式碼（Go）做精準執行與驗證」的混合架構典範。在資安與高風險自動化領域，絕對不能完全信任 LLM 的輸出，必須搭配確定性驗證器（Deterministic Verifiers）與嚴格的執行邊界（Sandboxes）才能落地生產環境。

## 建議應用場景
- 企業內部 Web 應用程式與 API 的持續性自動化滲透測試
- 雲端資安態勢與 Active Directory/K8s 攻擊路徑圖譜分析
- 修復後的漏洞重放與驗證（Fix verification workflow）

## 導入風險與治理提醒
需注意 AGPL-3.0 授權條款對企業內嵌或商業化改造的限制；自主代理執行攻擊測試時應嚴格設定目標雜訊控制器、Token 與回合預算（Budgets），並在授權的靶場或隔離環境運行以避免造成法律與營運風險。

## 版本與追蹤歷史
- 2027-01-02: 基於 Go 語言重構並擴展，支援隔離沙盒、確定性驗證器與可重放 PoC 證件包的自主滲透測試平台。

## 參考來源
- https://github.com/BaaRai/ARTEX
