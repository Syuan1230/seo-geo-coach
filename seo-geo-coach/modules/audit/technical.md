# 網站技術：先確認 Google 進得來

檢查報告出現 P1 或「請網站公司處理」的項目、頁面收錄不到、要改 robots.txt、noindex、canonical 或轉址時讀。不寫程式的人也能看懂；要別人改的，最後有一張可以直接交出去的驗收清單。依 Google 說明在 2026-12-24 核對過。

## 五分鐘自己看

`audit` 和 `page` 會檢查大部分。沒有工具時，這樣看：

| 看什麼 | 怎麼看 | 有問題時 |
|---|---|---|
| 打得開嗎 | 用手機的行動網路打開首頁和兩個主要頁面 | 打不開或很慢，先找主機或平台 |
| 有沒有擋 Google | 打開 `你的網域/robots.txt`，找 `Disallow: /`，後面沒有別的字 | 這行會擋掉整個網站 |
| 有沒有設成不收錄 | Search Console「網址審查」（有些說明寫「網址檢查」）貼上網址 | 顯示「noindex」就去後台關掉 |
| Google 看到的和你一樣嗎 | 網址審查 >「測試線上網址」>「查看已測試的網頁」看截圖 | 截圖是空白，內容可能要靠程式才出現 |
| 網址有沒有好幾種版本 | 分別打開 http、https、有 www、沒有 www | 四個都要跳到同一個 |
| 新頁面有沒有人連過去 | 從首頁點三下以內到得了嗎 | 從選單、分類頁或相關頁面加連結 |

不要用 `site:網域` 的筆數判斷收錄多少，那只是粗略的估計。

## 哪個設定管什麼

這是最多人弄混的地方。

| 設定 | 做什麼 | 做不到什麼 |
|---|---|---|
| robots.txt | 告訴爬蟲哪些路徑不要抓 | **不能讓頁面從 Google 消失。** 擋住之後，Google 反而看不到頁面上的 noindex |
| noindex | 要求不要出現在搜尋結果 | 頁面要讓 Google 進得去才讀得到 |
| canonical | 內容重複時，建議哪一頁是正本 | 只是建議。不能拿來合併內容不同的頁面 |
| 301 轉址 | 舊網址永久搬到新網址，訪客和 Google 都會被帶過去 | 導到不相關的頁面，會被當成頁面不存在 |
| 404 或 410 | 這頁真的不在了，過一陣子會從結果消失 | 有替代頁面時，應該用 301 |
| sitemap | 列出希望被收錄的網址 | 不保證收錄，也不影響排名 |
| 密碼 | 真的不讓人看到 | 測試網站和內部資料要用這個，前面幾種都不夠 |

**口訣：** 不想被抓用 robots.txt，不想出現用 noindex，重複用 canonical，搬走用 301，沒了用 404，機密用密碼。

## 改 robots.txt、noindex 和 canonical 之前

這三個改錯，頁面會在幾天到幾週內從 Google 消失，而且網站看起來一切正常。

1. 把現在的內容整份複製存起來。
2. 只改一個地方。
3. 改完馬上用「測試線上網址」看首頁和一個主要頁面。
4. 一週後再看一次。發現錯了，貼回原本的內容，再要求建立索引。恢復通常要幾天到幾週。

一般小網站的 robots.txt 只要這樣，平台自動產生的更不用改：

```
User-agent: *
Disallow: /cart/
Disallow: /account/

Sitemap: https://你的網域/sitemap.xml
```

- 不要擋 CSS、JavaScript 和圖片，Google 會看不到完整的頁面。
- 要不要讓 AI 使用內容，看 `modules/geo/guide.md` 的爬蟲那一節。

## 防護把 Google 擋在外面

網站自己打得開，Google 卻進不來，常常是防火牆或 Cloudflare 這類防護的關係。

- **用 Cloudflare 的網站一定要看一次。** 它在 2026 年 7 月把 AI 爬蟲設定分成搜尋、代理和訓練三類，9 月 15 日起對兼具搜尋和訓練用途的爬蟲套用較嚴的規則。以前開過「Block AI bots」的，可能連 Google 或 Bing 的爬蟲一起擋到。到 Security > Settings，篩選 Bot traffic，看 AI crawler 的設定；確認搜尋是允許的，再用「測試線上網址」驗證。
- 主機商的「防機器人」「國家封鎖」也要確認。Google 的爬蟲大多從美國來。
- 測試結果是 403、一直轉圈或出現驗證畫面，把截圖給網站公司，請他們放行 Googlebot 和 Bingbot，並用反向 DNS 確認是真的，不要只看名稱。

## 網址

- 短、看得懂、用小寫英文和連字號：`/ceramic-mug`，不要 `/p?id=1234`。
- 中文網址 Google 讀得懂，但貼到別的地方會變成一長串代碼。新頁面用英文，舊的不要為了好看去改。
- `#` 後面的字 Google 不看，重要內容不能只靠它切換。
- 追蹤用的 `?utm_source=` 不用處理，canonical 指向沒有參數的版本就好。大多數平台已經做好。

## 轉址和找不到的頁面

- 搬走用 301。暫時的活動頁才用 302。
- 一次到位：A 直接到 C，不要 A 到 B 再到 C。站內連結也要直接改成 C。
- 有相同內容的新頁才轉，沒有就讓它 404。全部導到首頁最常見，也最沒用。
- 好的 404 頁有搜尋框、主要分類和聯絡方式。
- **看起來像 404，卻回報「正常」的頁面** 叫轉址式 404 或軟 404，例如「查無商品」。補內容，或請網站公司回報真正的 404。
- 改版後用 `moved` 一次檢查所有舊網址。

