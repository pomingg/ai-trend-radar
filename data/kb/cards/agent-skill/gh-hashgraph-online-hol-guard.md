---
card_id: gh-hashgraph-online-hol-guard
name: HOL Guard
category: agent-skill
enterprise_pillars:
- governance-security-eval
- agentic-workflows
tags:
- ai-agent-security
- ai-antivirus
- claude-code
- devsecops
- firewall
- mcp-security
- prompt-injection
- security
pm_score: 4.6
maturity: production-ready
deployment_mode: self-hostable
license: Apache-2.0
github_repo: hashgraph-online/hol-guard
github_stars: 1331
primary_url: https://github.com/hashgraph-online/hol-guard
first_seen: '2027-01-02'
last_updated: '2027-01-02'
---

# HOL Guard

> **TL;DR**：針對 AI 代理的開源防毒與防火牆，在運行時（Runtime）攔截並阻擋提示詞注入、機密洩漏與風險工具調用。

- **主連結**：[https://github.com/hashgraph-online/hol-guard](https://github.com/hashgraph-online/hol-guard)
- **PM 評分**：`4.6 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`Apache-2.0`

## 解決的企業痛點
解決企業在導入 AI Agent、MCP 伺服器、外掛或 Skills 時，代理程式可能無意中執行高風險 Shell 指令、存取敏感檔案、下載惡意套件，導致資安漏洞與 Token 資源浪費的痛點。

## 技術優劣勢與評測對比
優勢：
1. 本地優先（Local-first）架構，保護企業隱私與敏感資料不外洩。
2. 支援 Claude、ChatGPT、Cursor、Grok 等主流 AI 代理與 harness。
3. 能有效節省高達 70% 的 Token 消耗與非必要成本。
4. 開源且具備良好的 DevSecOps 整合能力。
劣勢/限制：
1. 需要在部署環境中額外配置與維護運行時守衛層。
2. 對於極度複雜或新型態的混淆攻擊，仍需持續更新防護規則與特徵碼。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：過去企業使用 AI Agent 時，常因擔憂代理程式失控執行惡意指令或洩漏公司機密而不敢開放高權限工具；現在透過 HOL Guard 在運行時自動審查並阻擋風險動作，讓企業能安全地解鎖 AI Agent 的自動化潛能，大幅降低資安盲點。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：在規劃 Agentic Workflows 時，資安防護不能僅依賴 Prompt 提示詞約束，必須引入像 HOL Guard 這類具有實時攔截能力的防禦中介層，才能兼顧自動化效率與企業資安合規（Compliance）。

## 建議應用場景
- 企業內部軟體開發人員使用 Claude Code / Cursor 時的終端機與檔案存取安全防護
- 生產環境中 AI Agent 呼叫外部 MCP 伺服器與外掛時的即時行為審查
- 阻擋惡意提示詞注入（Prompt Injection）與機密憑證外洩

## 導入風險與治理提醒
須確保防護守衛層與現有 CI/CD 及代理框架的相容性，並定期更新開源特徵庫以因應不斷演進的 AI 攻擊手法。

## 版本與追蹤歷史
- 2027-01-02: 提供開源 AI 代理防毒與防火牆功能，支援運行時阻擋風險工具調用並節省高達 70% Token 費用。

## 參考來源
- https://github.com/hashgraph-online/hol-guard
