# 檢查網站

改自 claude-seo 的全站、單頁、技術、結構化資料、多語言和前後比較流程。這裡改成一支可以重跑的程式加上人工判斷，不給總分，因為分數不能代表 Google 的看法。

## 全站檢查

1. 執行 `python tools/seo.py audit`。先讀 sitemap，沒有就從首頁沿著連結找；超過 300 頁時每一類平均抽樣。
   - **一次最多約 90 秒。** 顯示還有幾頁沒檢查時，先用已經有的結果往下走，空檔再執行一次，會接著做完。App 允許指令跑久一點時，加 `--wait` 一次做完。
   - **出現「網站防護不接受這支工具」時，** 請使用者打開網站資料夾的 `收集頁面.html`，用自己的瀏覽器收集，再執行一次。程式會自動讀「下載」裡的檔案。
   - 不要改 User-Agent 或用其他方法繞過防護。長期做法是請網站公司放行 `seo-geo-coach/1.0`。
   - 只檢查使用者自己的網站，或對方同意檢查的網站。看同業時用瀏覽器打開幾頁就好。
   - 頁面種類判斷錯時，用 `site --page-type product="/menu/*"` 指定路徑，再重新檢查。
2. 讀 `seo-data/檢查報告.md`。有上次資料時，先講「修好幾筆、新增幾筆」。
3. 從 P1 挑**一件**告訴使用者：哪一頁、為什麼重要、誰能處理、下一步。要給 SEO 公司或網站公司時用 `handoff`，並讀 `modules/vendor/guide.md`。不要念完整張清單。
4. 請使用者打開 `seo-data/面板.html` 看全部。

程式只找得到有明確規則的問題。報告沒有列出，不代表頁面夠好。

## 報告裡的問題怎麼處理

| 等級 | 報告寫的 | 先看 | 詳細做法 |
|---|---|---|---|
| P1 | 頁面打不開、設定成不收錄、沒有全部用 HTTPS | 是不是故意的。購物車、會員頁本來就不用收錄 | `modules/audit/technical.md` |
| P1 | 幾乎沒有內文 | 用瀏覽器打開看，內容可能是圖片，或要跑程式才出現 | `modules/audit/technical.md`、`modules/writing/articles.md` |
| P1 | 說法有風險、公司數字互相矛盾 | 整句的意思，再問使用者哪個是對的 | `core/claims.md`、`core/industries.md`、`modules/writing/trust.md` |
| P1 | 看不到法規要求寫的資料 | 是不是只在圖片裡。沒有執照就先停下來問主管機關，不要先補字 | `core/industries.md` |
| P1 | 看不到電話、地址或營業時間 | 是不是只放在圖片裡 | `modules/audit/local.md` |
| P2 | 站內連結打不開 | 用 `links <網址>` 看從哪幾頁連過去 | `modules/audit/links.md` |
| P2 | 要證明或改寫的說法 | 有沒有證據、期間和範圍。有就補上，沒有就改寫 | `core/claims.md`、`core/industries.md` |
| P2 | 沒有標題、標題相同、看不出在講什麼 | 哪一頁最重要，先改那一頁 | `modules/writing/titles.md` |
| P2 | 產品或服務說明太少 | 資料夠不夠做決定，不是字數 | `modules/writing/articles.md`、`modules/audit/shop.md` |
| P2 | 設定放錯位置、沒有手機版面、結構化資料格式錯 | 交給網站公司，附上範例網址 | `modules/audit/technical.md`、`modules/audit/structured-data.md` |
| P3 | 沒有描述、轉址、sitemap、語言對應、標準網址、替代文字 | 改版或換設計時一起處理 | 同上，另有 `modules/audit/languages.md`、`modules/audit/speed-images.md` |

其他的照報告上寫的做法。使用者說「這是故意的」，就記在公司資料，之後不要再提。

## 單頁檢查

執行 `python tools/seo.py page <網址>`，再人工看這五件事，每件都要指出頁面上的證據：

| 看什麼 | 合格的樣子 |
|---|---|
| 給誰看 | 對的客人一眼知道這是給自己的，例如批發還是零售、哪個地區 |
| 開頭 | 兩三句內說清楚是什麼、用在哪裡 |
| 能不能做決定 | 有規格、流程、限制、價格或影響價格的因素、購買或預約需要的資料 |
| 可信度 | 認證和測試寫得出版本；有真實照片、案例或負責的人 |
| 下一步 | 有明確的詢價、購買或預約入口，也連到相關的頁面 |

## 判讀時容易出錯的地方

- 「產品說明太少」是提醒，不是 Google 的字數規定。資料夠買家做決定就好。
- 多個 H1、沒有 Product 結構化資料的優先度低。不要讓它們排在空白頁或錯誤宣稱前面。
- 沒有價格和真實評價時，Product 結構化資料不會帶來 Google 的產品特殊顯示。不要編價格或評價。店家在自己網站上標自己的評價，也不會顯示星星。
- 頁面有內容但工具說是空的，先打開頁面看。內容可能由程式載入，也可能整頁都是圖片；圖片裡的字搜尋引擎不一定讀得到，要另外寫成文字。
- 「說法有風險」是抓字，不是判決。先看整句意思，再照公司資料處理。
- 速度不在這支工具內。需要時用 https://pagespeed.web.dev/ 查首頁和兩種最重要的頁面，做法看 `modules/audit/speed-images.md`。
- **工具被網站防護擋下時，** AI 爬蟲也可能被擋。robots.txt 允許不代表真的進得來。請網站公司查 Googlebot、Bingbot、OAI-SearchBot、PerplexityBot 的實際紀錄，確認沒有被防火牆擋掉。這是待確認事項，不是已證實的問題。

## 改完之後

- 上線後執行 `change <網址> --what "改了什麼"`，確認那一頁真的變了並記下來，再執行 `audit` 比較。看到真實頁面已經改變，才能說「完成」。只改了圖片、連結或設定，加上 `--anyway`。
- 改版、換網址或換平台之後執行 `moved`，逐一確認舊網址有沒有帶到對的頁面。做法看 `core/situations.md`。

## 主題教材

一次讀一節。每份都有「交給網站公司」或「自己動手」的做法、練習題和官方連結。

| 要處理 | 讀 |
|---|---|
| 收錄、robots.txt、轉址、手機版、JavaScript、驗收清單 | `modules/audit/technical.md` |
| 多語言、翻譯、賣到國外 | `modules/audit/languages.md` |
| 結構化資料和現成範本 | `modules/audit/structured-data.md` |
| 速度、圖片、影片 | `modules/audit/speed-images.md` |
| 商品頁、分類頁、購物平台、各國要寫在頁面上的說明 | `modules/audit/shop.md` |
| Google 商家檔案、評論、地圖 | `modules/audit/local.md` |
| 站內連結、讓別的網站提到你 | `modules/audit/links.md` |
