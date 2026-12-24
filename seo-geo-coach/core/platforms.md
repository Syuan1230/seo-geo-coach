# 各平台去哪裡改

工具檢查網站時會印出架站平台，也寫在 `site.json` 的 `platform`。知道平台後**只讀那一段**，把路徑用使用者的話講出來，一次改一個欄位。

路徑是 2026-12-24 依各平台官方說明整理的。選單會改名，**找不到時請使用者截圖目前的畫面，不要猜按鈕名稱**。查到新路徑就照新的做。

## 每個平台都一樣的事

- **標題和描述隨時可以改，** 不用設定轉址。改完要按儲存，有些平台還要按「發佈」。
- **網址不要隨便改。** 舊網址有人連、有人收藏。非改不可時，新舊網址要設 301 轉址。多數平台要等舊網址已經打不開，轉址才會生效。
- **關鍵字（keywords）欄位可以不填。** Google 不看。花時間在標題和內文。
- **sitemap 大多自動產生，** 通常是 `網址/sitemap.xml`。只要到 Search Console 提交一次。
- **結構化資料大多由版型自動輸出。** 先用 https://search.google.com/test/rich-results 測，已經有就不要再貼一份。
- **改全站版型、程式碼、DNS 之前，** 先複製一份或截圖現在的設定，並問使用者。
- 不必為了 SEO 換平台。主要頁面打得開、標題和內文能改，就能開始。

## SHOPLINE

| 要改什麼 | 去哪裡 |
|---|---|
| 商品 | 商品和分類 > 商品 > 編輯 >「網路搜尋最佳化」頁籤：標題（最多 55 字）、簡介（最多 230 字）、描述性 URL |
| 分類 | 商品和分類 > 分類 > 編輯，捲到最下面的「網路搜尋最佳化」 |
| 首頁 | 網店設計 > 網店分頁，點「首頁」>「SEO 設定」 |
| 其他分頁 | 網店設計 > 網店分頁 > 編輯 > 左側「設計」>「SEO 設定」。用 SHOP Builder 做的頁面，左側選單有 SEO 圖示，裡面的「可被搜尋」開關決定要不要收錄 |
| 圖片替代文字 | 商品 > 編輯 > 主要圖片，上傳後會出現「ALT」按鈕。商品描述裡的圖，要先打開「編輯圖片 ALT 屬性」 |
| 轉址 | 設定 > 網址設定 >「301 重定向」。沒看到就到擴充功能商店安裝「301 網址重定向」。可以用 Excel 大量匯入 |
| Search Console | 設定 > 基本資料 > 第三方網域工具 >「Google 網站管理員工具」，只貼 `content="…"` 引號裡的那一串 |

商品的結構化資料要看方案：「網路開店」計畫自動有；豪華、O2O、企業旗艦要到擴充功能商店安裝「SEO 結構化資料」。

## CYBERBIZ

| 要改什麼 | 去哪裡 |
|---|---|
| 商品 | 商品 > 所有商品 > 點商品 > 設定 >「SEO 設定」：網頁標題、描述 |
| 商品群組 | 商品 > 商品自訂分類 > 編輯群組 >「Meta Tag 設定」 |
| 首頁和全站 | 網站外觀 > 套版主題管理 > 網站設定 >「公司品牌」。拖拉版型是「全站設定」 |
| 部落格 | 網站外觀 > 部落格管理 > 選主題 > 編輯文章：網頁標題、描述 |
| 圖片替代文字 | 在商品描述編輯器裡對圖片按右鍵 >「影像屬性」>「替代文字」 |
| 轉址 | 管理中心 > 網站轉址。舊網址要先變成 404 才會生效，可能要等一天；可以匯入 Excel |
| Search Console | 把 HTML 標記貼進網站外觀 > 套版主題管理 > CSS/HTML 編輯器的 `theme.liquid`。這是改程式碼，不熟就請客服協助 |

## EasyStore

| 要改什麼 | 去哪裡 |
|---|---|
| 商品、分類、內容頁、文章 | 打開那一項，捲到最下面按「編輯網站 SEO」，可以改網址和描述（最多 255 字） |
| 首頁 | 銷售管道 > 品牌官網 > 頁面 > 首頁，一樣在最下面 |
| Search Console | 有自己的網域：銷售管道 > 品牌官網 > 網域設定 > 編輯，新增 TXT 記錄。沒有的話安裝「Google Search Console」擴充 |

## 91APP、WACA、QDM、meepShop 和其他平台

這幾家沒有查到公開、完整的操作說明，所以不要編路徑。先請使用者在後台找這些字：**SEO、搜尋引擎、Meta、網頁標題、描述、永久連結、替代文字**，再截圖給你看。找不到就請使用者把這段傳給客服：

> 您好，我想修改網站的 SEO 設定，請問以下在後台哪裡改？有沒有方案限制？
> 1. 首頁、商品、分類、文章各自的網頁標題和描述
> 2. 圖片替代文字
> 3. 改網址之後的 301 轉址
> 4. Google Search Console 的驗證碼，以及 sitemap 的網址
> 5. 單一頁面設定成不讓搜尋引擎收錄

QDM 在 2026-10-09 更新後，首頁的 SEO 標題可以獨立設定。

## Shopify

