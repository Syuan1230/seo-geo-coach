# 結構化資料：把頁面上寫的事，用機器看得懂的格式再講一次

工具說「缺少合適的結構化資料」或「格式有錯」、有人建議你加 Schema、想在搜尋結果顯示價格或麵包屑時讀。依 Google 說明在 2026-12-24 核對過。

## 先弄清楚它能做什麼

- 它是一段放在網頁原始碼的文字，常叫 Schema 或 JSON-LD，訪客看不到。
- 有些種類能讓搜尋結果多出價格、庫存、圖片或路徑。**加了也不保證會顯示。**
- 它不是排名的加分題。Google 也說，出現在 AI 回答不需要特別的結構化資料。
- 標題、內文、照片和聯絡方式先做好，再做這件事。

## 先測，不要急著加

很多平台的版型已經自動加好。先花三分鐘看：

1. 打開 https://search.google.com/test/rich-results ，貼上商品頁或文章的網址。
2. 看列出哪些項目、有沒有錯誤。錯誤要修，「非重大問題」可以慢慢來。
3. Search Console 左邊有「購物」或「強化項目」時，點進去看全站的錯誤。

`page` 指令也會列出頁面上有哪些種類。少數平台只把資料給 Google 的爬蟲看，工具會說沒有，以 Google 的測試為準。

## 哪種頁面用哪一種

| 頁面 | 種類 | 至少要有 | 可能的效果 |
|---|---|---|---|
| 首頁或關於我們 | Organization | 名稱、網址、標誌、電話、地址、官方社群 | 讓 Google 確認公司名稱和標誌 |
| 有實體店的首頁或分店頁 | LocalBusiness，選最接近的一種，例如 Bakery、Dentist、HairSalon | 店名、地址 | 營業時間、電話。Google 地圖仍以商家檔案為主 |
| 線上可以買的商品 | Product 加 Offer | 商品名、圖片、價格、幣別 | 價格、庫存、運費、退貨 |
| 只能詢價的產品 | Product 要有價格、評論或平均評分其中一項，都沒有就不用加 | | 沒有價格也沒有評價時，不會有特殊顯示 |
| 文章、教學、新聞 | Article 或 BlogPosting | 沒有必填；建議放標題、作者、日期、圖片 | 標題、圖片和日期較清楚 |
| 分類底下的頁面 | BreadcrumbList | 至少兩層 | 電腦版結果的網址變成路徑 |
| 主角是影片的頁面 | VideoObject | 名稱、縮圖、上傳日期 | 影片結果 |
| 食譜 | Recipe | 名稱、圖片 | 食譜結果 |
| 會員能回覆的討論區 | DiscussionForumPosting、QAPage | 照 Google 文件 | 討論結果 |

活動（Event）的特殊顯示，目前沒有包含台灣。服務（Service）沒有特殊顯示，加了沒有壞處，也不急。

## 不用再花時間的

- **常見問題（FAQPage）：** Google 在 2026 年 5 月停止顯示。頁面上的常見問題對客人還是有用，程式碼留著也不會有害，不必為了它請人來做。
- **教學步驟（HowTo）：** 2023 年停止。
- **課程資訊、預估薪資、學習影片、特別公告、車輛清單、事實查核：** 2025 年停止。
- **「AI 專用 Schema」「GEO Schema」：** 沒有這種東西。有人拿它報價，請對方給 Google 的文件網址。

## 三條不能碰的線

1. **頁面上看不到的，不能寫進去。**
2. **不能編。** 價格、評價、得獎都要是真的。給折扣或贈品換來的評價，要在頁面上清楚說明。
3. **不要標自己公司的評價。** 在自己的網站上幫自己的店或公司標星星，Google 不會顯示；把 Google 地圖的評論嵌進來也一樣。

違反時會收到人工處罰通知，失去特殊顯示的資格。醫療等行業連能不能放客人心得都有法規，先看 `core/industries.md`。

## 範本

給教練：只填 `site.json`、頁面上和使用者確認過的資料。不知道的欄位整行刪掉，不要把方括號留在網站上。貼上前用 Google 的測試工具驗證。

