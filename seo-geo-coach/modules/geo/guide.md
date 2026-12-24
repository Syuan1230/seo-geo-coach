# 讓 AI 找得到、講得對

改自 geo-seo-claude 的可引用性、品牌提及、平台檢查，並用 claude-seo 整理的 Google 官方資料修正。

**修正了三件事：**
- 原版用空格算字數，中文和日文會算錯。現在改算字元。
- 原版會誤判多個爬蟲共用一組規則的 robots.txt。現在依標準分組。
- 原版把 GPTBot 當成 ChatGPT 搜尋爬蟲，也把「134–167 字最佳」和 llms.txt 當成重點。OpenAI 說搜尋用的是 OAI-SearchBot；Google 說沒有理想長度，也不需要 llms.txt。

不給 0–100 分。沒有工具能從網頁內容算出「被 AI 引用的機率」。

## 一、AI 進得來嗎

看 `audit` 結果裡的 `bots`，並讀 `modules/audit/guide.md` 的 CDN 提醒。

| 爬蟲 | 用途 | 建議 |
|---|---|---|
| Googlebot | Google 搜尋與 AI 回答 | 必須允許 |
| Bingbot | Bing 與 Copilot | 必須允許 |
| OAI-SearchBot | ChatGPT 搜尋 | 允許 |
| PerplexityBot | Perplexity 搜尋 | 允許 |
| Claude-SearchBot | Claude 搜尋 | 允許 |
| GPTBot、ClaudeBot | 訓練模型 | 由公司決定，不影響上面的搜尋用途 |

也請確認 Search Console 的「搜尋生成式 AI」控制沒有設成排除。

## 二、AI 講得對嗎

題目在設定網站時就存好了，看 `site.json` 的 `questions`；還沒有就照 `core/business-types.md` 的表換成這家公司的五題。前四題不出現公司名，第 5 題直接問公司是什麼。

每個工具都開**新對話**，並在沒有本教材的地方問。模型和投入程度都用預設，因為要看的是一般人會得到的答案。用客人會用的語言問。ChatGPT、Gemini、Copilot 各問一次，把原文貼回來。每筆記錄：

`python tools/seo.py ai --tool ChatGPT --question 1 --mentioned no --cited "" --wrong ""`

- 只記回答裡真的出現的內容，不要替 AI 補答案，也不要由你自己扮演其他 AI 回答。
- 分開看「有提到公司名」和「有引用官網」。
- 第 5 題講錯，優先修公司資料。前幾題沒提到，先看對應頁面有沒有內容。
- 每月用同樣題目重問。每次回答都會變，三次以上才談趨勢。

## 三、Google 的 AI 帶來多少人

Search Console 的「生成式 AI 成效報表」是免費的，2026-08-31 起所有網站都能用：https://search.google.com/search-console/performance/search-analytics/ai

- 看得到 AI 摘要和 AI 模式帶來的曝光、點擊和點擊率，可以依網頁、國家、日期、裝置分開看。說明頁沒有列出「查詢字」這個項目。
- 不包含 Gemini App 和 ChatGPT，那些只能用上面的五題記錄。
- 看不到報表時，通常是曝光還太少，也可能是網站被設成排除。沒有報表不等於 AI 沒提過這家公司。
- 使用者自己搜尋時看到 AI 摘要引用自己，請使用者貼那段文字和網址，記錄下來，再核對引用的那一頁有沒有寫錯的數字。

說明：https://support.google.com/webmasters/answer/16984139

## 四、內容值得引用嗎

拿一頁來看，每段問三個問題：

1. 單獨剪下這段，看得出在講哪家公司的什麼嗎？
2. 有沒有具體、可查證的事實？
3. 這是不是只有這家公司知道的事？

改法範例（虛構的例子，只示範寫法）：

- 改前：`我們的課程輕鬆有趣，適合每一個人。`
- 改後：`小島陶藝教室的手捏體驗課兩小時，每班最多六人，適合八歲以上、沒有經驗的人。作品燒製約三週，可以寄送。`

不要為了 AI 把文章切碎，也不要另外做一份 AI 版本。

## 五、別的地方怎麼說你

逐一搜尋公司的正式名稱和品牌，記錄網址、公司名、年份、地址、電話、產品說法是否一致：官網、Google 商家檔案、Facebook、Instagram、LINE、YouTube、LinkedIn、同業公會、展覽或平台上的公司頁。

- 自己能改的先改成一致。
- 可以爭取的真實提及：公會、合作夥伴、經銷商、展覽官網、產業或地方媒體報導真實案例。
- 不買提及、不假留言、不在網頁藏給 AI 的指令。

## 深入參考

`sources/live-visibility-and-entity.md`（記錄與誠實原則）、`google-ai-optimization-guide.md`、`geo-citability.md`、`geo-brand-mentions.md`、`geo-platform-optimizer.md`、`llmstxt-evidence.md`。這些檔案裡的統計數字沒有逐一重新查證，不要直接轉述給使用者當事實。
