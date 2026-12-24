# Helping AI find you and get you right

Adapted from geo-seo-claude's work on citability, brand mentions, and platform checks, then rechecked against what Google and OpenAI publish.

This file is the procedure. For where AI answers come from, how the tools differ, what to do when one is wrong, and which services are sales talk, read `modules/geo/ai-search.en.md`.

There is no score from 0 to 100. No tool can work out from a page how likely AI is to cite it. There's also no need to count words, write an llms.txt, or cut articles into pieces for AI. Google says none of it is needed.

## 1. Can AI get in?

Look at `bots` in the `audit` result, and read the note on blocking in `modules/audit/guide.en.md`.

| Crawler | Used for | Advice |
|---|---|---|
| Googlebot | Google Search and AI answers | Must be allowed |
| Bingbot | Bing and Copilot | Must be allowed |
| OAI-SearchBot | ChatGPT search | Allow |
| PerplexityBot | Perplexity search | Allow |
| Claude-SearchBot | Claude search | Allow |
| GPTBot, ClaudeBot, Google-Extended | Training models and similar uses | The company decides. It doesn't affect the search uses above |

- Also check that the “Search generative AI” control in Search Console isn't set to exclude the site: https://support.google.com/webmasters/answer/16908024
- A page with `nosnippet` or `max-snippet:0` can't have its text quoted in Google's AI answers.
- If the company doesn't want AI to use its content, first read “Should AI be allowed to use your content?” in `modules/geo/ai-search.en.md`. Blocking the wrong crawler also removes you from search.

## 2. Does AI get it right?

The questions were saved during setup, in `questions` in `site.json`. If there are none, turn the table in `core/business-types.en.md` into this company's five. The first four leave out the company name. The fifth asks what the company is.

Open a **new chat** in each tool, somewhere without this material. Leave the model and effort at their defaults, because you want the answer an ordinary person gets. Ask in the language customers use. Ask ChatGPT, Gemini and Copilot once each and paste the answers back. For each one:

`python tools/seo.py ai --tool ChatGPT --question 1 --mentioned no --cited "" --wrong ""`

- Record only what the answer says. Don't fill gaps for the AI, and don't play the part of another AI yourself.
- Keep “mentions the name” and “cites the website” apart.
- If question 5 is wrong, fix the company facts first. If the earlier ones don't mention the company, first see whether a page covers that topic.
- Ask the same questions each month. Answers change every time, so talk about a trend only after three rounds or more.

## 3. How many people does Google's AI bring?

The generative AI performance report in Search Console is free and has been open to every website since August 31, 2026: https://search.google.com/search-console/performance/search-analytics/ai

- **Choose Export and give the file to the `gsc` command.** The tool recognizes which report it is and lists the pages AI uses most, the pages gaining impressions, and the pages people see but don't click.
- It shows impressions, clicks, and CTR from AI Overviews and AI Mode, by page, country, date, and device. There are no search queries.
- Clicks have been recorded only since December 1, 2026. A zero before that doesn't mean nobody clicked, so don't compare it.
- It leaves out the Gemini app and ChatGPT. For those, only the five questions help.
- **Which topics AI links to you for:** look at the “Generative AI features” card in the Insights report. Pick a topic that matters to the business but where the share is low, and make it the next page to work on. See “The Generative AI performance report” in `modules/coach/search-console.en.md`.
- If the report is missing, there are usually too few impressions, or the website is set to be excluded. No report doesn't mean AI never mentioned the company.
- If the user sees an AI overview citing their site, have them paste the text and address. Record it, then check the cited page for wrong figures.

Help page: https://support.google.com/webmasters/answer/16984139

## 4. Is the content worth citing?

Take one page and ask three questions about each paragraph:

1. If you cut it out, could you still tell which company and what it is about?
2. Does it hold a specific fact that can be checked?
3. Is it something only this company knows?

Example (invented, only to show the method):

- Before: `Our classes are fun and suitable for everyone.`
- After: `Island Pottery's hand-building class lasts two hours, takes up to six people, and suits beginners aged eight and over. Firing takes about three weeks, and we can post your piece to you.`

Don't chop articles into fragments for AI, and don't make a separate AI version.

## 5. What do other places say about you?

Search for the company's official name and brand. Note the address of each page and whether the name, year, address, phone and product claims agree: website, Google Business Profile, Facebook, Instagram, YouTube, LinkedIn, trade associations, and company pages on trade show sites and marketplaces.

- Fix the ones you control first. The order and method are under “Make company facts consistent” in `modules/geo/ai-search.en.md`.
- Real mentions you can work for: associations, partners, distributors, trade show websites, and local or industry media covering a real project. For how to ask, see `modules/audit/links.en.md`.
- Don't buy mentions, post fake comments, or hide instructions for AI in a page.

## Further reading

`modules/geo/ai-search.en.md` covers seven things that really help, how to fix a wrong answer, how to measure without being fooled, and AI that orders for customers. When the user has a quote for GEO services, read it together with `modules/vendor/guide.en.md`.
