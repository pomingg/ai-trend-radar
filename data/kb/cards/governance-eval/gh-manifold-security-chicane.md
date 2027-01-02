---
card_id: gh-manifold-security-chicane
name: Chicane
category: governance-eval
enterprise_pillars:
- governance-security-eval
tags:
- agent
- ai-agents
- ai-security
- cyber-deception
- cybersecurity
- honeypot
- proxy
- security
pm_score: 4.0
maturity: poc-ready
deployment_mode: self-hostable
license: Apache-2.0
github_repo: manifold-security/chicane
github_stars: 379
primary_url: https://github.com/manifold-security/chicane
first_seen: '2027-01-02'
last_updated: '2027-01-02'
---

# Chicane

> **TL;DR**：Chicane 是一套專門針對 AI 攻擊者與自主 Agent 的開源欺騙代理與蜜罐系統。它透過攔截可疑請求並提供逼真的假資料（如無限迷宮、金絲雀憑證與影子寫入），在不消耗防守方 LLM 成本與維持 0 誤報的情況下消耗並誤導攻擊者。

- **主連結**：[https://github.com/manifold-security/chicane](https://github.com/manifold-security/chicane)
- **PM 評分**：`4.0 / 5.0` | **成熟度**：`poc-ready` | **部署模式**：`self-hostable` | **授權**：`Apache-2.0`

## 解決的企業痛點
解決傳統防禦機制（如回傳 403 錯誤）會給予 AI 自主 Agent 明確失敗信號、促使其持續變換路徑進行重試或突破防線的痛點；同時避免防禦端因頻繁呼叫 LLM 進行意圖檢測而產生高昂運算成本與誤報問題。

## 技術優劣勢與評測對比
技術優勢：0 誤報率、防守方 $0 LLM 運算成本、支援將攻擊者困在無限迷宮或返回假憑證/收據、提供日誌檢測與互動式重放儀表板。劣勢/限制：屬於應用層代理工具，需部署於前端網路架構中；對於非自主代理或傳統分佈式 DDoS 攻擊效果有限；需額外設定策略檔與管理蜜罐路徑。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：過去面對 AI 攻擊工具（如自動化滲透 Agent）探測系統時，系統通常直接封鎖或回傳 403 錯誤，導致攻擊者花數十分鐘繞過並最終可能取得權限；現在透過 Chicane，AI 攻擊者會被引導至高逼真度的假環境與無限迷宮中浪費時間，自主放棄或在幾分鐘內被安全隔離。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：這是一種典範轉移式的安全防禦策略，從「硬性阻斷」轉向「主動欺騙與資源消耗」。在規劃企業曝險資產防護時，可利用此類低成本、高效能的代理架構來消耗惡意 AI Agent 的資源，降低企業遭自動化滲透的成功率。

## 建議應用場景
- 防禦自主 AI 滲透測試工具（如 ARTEX 等 AI 攻擊 Agent）對企業 Web 應用的探測與漏洞利用
- 保護企業內部 API、管理介面或敏感端點不受自動化爬蟲與 AI 憑證 stuffing 攻擊
- 在資安事件調查中，作為蜜罐與監控代理來記錄並分析新型 AI 攻擊者的行為模式與路徑

## 導入風險與治理提醒
需注意欺騙代理產生的假資料（如憑證、收據）不可意外洩露真實系統的敏感內部資訊；此外，策略檔設定不當可能影響合法流量的邊界判斷，需配合 observe 與 shadow 階段逐步調校。

## 版本與追蹤歷史
- 2027-01-02: 開源發布針對 AI 攻擊者的欺騙代理與蜜罐系統（支援 check-log、proxy 與 shadow 模式）。

## 參考來源
- https://github.com/manifold-security/chicane
