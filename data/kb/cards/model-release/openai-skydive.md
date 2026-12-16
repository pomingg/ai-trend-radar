---
card_id: openai-skydive
name: OpenAI Skydive
category: model-release
enterprise_pillars:
- models-and-tco
- agentic-workflows
tags:
- agentic-workflow
- computer-use
- mac-os
- openai
- performance
- real-time
- realtime
- webrtc
pm_score: 4.5
maturity: production-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://latent.space/p/ainews-template-substack-style-6ccd999f58f86e89/
first_seen: '2026-12-16'
last_updated: '2026-12-16'
---

# OpenAI Skydive

> **TL;DR**：OpenAI 推出適用於 Mac 的即時電腦操作（Computer Use）模式 Skydive，透過串流影片與語音音訊端到端輸入，實現比傳統截圖迴圈快 10 到 26 倍的互動反應。

- **主連結**：[https://latent.space/p/ainews-template-substack-style-6ccd999f58f86e89/](https://latent.space/p/ainews-template-substack-style-6ccd999f58f86e89/)
- **PM 評分**：`4.5 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
傳統 Computer Use 採用「截圖-傳送-動作-再截圖」的慢速迴圈，導致任務耗時過長（如 OSWorld 測試每任務需 11 分鐘）且無法即時打斷，嚴重影響使用者體驗與自動化效率。

## 技術優劣勢與評測對比
優勢：
1. 速度革命：反應速度比舊版快 17x（預設）至 26x（最快），在 OSWorld 2.1 測試中，單一任務時間從 11 分鐘縮短至約 2 分鐘。
2. 架構創新：改用 WebRTC 串流整段桌面影片與語音音訊，模型能感知動態，支援邊說邊做、中途打斷。
3. 人機協同：將輸入範式推進至「思考的速度」，並展現極佳的無障礙應用潛力。
劣勢/限制：
1. 硬體與平台限制：目前僅支援 macOS（Windows 需等後續推出）。
2. 地理與訂閱限制：僅開放予特定地區（排除 EEA、UK 與瑞士）的 ChatGPT Pro 及 Business Premium 用戶。
3. 系統依賴：仍受限於第三方應用程式本身的執行反應速度。

## 應用場景的變化（Before → After）
Before: 企業或開發者使用 AI 進行電腦自動化操作時，AI 像「看幻燈片」般緩慢且僵硬，無法即時糾正或跟上對話節奏，僅能執行低互動性任務。
After: AI 與人類同時檢視同一個桌面與畫面，支援語音即時打斷與引導，使複雜的雲端主機操作、在地軟體測試、影音剪輯等工作流程能夠以人類或超越人類的速度流暢完成。

## 企業 AI PM 視角（So What?）
對 AI PM 而言，這標誌著桌面級 Agent 互動從「批次/非同步請求」邁入「即時串流互動」時代。在產品規劃上，應評估將語音/視訊串流模型導入內部工作流程自動化、客戶支援或無障礙工具，並注意跨平台支援（Windows/Linux）的藍圖規劃以避免過早綁定單一作業系統。

## 建議應用場景
- 軟體開發人員透過語音與文字即時導航雲端主機控制台與本地端組建測試
- 肢體障礙或需要高效率輔助的專業工作者以純語音即時操作專業軟體（如 Adobe Premiere）
- 企業內部複雜的多步驟合規審查與跨系統資料填寫自動化

## 導入風險與治理提醒
即時控制作業系統帶來高度資安風險，若模型誤判或遭受惡意提示詞注入，可能直接在使用者電腦上執行危險指令。企業導入時需嚴格控管存取權限、沙盒隔離機制，並注意 GDPR 等地區隱私與資料傳輸規範。

## 版本與追蹤歷史
- 2026-12-16: OpenAI 於 2026 年 12 月發布 Skydive，主打 Mac 即時串流 Computer Use，實現 10x-26x 速度提升。

## 參考來源
- https://latent.space/p/ainews-template-substack-style-6ccd999f58f86e89/
