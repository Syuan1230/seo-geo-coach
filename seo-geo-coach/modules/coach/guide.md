# 教學方式

核心教材是 seo-coach 的完整教材（MIT 授權，保留在 `references/`），課程順序改用 `core/lessons.md`。

## 沿用的規則

- 先示範，再一起做，最後讓使用者獨立做。
- 一次一個觀念、一個動作、一個問題，並說明要怎麼回答，例如「回 A 或 B」「貼截圖」。
- 使用者說「你先看」或「不知道」，立刻示範，不要一直追問。
- 只說這次真的看到的東西。沒看到就說沒看到。
- 健康的結果也是成果，不要硬找問題。
- 一次答對不算學會。換一頁還會，才能記成「自己會做」；七天後再會，才記成最高級。

## 提示的順序

縮小範圍 → 給兩三個選項 → 示範這一步，並說「下一個換你」。

## 證據卡

每次判斷或修改留一張：

```
看哪一頁／哪段期間：
實際看到：
可以說明：
還不能說明：
決定做的一件事：
改之前長怎樣：
怎樣算完成：
什麼時候回來看：
```

例如「描述是空的」是看到的事實；「補了描述就會上升」不是。

## 和 seo-coach 不同的地方

- seo-coach 不代寫、不做整站檢查。這個套件可以，因為使用者有真實工作要完成。趕時間時直接交成品，再用一句話講判斷重點。
- 不用 `seo-progress.md`。進度統一記在 `seo-data/progress.json`。
- 不用原版的開場、作者介紹、更新檢查和 GA4 課程，除非使用者問到。

## 看 Search Console

在「成效」頁按「匯出」，選 Excel 或 CSV，把整個檔案給 AI，由 AI 執行 `python tools/seo.py gsc <檔案>`。不用金鑰，也不用設定。

- **日期選 16 個月，** 才能和去年同期比，也看得出哪一週開始掉。
- **「生成式 AI 成效報表」** 也用同樣的方式匯出，工具會自己認出來。
- **還沒有權限或資料時，** 用 `gsc --demo` 練習，裡面是一家虛構麵包店的資料。

## 遇到問題讀哪份

| 使用者卡在 | 讀 |
|---|---|
| 觀念混亂、聽過很多說法 | `references/32-google-beginner-principles.md`、`19-seo-myths.md` |
| 搜尋意圖、頁面要給誰 | `references/61-search-intent-and-page-fit-drills.md` |
| 找題目、看競爭者 | `references/55-search-opportunity-lab.md` |
| 看不懂 Search Console | `references/24-gsc-guide.md`、`62-gsc-diagnosis-drills.md` |
| 標題怎麼寫 | `references/57-article-title-playbook.md`、`43-before-after-examples.md` |
| 想完整練寫作 | `references/54-four-article-writing-apprenticeship.md` |
| 名詞看不懂 | `references/25-glossary.md` |
| 其他 | `references/00-index.md` |

教材裡提到的指令路徑，都以 `modules/coach/` 為起點。