| 要改什麼 | 去哪裡 |
|---|---|
| 商品、商品系列 | 打開那一項 >「搜尋引擎清單」旁的鉛筆：頁面標題（70 字元內）、Meta description（160 字元內）、URL 控制代碼 |
| 頁面、文章 | 網路商店 > 頁面 > 點頁面 >「編輯網站 SEO」 |
| 首頁 | 網路商店 > 偏好設定 >「社群分享圖片與 SEO」：商店標題、中繼說明 |
| 圖片替代文字 | 商品 > 點圖片 > 編輯替代文字 |
| 轉址 | 內容 > 選單 >「檢視網址重新導向」> 建立。舊網址要已經打不開；可以匯入 CSV |
| 不收錄 | 商品狀態改成「未列出」；頁面、文章用中繼欄位 `seo.hidden` 設成 `1` |

`robots.txt` 平台已經設好，通常不用動。

## WordPress 和 WooCommerce

WordPress 本身沒有每頁的描述欄位，要靠 SEO 外掛。**只裝一個**，兩個同時開會輸出兩份設定。工具會印出目前是哪一個。

| 要改什麼 | 去哪裡 |
|---|---|
| Yoast：頁面、文章、商品 | 打開編輯畫面，在 Yoast 區塊的「搜尋外觀」改標題、描述和網址代稱 |
| Yoast：首頁 | Yoast SEO > 設定 > 內容類型 > 首頁。首頁是固定頁面時，會連到那一頁去改 |
| Rank Math | 編輯畫面右上角的 Rank Math 圖示 > 一般 > Edit Snippet |
| 圖片替代文字 | 在頁面裡點圖片改。只改媒體庫，不會更新已經放進文章的圖 |
| 全站收錄開關 | 設定 > 閱讀 >「阻擋搜尋引擎索引這個網站」要**沒有**打勾。網站剛上線時最常忘記這一個 |
| 網址結構 | 設定 > 永久連結。新網站選「文章名稱」；已經有流量的網站不要改 |
| 轉址 | Rank Math 的 Redirections、Yoast Premium，或免費外掛 Redirection |

更新外掛或版型前先備份。WooCommerce 的商品也是用同一個 SEO 外掛改。

## Wix

| 要改什麼 | 去哪裡 |
|---|---|
| 單一頁面 | 編輯器左側「頁面與選單」> 頁面旁的「更多操作」>「SEO 基礎資訊」：標題標籤、中繼描述、讓搜尋引擎索引此頁面 |
| 產品、文章、整批改 | 控制台 > SEO 與 GEO > 工具與設定 > SEO 設定 > 依頁面類型編輯 |
| 結構化資料 | 同一個面板的「進階」>「結構化資料標記」。已經有預設的，先看再加 |
| 轉址 | SEO 與 GEO > 工具與設定 > 網址重新導向管理工具 |
| Search Console | SEO 與 GEO > 工具與設定 > 網站驗證。要付費方案，並接上自己的網域 |

改完要按「發佈」才會生效。

## Squarespace

| 要改什麼 | 去哪裡 |
|---|---|
| 頁面、文章、商品 | Pages > 頁面旁的設定圖示 > SEO 分頁：SEO Title、SEO Description |
| 首頁 | SEO/AI Visibility 面板 > SEO Settings > Home |
| 轉址 | Developer Tools > URL mappings，一行一筆：`/old -> /new 301`。舊頁要先刪除或停用 |

## Webflow

- 頁面和 CMS 集合：Pages > 頁面設定 > SEO settings。集合可以用 Add field 帶入每一筆的名稱。
- 轉址：Site settings > Publishing > 301 redirects。
- 改完要重新發佈。

## Google 協作平台、Blogger、GoDaddy

- **Google 協作平台：** 沒有每頁的描述欄位，所以頁面名稱、第一個標題和開頭兩句最重要。「發布」旁的箭頭 > 發布設定，確認「要求公開搜尋引擎不顯示我的網站」沒有打勾。生意變多後再考慮換平台。
- **Blogger：** 設定 > 隱私權，打開「讓搜尋引擎檢索」；設定 > 中繼標記，打開「啟用搜尋說明」，每篇文章右側才會出現「搜尋說明」。網址要在發布前用「固定連結」設定好。
- **GoDaddy Websites + Marketing：** 網站編輯器 > SETTINGS > SEO Settings，或行銷 > SEO。

## 來源

SHOPLINE https://support.shoplineapp.com/hc/zh-tw/articles/205465565 ｜CYBERBIZ https://help.cyberbiz.io/ec/website-management/seo/seo-guide/ ｜EasyStore https://support.easystore.co/en/article/edit-website-seo-mjks4d/ ｜Shopify https://help.shopify.com/zh-TW/manual/promoting-marketing/seo ｜Yoast https://yoast.com/help/ ｜Rank Math https://rankmath.com/kb/seo-meta-tags/ ｜Wix https://support.wix.com/zh-hant/article/customizing-your-seo-settings-1420929 ｜Squarespace https://support.squarespace.com/hc/en-us/articles/206016198 ｜Webflow https://help.webflow.com/hc/en-us/articles/33961237278611 ｜協作平台 https://support.google.com/sites/answer/6372880 ｜Blogger https://support.google.com/blogger/answer/41373 ｜GoDaddy https://www.godaddy.com/help/improve-my-websites-seo-20110
