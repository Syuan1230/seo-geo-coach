# 來源與授權

[English](CREDITS.en.md)

這個套件以 MIT 授權釋出（見 `LICENSE`）。教材由八個 MIT 授權的開源專案改編而成，工具另外寫成。

| 模組 | 來源 | 用了什麼 |
|---|---|---|
| `modules/coach` | [seo-coach](https://github.com/akseolabs-seo/seo-coach) | 完整教材、練習、Search Console 面板 |
| `modules/audit` | [claude-seo](https://github.com/AgriciDaniel/claude-seo) | 單頁、技術、結構化資料、多語言、圖片與前後比較流程 |
| `modules/geo` | [geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude)，另含 claude-seo 的 Google 官方資料整理 | 可引用性、品牌提及、平台檢查 |
| `modules/writing` | [claude-blog](https://github.com/AgriciDaniel/claude-blog)，另含 claude-seo 的內容規劃 | 規劃、寫稿、改稿、查證與文章範本 |
| `modules/humanize` | [Humanizer-zh-TW](https://github.com/kevintsai1202/Humanizer-zh-TW)（2026-09-25 版） | 繁體中文去 AI 腔 |
| `modules/humanize` | [humanizer](https://github.com/blader/humanizer) 5.0.2 | 英文去 AI 腔的主要規則 |
| `modules/humanize` | [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) 3.43.0 | 英文改稿原則與詳細用詞表 |
| `modules/humanize` | [yomiyasu](https://github.com/nanaism/yomiyasu) 3.6.1 | 日文改稿原則、翻譯腔與用詞整理 |

- 各專案的授權全文在 `licenses/` 和 `modules/coach/LICENSE`。claude-blog 和 avoid-ai-writing 的 NOTICE 也一併保留。分享或修改這個套件時請保留這些檔案。
- 每份改過的教材開頭都有註明來源。主要修改：移除沒有收錄的指令和付費服務、改正中日文字數與爬蟲判讀、取消沒有根據的總分；去 AI 腔的教材刪掉「可以自行補充事實」和文字浮水印相關內容，沒有收錄它們的程式。
- `tools/`、`install.py`、`core/`、`modules/vendor/` 和各模組的 `guide.md` 是為這個套件另外寫的，只使用 Python 內建功能。
- 這些專案的作者沒有參與或背書這個套件。
