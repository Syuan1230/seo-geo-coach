# 來源與授權

[English](CREDITS.en.md)

這個套件以 MIT 授權釋出（見 `LICENSE.txt`）。教材由八個 MIT 授權的開源專案改編而成，工具另外寫成。

| 模組 | 來源 | 用了什麼 |
|---|---|---|
| `modules/coach` | [seo-coach](https://github.com/akseolabs-seo/seo-coach) | 教法、Search Console、GA4、觀念和練習題。標題、關鍵字、技術、商店和在地商家的部分放在其他模組 |
| `modules/audit` | [claude-seo](https://github.com/AgriciDaniel/claude-seo) | 單頁、技術、結構化資料、多語言、圖片與前後比較流程。多語言檢查的原始概念來自 Chris Muller（Pro Hub Challenge） |
| `modules/geo` | [geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude)，另含 claude-seo 的 Google 官方資料整理 | 可引用性、品牌提及、平台檢查 |
| `modules/writing` | [claude-blog](https://github.com/AgriciDaniel/claude-blog)，另含 claude-seo 的內容規劃 | 規劃、寫稿、改稿、查證與文章範本 |
| `modules/humanize/chinese.md` | [Humanizer-zh-TW](https://github.com/kevintsai1202/Humanizer-zh-TW)（2026-09-25 版） | 繁體中文去 AI 腔，A 到 F 組 |
| `modules/humanize/english.md` | [humanizer](https://github.com/blader/humanizer) 5.0.2 | 英文去 AI 腔，A 到 F 組 |
| `modules/humanize/english-patterns.md` | [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) 3.43.0 | 英文詞表和句型 |
| `modules/humanize/japanese.md`、`modules/humanize/japanese-patterns.md` | [yomiyasu](https://github.com/nanaism/yomiyasu) 3.6.1 | 日文改稿原則、翻譯腔與用詞整理 |

- 各專案的授權全文在 `licenses/third-party.txt`，claude-blog 和 avoid-ai-writing 的 NOTICE 也一併保留。分享或修改這個套件時請保留這個檔案。
- 每份改編的教材都在開頭或結尾註明來源。原本一百多份的資料合併成一個主題一份，重新查證後補上官方連結和查證日期，並改寫成中英文兩份。
- 主要拿掉的東西：沒有收錄的指令和付費服務、沒有根據的總分和統計數字、開發者用的偵測程式，以及「可以自行補充事實」和文字浮水印相關內容。
- 這個套件自己寫的部分：`tools/`、`install.py`、`core/`、`modules/vendor/`、各模組的 `guide.md`、中文教材的 G 到 J 組、英文教材的 G 到 I 組、日文教材的 8 到 10 章，以及所有練習題裡的虛構店家。工具只使用 Python 內建功能。
- 這些專案的作者沒有參與或背書這個套件。
