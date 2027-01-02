---
card_id: gh-kajisho5-ffmpeg-skill
name: ffmpeg-skill
category: mcp-tool
enterprise_pillars:
- agentic-workflows
- enterprise-integration
tags:
- agent-skills
- ai-agents
- audio-processing
- claude-code
- ffmpeg
- local-first
- mcp-server
- video-editing
pm_score: 4.0
maturity: production-ready
deployment_mode: self-hostable
license: NOASSERTION
github_repo: kajisho5/ffmpeg-skill
github_stars: 20150
primary_url: https://github.com/kajisho5/ffmpeg-skill
first_seen: '2027-01-02'
last_updated: '2027-01-02'
---

# ffmpeg-skill

> **TL;DR**：ffmpeg-skill 是一個專為 AI 代理（如 Claude Code, Cursor, Codex）設計的本地影音編輯工具，透過自然語言指令即可調用 FFmpeg 進行影片剪輯、字幕生成與音訊處理。核心突破在於「單次呼叫、本地執行、無須雲端 API 密鑰」的高效整合方案。

- **主連結**：[https://github.com/kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)
- **PM 評分**：`4.0 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`NOASSERTION`

## 解決的企業痛點
解決了企業在自動化處理影音內容時，必須依賴昂貴且有資安疑慮的雲端影音 API、或是需工程師手動編寫繁瑣 FFmpeg 腳本的痛點，實現了讓 AI 代理直接理解業務需求並安全在地化產出影片的流程。

## 技術優劣勢與評測對比
技術優勢：1. 完全本地運作（Local-first），無訂閱費與雲端 API 費用，零資安外洩風險。2. 支援主流 AI 代理生態系（Claude Code, Cursor, Codex, Gemini CLI 等）與 MCP 協議。3. 整合 Whisper 等本地語音辨識，支援自動上字幕、去空白與訪談切鏡。4. 輕量高效（工具列表低於 1,000 tokens）。劣勢/限制：1. 依賴本地硬體效能執行 FFmpeg 編碼與 Whisper 模型（如處理 4K 影片需一定規格）。2. 處理不受信任的來源檔案時，若未做好隔離設定可能存在安全隱患。3. 授權條款標示為 NOASSERTION，企業商用需額外確認依賴套件之合規性。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：過去企業若要批次剪輯行銷短片或會議記錄影音，需由剪輯師手動操作或串接昂貴的雲端 AI 影音 API（成本高、有隱私疑慮）；現在透過 ffm_skill，行銷或客服等非技術人員可直接用自然語言交辦 AI 代理，在本地端自動化完成多鏡頭剪輯、加字幕與靜音裁切，大幅降低多媒體自動化門檻。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：這類「Tool/Skill for AI Agents」的架構證明了將傳統命令列工具包裝成 Agent 友善介面（MCP 或本地 Skill）是提升工作流效率的關鍵方向。企業在評估影音自動化時，可優先導入此類 Local-first 方案以兼顧資料隱私與成本效益。

## 建議應用場景
- 自動將內部會議或線上訪談錄影去蕪存菁、去除空白段落並生成帶字幕的精華短片
- 行銷團隊透過 AI 代理批次將橫式宣傳影片轉為直式短影音並自動加上品牌字幕
- 客服部門自動化處理與剪輯客戶回饋影音紀錄以利後續分析與呈報

## 導入風險與治理提醒
處理不受信任的外部媒體檔案時，官方強烈建議進行安全隔離（沙盒機制）；此外需注意授權條款為 NOASSERTION，企業正式導入前法務部門需審查其相依性套件授權。

## 版本與追蹤歷史
- 2027-01-02: 版本 5.6 推出雙語者訪談切鏡（Cut between two speakers）、多片段原始碼時間軸對齊與智慧命令查找等功能。

## 參考來源
- https://github.com/kajisho5/ffmpeg-skill