## 手機版

Google 用手機版的內容來收錄和排名。所以：

- 手機版和電腦版的文字、標題、圖片要一樣。為了版面在手機藏掉的段落，等於 Google 也沒看到。放在折疊選單裡沒關係。
- 字不用放大就讀得清楚，按鈕用拇指點得到，畫面不會左右滑。
- 一打開就蓋滿畫面的廣告、訂閱視窗會影響體驗。法律要求的同意視窗和小橫幅沒問題。

## 內容靠程式才出現

有些網站先送出空白頁，再用 JavaScript 把內容填進去。Google 通常讀得到，但比較慢，也比較容易出錯；很多 AI 爬蟲不會執行程式，看到的就是空白。

- 工具顯示「頁面內容是空的」，實際打開卻有字，多半是這種。
- 請網站公司改成伺服器先產生好內容（SSR 或靜態頁面），至少標題、描述、主要文字、價格和 canonical 要在原始碼裡。
- 「載入更多」和無限捲動，後面要有真正的分頁網址，因為爬蟲不會按按鈕。

## 商品很多的網站

一千頁以內通常不用煩惱 Google 抓不完。商品和篩選條件很多時才看這段：

- **篩選和排序** 會產生幾萬個網址，例如 `?color=red&sort=price`。沒有人會搜的組合，用 robots.txt 擋住或設成不收錄。真的有人搜的（「黑色 保溫瓶」），做成一個正式的分類頁。
- **分頁** 每一頁用自己的 canonical，不要全部指向第一頁，不然後面的商品可能不會被發現。頁和頁之間用一般連結。
- **同一商品出現在好幾個分類**，canonical 都指向同一個商品網址。
- **賣完的商品：** 會再進貨就留著，標「缺貨」和預計時間；不再賣但有新款，301 到新款；什麼都沒有，讓它 404。

## Sitemap

- 只放希望被收錄的正式網址，不放轉址、404 和不收錄的頁面。
- 一個檔案最多 50,000 個網址或 50 MB，平台會自動分割。
- `lastmod` 要是真的修改日期，每頁都是今天，Google 就不再相信它。`priority` 和 `changefreq` Google 不看。
- 到 Search Console 交一次，之後不用重交。

## 安全和基本維護

- 整站使用 HTTPS，憑證會自動續約。看到「不安全」，可能是憑證過期、整站還在用 http，或頁面裡有 http 的圖片和程式。
- 系統、版型和外掛保持更新，不用的刪掉。網站被駭最常見的入口就是過期的外掛。
- 按「上一頁」回得去嗎？有些廣告程式會攔截，Google 從 2026 年 6 月起會處罰。
- 每週自動備份，並且真的試過還原。
- 確認網域和主機的到期日，付款信箱要有人收。

## 交給網站公司的驗收清單

改版、換平台或請人修之前，把需要的幾條貼給對方，並約好用什麼方式確認。

- [ ] 每一頁都能自己改標題、描述、網址、大標、內文和圖片替代文字
- [ ] http、https、有沒有 www 都轉到同一個網址，一次到位
- [ ] 不存在的網址回報 404，不是轉到首頁
- [ ] 正式上線後拿掉 noindex 和 `Disallow: /`；測試站用密碼保護
- [ ] 主要文字、標題和價格在原始碼裡就看得到
- [ ] 手機版內容和電腦版相同
- [ ] 自動產生 sitemap，只包含正式網址
- [ ] 每一頁有自己的 canonical，篩選和排序的網址有處理
- [ ] 舊網址有完整的 301 對照表
- [ ] 沒有擋 Googlebot、Bingbot 和你同意的 AI 搜尋爬蟲
- [ ] Bing 的 IndexNow 有開關就打開；Google 不使用它
- [ ] 網域、主機、後台、Search Console 和分析工具的擁有者是公司

## 練習題

答案給教練看，先讓使用者說。

1. **想讓舊的活動頁從 Google 消失，把它加進 robots.txt 對嗎？** 不對。Google 進不去就看不到 noindex，網址還是可能留著。設成 noindex 或直接刪掉回報 404。
2. **網站公司說「我們把 200 個舊網址都轉到首頁了」。有什麼問題？** Google 會當成那些頁面不見了，客人也找不到原本要的東西。要一頁對一頁。
3. **同業的網站有 3 萬頁被收錄，我們只有 80 頁。要增加嗎？** 頁數不是目標。先看 80 頁裡有幾頁帶來客人。
4. **工具說首頁是空的，打開明明有內容。** 內容可能要靠程式才出現。看「測試線上網址」的截圖和原始碼。

## 官方說明

- 收錄的最低要求 https://developers.google.com/search/docs/essentials/technical ｜robots.txt https://developers.google.com/search/docs/crawling-indexing/robots/intro ｜noindex https://developers.google.com/search/docs/crawling-indexing/block-indexing
- 重複網址 https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls ｜轉址 https://developers.google.com/search/docs/crawling-indexing/301-redirects ｜網址寫法 https://developers.google.com/search/docs/crawling-indexing/url-structure
- 手機版 https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing ｜JavaScript https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics ｜分頁 https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading ｜篩選頁 https://developers.google.com/crawling/docs/faceted-navigation
- Sitemap https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap ｜Cloudflare 的 AI 爬蟲設定 https://developers.cloudflare.com/bots/additional-configurations/block-ai-bots/

教材改編自 seo-coach、claude-seo（MIT），見 `CREDITS.md`。
