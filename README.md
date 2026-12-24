# SEO GEO Coach

[網站](https://syuan1230.github.io/seo-geo-coach/)｜[下載 ZIP](https://syuan1230.github.io/seo-geo-coach/download/seo-geo-coach.zip)｜[English](README.en.md)

免費的 AI 技能包，把 ChatGPT、Claude 或 Gemini 變成 SEO 和 GEO 教練。給它你的網址，它會先檢查網站，再用十堂課帶你一邊學、一邊改，一次只做一件事。不用會寫程式，有繁體中文和英文介面。

## 開始使用

1. [下載 seo-geo-coach.zip](https://syuan1230.github.io/seo-geo-coach/download/seo-geo-coach.zip)，不用解壓縮。
2. 拖進 AI 的對話，說「幫我安裝這個技能」。
   - **ChatGPT：** 桌面版的側邊欄選 Codex。
   - **Claude：** 付費方案用桌面版，選 Code，環境選 Local。免費方案點側邊欄的「外掛程式」（Plugins），按「新增」「上傳外掛程式」，自己上傳。
   - **Gemini：** 到 gemini.google.com，點側邊欄的「自訂」（Customize）>「技能」>「建立」>「上傳」，選 [Gemini 專用的壓縮包](https://syuan1230.github.io/seo-geo-coach/download/seo-geo-coach-gemini.zip)。電腦上也可以用 Google Antigravity 安裝。
3. 貼上你的網址。

之後直接說「繼續 SEO 課程」就能接著上。有新版時，重新下載丟給 AI，說「幫我更新這個技能」，公司資料和進度都會留著。

![進度面板：下一步、改過的頁面和網站問題清單](docs/assets/dashboard-zh-tw.webp)

畫面是示範用的虛構店家，由工具實際產生。

## 能做什麼

- **十堂課：** 從「搜尋的人是誰」到「每月自己跑一次」，每一課都用你自己的網頁練習。
- **檢查網站：** 找出打不開的頁面、重複的標題、空白的描述等問題，排好先後，下次再比較。
- **寫稿和改稿：** 去掉 AI 腔，同時比對型號和數字沒有被改掉。支援中文、英文、日文。
- **GEO：** 用五個客人會問的問題，記錄 AI 有沒有提到你、有沒有講錯。
- **行業規定：** 食品、保養品、診所、補習班、房仲等 15 種行業，各整理了不能寫的詞、可以改成什麼、法規出處和罰款。不能取代法律意見。
- **追蹤改過的頁面：** 改之前自動存一份舊內容，上線後確認真的變了，30 天後提醒你回來比較。
- **看懂 SEO 公司：** 把術語、報告和報價翻成白話，再擬一則回覆。
- **Search Console：** 分析匯出的檔案，指出該改哪一頁，也看得懂新的生成式 AI 報表。
- **說得出去哪裡改：** SHOPLINE、CYBERBIZ、EasyStore、Shopify、WordPress、Wix、Squarespace、Webflow 等平台的後台位置。
- **出事時先做什麼：** 流量掉了、要改版或搬家、Google 找不到、被駭、負評、還沒有網站、網站只有一頁，都有一步一步的做法。改版後會逐一檢查舊網址轉到哪裡。

**換介面語言：** 進度面板右上角可以直接切換中英文，或跟 AI 說「介面換成英文」，報告和檔名也會一起換。

它不保證排名，也不會自己改你的網站。進度和檢查結果都存在你電腦的「文件/SEO-GEO」。

## 自己動手安裝

需要 Python 3.9 以上，不用裝其他套件。

```
git clone https://github.com/Syuan1230/seo-geo-coach.git
cd seo-geo-coach/seo-geo-coach
python install.py            # ChatGPT（Codex）、Google Antigravity、Gemini CLI
python install.py --claude   # 同時安裝到 Claude
python install.py --lang en-US   # 使用英文介面
```

## 專案內容

| 路徑 | 內容 |
|---|---|
| `seo-geo-coach/` | 技能包本體，ZIP 就是打包這個資料夾 |
| `docs/` | 網站，由 GitHub Pages 發布 |
| `tests/` | 工具的測試：`python -m unittest tests/test_tools.py` |
| `scripts/` | `build.py` 重新產生兩個 ZIP；`collector.js` 是「收集頁面」書籤的原始碼 |

## 授權

MIT。教材改編自八個 MIT 授權的開源專案，完整名單和修改說明見 [CREDITS.md](seo-geo-coach/CREDITS.md)。分享或修改時，請保留 `CREDITS.md` 和 `licenses/third-party.txt`。原作者沒有參與或背書這個專案。

網站字型採 SIL Open Font License，見 [OFL.txt](docs/assets/fonts/OFL.txt)。
