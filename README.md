# AI Trend Radar — 企業 AI 導入市場趨勢追蹤與知識庫 Agent

專為 **企業 AI 導入（跨產業）AI PM** 打造的自動化市場情報系統：
- **多層廣蒐**：L1 大廠官方 RSS / GitHub Releases、L2 GitHub Skills/MCP/Enterprise 工具與 Hugging Face、L3 Hacker News / Reddit / 一線工程部落格。
- **Gemini + Claude 雙模型路由**：依任務自動分流（高量濾噪與向量用 Gemini；深度趨勢週報與顧問問答用 Claude），任一家觸發額度上限（429/Quota）自動備援切換。
- **雙層可反查知識庫**：自動將高分項目拆解為獨立實體知識卡（`data/kb/cards/` Markdown + `data/radar.db` SQLite FTS5 與向量混合檢索），並同步至 **Notion**。
- **全自動排程推送**：透過 **GitHub Actions** 每日 08:00 推播 HTML Email 日報、每週一 08:30 推播深度趨勢週報。

---

## 1. 本機快速啟動（Windows PowerShell）

```powershell
cd "d:\AI agents\ai-trend-radar"
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"

# 複製環境變數範本並填入您的金鑰
Copy-Item .env.example .env
```

### 常用指令
```powershell
# 檢查設定與知識庫狀態
ai-trend-radar status

# 離線/不消耗 Token 測試資料抓取與去重
ai-trend-radar run-daily --dry-run

# 執行完整日報（可加 --no-email 或 --no-notion 單獨測試）
ai-trend-radar run-daily

# 執行每週深度趨勢簡報
ai-trend-radar run-weekly

# 驗證 Notion 連線與資料庫欄位
ai-trend-radar notion-check

# 依企業應用需求反查知識庫（由 AI 顧問比較候選工具/模型/Skills）
ai-trend-radar query "我們想做內部合約 PDF 表格解析 Agent，希望可私有化部署且開源授權友善"

# 快速混合關鍵字搜尋（不呼叫生成式 LLM）
ai-trend-radar search "mcp server" --deployment self-hostable
```

---

## 2. 環境變數設定指南

### A. Gemini 與 Claude API Key（雙模型互補）
- **Gemini API Key**：前往 [Google AI Studio](https://aistudio.google.com/apikey) 建立，提供免費額度與高性價比 Flash / Embedding 模型。
- **Anthropic (Claude) API Key**：前往 [Anthropic Console](https://console.anthropic.com/) 建立（提醒：Claude Pro/Max 網頁版訂閱與 Console API 帳單分開計費；若有 API 額度或開發者 Credits 填上即可自動啟用雙模型路由與備援）。
- **只填其中一家也能完整運作**：系統會自動將所有任務導向已設定的那一家；兩家都填則會依 `config/settings.yaml` 最佳分工並互為備援。

### B. Email 推送設定（免費 Gmail SMTP）
1. 開啟 Google 帳戶兩步驟驗證。
2. 前往 [Google 應用程式密碼](https://myaccount.google.com/apppasswords) 產生一組 16 碼密碼。
3. 在 `.env` 填入：
   ```env
   EMAIL_PROVIDER=smtp
   EMAIL_FROM=你的信箱@gmail.com
   EMAIL_TO=收件信箱@gmail.com
   SMTP_HOST=smtp.gmail.com
   SMTP_PORT=587
   SMTP_USER=你的信箱@gmail.com
   SMTP_PASSWORD=剛剛產生的16碼密碼
   ```

### C. Notion 知識庫設定（雙資料庫）
1. 前往 [Notion Integrations](https://www.notion.so/my-integrations) 建立一個 Internal Integration，複製 `NOTION_API_KEY`。
2. 在 Notion 建立兩個 Database，並分別點擊右上角 `... -> Connections` 加入剛建立的 Integration：

**Database 1：AI Knowledge Cards（`NOTION_CARDS_DB_ID`）** — 欄位名稱與型態：
| 欄位名稱（區分大小寫） | Notion 欄位型態 |
|---|---|
| `Name` | Title |
| `Card ID` | Text (Rich text) |
| `Category` | Select |
| `Enterprise Pillars` | Multi-select |
| `Tags` | Multi-select |
| `PM Score` | Number |
| `Maturity` | Select |
| `Deployment` | Select |
| `URL` | URL |
| `License` | Text (Rich text) |
| `First Seen` | Date |
| `Last Updated` | Date |

**Database 2：AI Trend Reports（`NOTION_REPORTS_DB_ID`）** — 欄位名稱與型態：
| 欄位名稱（區分大小寫） | Notion 欄位型態 |
|---|---|
| `Title` | Title |
| `Report Type` | Select |
| `Date` | Date |
| `Item Count` | Number |
| `Top Themes` | Multi-select |

3. 從資料庫網址複製 32 碼 Database ID 填入 `.env`，執行 `ai-trend-radar notion-check` 驗證即可。

---

## 3. 啟用 GitHub Actions 全自動排程

1. 在 GitHub 建立一個 **Private Repository**（例如 `ai-trend-radar`），將本資料夾 Push 上去。
2. 前往 Repo 的 **Settings → Secrets and variables → Actions → New repository secret**，新增：
   - `GEMINI_API_KEY` / `ANTHROPIC_API_KEY`
   - `EMAIL_PROVIDER`（填 `smtp`）、`EMAIL_FROM`、`EMAIL_TO`、`SMTP_HOST`（`smtp.gmail.com`）、`SMTP_PORT`（`587`）、`SMTP_USER`、`SMTP_PASSWORD`
   - `NOTION_API_KEY`、`NOTION_CARDS_DB_ID`、`NOTION_REPORTS_DB_ID`
3. 前往 **Actions** 分頁，手動點選 **Enterprise AI Radar (Wed & Sat) → Run workflow** 測試一次。之後系統即會於 **每週三、每週六台灣時間 09:00** 自動執行並將更新後的 `data/` 知識庫自動 Commit 回 Repo 保存！（週報 `Weekly Enterprise AI PM Brief` 保留為隨時可手動一鍵觸發）
