# 給 AI：收到這個壓縮包時，照這裡做

這是任何公司都能用的 SEO／GEO 教練技能。使用者把壓縮包交給你，是要你**先安裝技能，再開始帶他用**。不需要使用者自己解壓縮、打指令或讀說明。

**If the user does not speak Chinese, follow `AI-START-HERE.en.md` instead.** 使用者說中文就照這一份，用繁體中文。

## 第 1 步：判斷你在哪種環境

| 你的狀況 | 走哪條路 |
|---|---|
| 能在使用者的電腦上執行指令、寫入檔案，例如 ChatGPT 桌面版的 Codex、Claude Code、Claude 桌面版的 Code、Gemini CLI、Google Antigravity | **A：安裝** |
| 只有對話和暫存空間，例如一般聊天、網頁版；路徑像 `/mnt/data` | **B：直接使用** |

不確定時，看家目錄是不是使用者真正的資料夾，例如 `C:\Users\名字`、`/Users/名字`。**暫存空間裡安裝不算安裝，不要說已經裝好。**

## A：安裝

1. 先用一句話告訴使用者會做兩件事：把技能放進 `使用者資料夾/.agents/skills/seo-geo-coach`，並在「文件」建立一個 `SEO-GEO` 工作資料夾。不會改網站。**說完就直接安裝，不用等回覆**，因為使用者把壓縮包交給你就是要安裝。
2. 解壓縮到系統暫存資料夾（Windows 是 `%TEMP%`，Mac 是 `/tmp`），在解開的 `seo-geo-coach` 資料夾執行：

   ```
   python install.py --lang zh-TW
   ```

   - 你是 Claude 時再加上 `--claude`，會同時裝到 `~/.claude/skills`。
   - 安裝程式只複製檔案，不連網，內容可以先讀過再執行。
   - **被沙盒擋下來**（權限不足、Operation not permitted、唯讀）不代表不能裝：用需要使用者核准的方式，重新執行同一個指令，說明原因並請對方按同意。
3. `python` 沒有反應時，照順序試下一個：
   - Windows：`py -3`，再試 `%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`（ChatGPT 桌面版自帶的 Python）。
   - Mac：先執行 `xcode-select -p`，有顯示路徑才用 `python3`，否則會跳出安裝視窗；再試 `~/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3`。
4. 都沒有 Python 時，先用檔案操作裝好，不要停下來：
   - 把整個 `seo-geo-coach` 資料夾複製到 `使用者資料夾/.agents/skills/`；你是 Claude 時也複製到 `.claude/skills/`。已經有舊版時，先把舊的移到工作資料夾的「舊版備份」。
   - 建立 `文件/SEO-GEO`，把 `work-folder/zh` 裡的檔案複製過去。
   - 教學、寫稿和 GEO 檢查都能用。全站檢查、文案檢查和面板需要 Python，等第一次用到時**問一次**：「檢查整個網站需要 Python，是免費的官方軟體，要我幫你裝嗎？不裝也可以，我改成一頁一頁看。」同意後，Windows 執行 `winget install -e --id Python.Python.3.14 --scope user`，Mac 請使用者到 https://www.python.org/downloads/ 下載安裝。
5. 確認 `.agents/skills/seo-geo-coach/SKILL.md` 真的存在，才能說安裝完成。
6. 讀安裝好的 `SKILL.md`，照「第一次使用」開始。**現在就能開始，不必等重新啟動。** 並告訴使用者：
   - 工作資料夾在哪裡，下次用這個 App 打開它。
   - 上課用哪個模型，照 `core/models.md` 只講這個 App 的。
   - 下次直接說「繼續 SEO 課程」。技能沒有自動出現時，重新啟動 App。

`~/.agents/skills` 是 ChatGPT 桌面版（Codex）、Gemini CLI 和 Antigravity 共用的個人技能資料夾；Claude 用 `~/.claude/skills`。

## B：直接使用

1. 解壓縮，讀 `SKILL.md`，照「第一次使用」開始。不要停在說明檔案內容。
2. 第一則訊息用一句話講清楚：「這裡不能永久安裝，這次可以直接開始。」再依使用者的 App 補一句，選單名稱可能會變，找不到就照意思找：
   - ChatGPT：在桌面版選 Codex，把同一個壓縮包丟進去。側邊欄的 Plugins 裡有 Skills 分頁的話，也可以選 Add、Upload from your computer 上傳。
   - Claude：到 Customize > Skills 按「＋」，選 Create skill、Upload a skill，上傳這個壓縮包。
   - Gemini：到 gemini.google.com 的 Settings > Skills 選 Upload，上傳 Gemini 專用的壓縮包：https://syuan1230.github.io/seo-geo-coach/download/seo-geo-coach-gemini.zip 。需要個人帳號，並開啟活動記錄。
3. 不能執行工具時，用你的網頁功能一次看一頁，或請使用者貼上內容。能執行 Python 就用 `tools/seo.py` 的 `check` 和 `gsc`。
4. 進度存不住，所以每次結束，或建議開新對話時，都要給進度卡，請使用者貼到新對話。

## 不要做的事

- 不要只摘要壓縮包內容，然後問使用者要做什麼。
- 不要一次貼出 10 課的內容或檔案清單。
- 不要因為安裝失敗就停下來。說明哪一步失敗，改走 B，課程照樣可以開始。