**店家**（虛構的例子）

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Bakery",
  "name": "日安麵包",
  "url": "https://example.com/",
  "image": "https://example.com/images/storefront.jpg",
  "telephone": "+886-2-1234-5678",
  "priceRange": "NT$40–380",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "範例路 12 號",
    "addressLocality": "中山區",
    "addressRegion": "臺北市",
    "addressCountry": "TW"
  },
  "openingHoursSpecification": [{
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
    "opens": "08:00",
    "closes": "18:00"
  }],
  "sameAs": ["https://www.facebook.com/example", "https://www.instagram.com/example"]
}
</script>
```

沒有實體店的公司，把 `Bakery` 換成 `Organization`，拿掉營業時間和價格範圍，加上 `"logo"`。

**商品**

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "手作陶杯 350 ml",
  "image": ["https://example.com/images/mug-350.jpg"],
  "description": "寫頁面上看得到的那段介紹",
  "sku": "MUG-350",
  "brand": { "@type": "Brand", "name": "小島陶藝教室" },
  "offers": {
    "@type": "Offer",
    "url": "https://example.com/shop/mug-350",
    "price": "680",
    "priceCurrency": "TWD",
    "availability": "https://schema.org/InStock"
  }
}
```

**文章**

```json
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "陶杯可以放洗碗機嗎？",
  "image": ["https://example.com/images/mug-care.jpg"],
  "datePublished": "2026-12-01T09:00:00+08:00",
  "dateModified": "2026-12-20T15:00:00+08:00",
  "author": { "@type": "Person", "name": "陳小島", "url": "https://example.com/about" }
}
```

**路徑**

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "陶杯", "item": "https://example.com/shop/mugs" },
    { "@type": "ListItem", "position": 2, "name": "手作陶杯 350 ml" }
  ]
}
```

## 放在哪裡

照這個順序選，前面能做就不用往後：

1. 平台後台本來就有的欄位，例如商品價格、庫存、店家資料。填完整就會自動輸出。
2. 平台認可的 SEO 外掛或應用程式。只用一個，兩個一起開會重複。
3. 請網站公司加進版型，資料從後台自動帶入。
4. 自己貼進「自訂程式碼」。只適合不常變的公司資料，**不要手貼商品價格**，改價時一定會忘記。

同一頁不要有兩份互相矛盾的資料。

## 加好之後

1. 再用 Google 的測試工具看一次，然後執行 `page <網址>`。
2. 到 Search Console 用「網址審查」要求建立索引，一頁就好。
3. 兩到四週後看有沒有錯誤。沒有特殊顯示也正常。

| 常見錯誤 | 怎麼改 |
|---|---|
| 價格寫成 `NT$1,200` | 只寫數字 `1200`，幣別放 `priceCurrency` |
| 日期寫成 `2026/12/1` | `2026-12-01`，有時間就加時區 `+08:00` |
| 圖片或網址用 `/images/a.jpg` | 寫完整網址，從 `https://` 開始 |
| 整段讀不出來 | 多半是少一個引號或多一個逗號，或引號被編輯器換成「彎的」 |
| 和頁面不一樣 | 以頁面為準，兩邊一起改 |
| 用了已經停止的種類 | 不用急著刪，也不要再加 |

## 交給網站公司時這樣說

> 請在商品頁的版型輸出 Product 和 Offer（JSON-LD），商品名、圖片、價格、幣別、庫存都從後台帶入，和頁面顯示一致。首頁輸出 Organization，有分類的頁面輸出 BreadcrumbList。不要加評分，也不要加頁面上沒有的內容。完成後請提供三個網址的 Google 複合式搜尋結果測試截圖。

## 練習題

答案給教練看，先讓使用者說。

1. **廠商說「加了 Schema，排名就會上來」。** 不對。它幫助 Google 理解內容，有機會多一些顯示，不是排名保證。
2. **我們的產品只接受詢價，要加 Product 嗎？** 沒有價格和真實評價，不會有特殊顯示，可以先不做。把規格和詢價需要的資料寫清楚更有用。
3. **可以把 Google 地圖的 4.8 顆星寫進自己網站的結構化資料嗎？** 不行，不會顯示，還可能違反規定。
4. **測試工具出現兩份 Product，價格不同。** 可能是版型和外掛各輸出一份。留下會自動更新的那份。

## 官方說明

- 能用的種類 https://developers.google.com/search/docs/appearance/structured-data/search-gallery ｜共同規定 https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- 公司 https://developers.google.com/search/docs/appearance/structured-data/organization ｜店家 https://developers.google.com/search/docs/appearance/structured-data/local-business ｜文章 https://developers.google.com/search/docs/appearance/structured-data/article ｜路徑 https://developers.google.com/search/docs/appearance/structured-data/breadcrumb
- 商品 https://developers.google.com/search/docs/appearance/structured-data/product ｜可購買的商品 https://developers.google.com/search/docs/appearance/structured-data/merchant-listing ｜評論 https://developers.google.com/search/docs/appearance/structured-data/review-snippet
- 測試工具 https://search.google.com/test/rich-results

教材改編自 seo-coach、claude-seo（MIT），見 `CREDITS.md`。
