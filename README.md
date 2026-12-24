# SEO GEO Coach

[網站](https://syuan1230.github.io/seo-geo-coach/)｜[下載 ZIP](https://syuan1230.github.io/seo-geo-coach/download/seo-geo-coach.zip)｜[English](README.en.md)

免費的 AI 技能包，把 ChatGPT、Claude 或 Gemini 變成 SEO 和 GEO 教練。給它你的網址，它會先檢查網站，再用十堂課帶你一邊學、一邊改，一次只做一件事。不用會寫程式，有繁體中文和英文介面。

## 開始使用

1. [下載 seo-geo-coach.zip](https://syuan1230.github.io/seo-geo-coach/download/seo-geo-coach.zip)，不用解壓縮。
2. 拖進 AI 的對話，說「幫我安裝這個技能」。
   - **ChatGPT：** 桌面版選 Codex。
   - **Claude：** 桌面版選 Code，或到 Customize > Skills 自己上傳。
   - **Gemini：** 用 Google Antigravity。網頁版也能上課，但每次要重新附上壓縮包。
3. 貼上你的網址。

之後直接說「繼續 SEO 課程」就能接著上。

## 能做什麼

- **十堂課：** 從「搜尋的人是誰」到「每月自己跑一次」，每一課都用你自己的網頁練習。
- **檢查網站：** 找出打不開的頁面、重複的標題、空白的描述等問題，排好先後，下次再比較。
- **寫稿和改稿：** 去掉 AI 腔，同時比對型號和數字沒有被改掉。支援中文、英文、日文。
- **GEO：** 用五個客人會問的問題，記錄 AI 有沒有提到你、有沒有講錯。
- **看懂 SEO 公司：** 把術語、報告和報價翻成白話，再擬一則回覆。
- **Search Console：** 分析匯出的檔案，指出該改哪一頁。

**換介面語言：** 進度面板右上角可以直接切換中英文，或跟 AI 說「介面換成英文」，報告和檔名也會一起換。

它不保證排名，也不會自己改你的網站。進度和檢查結果都存在你電腦的「文件/SEO-GEO」。

## 自己動手安裝

需要 Python 3.9 以上，不用裝其他套件。

```
git clone https://github.com/Syuan1230/seo-geo-coach.git
cd seo-geo-coach/seo-geo-coach
python install.py            # ChatGPT（Codex）、Gemini CLI、Antigravity
python install.py --claude   # 同時安裝到 Claude
python install.py --lang en-US   # 使用英文介面
```

## 專案內容

| 路徑 | 內容 |
|---|---|
| `seo-geo-coach/` | 技能包本體，ZIP 就是打包這個資料夾 |
| `docs/` | 網站，由 GitHub Pages 發布 |
| `tests/` | 工具的測試：`python -m unittest tests/test_tools.py` |
| `scripts/build.py` | 改過技能包後執行，重新產生 ZIP |

## 授權

MIT。教材改編自八個 MIT 授權的開源專案，完整名單和修改說明見 [CREDITS.md](seo-geo-coach/CREDITS.md)。分享或修改時，請保留 `CREDITS.md` 和 `licenses/`。原作者沒有參與或背書這個專案。

網站字型採 SIL Open Font License，見 [OFL.txt](docs/assets/fonts/OFL.txt)。
