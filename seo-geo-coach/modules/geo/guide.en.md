# Helping AI find you and get you right

Adapted from geo-seo-claude's work on citability, brand mentions and platform checks, and corrected with the Google documents collected by claude-seo.

**Three corrections:**
- The original counted words by spaces, which is wrong for Chinese and Japanese. We count characters there.
- The original misread robots.txt when several crawlers share one group. We now follow the standard.
- The original treated GPTBot as ChatGPT's search crawler and focused on “134 to 167 words is best” and llms.txt. OpenAI says search uses OAI-SearchBot. Google says there is no ideal length and no need for llms.txt.

There is no score from 0 to 100. No tool can work out from a page how likely AI is to cite it.

## 1. Can AI get in?

Look at `bots` in the `audit` result, and read the note on blocking in `modules/audit/guide.en.md`.

| Crawler | Used for | Advice |
|---|---|---|
| Googlebot | Google Search and AI answers | Must be allowed |
| Bingbot | Bing and Copilot | Must be allowed |
| OAI-SearchBot | ChatGPT search | Allow |
| PerplexityBot | Perplexity search | Allow |
| Claude-SearchBot | Claude search | Allow |
| GPTBot, ClaudeBot | Training models | The company decides. It doesn't affect the search uses above |

Also check that the control for generative AI in Search isn't set to exclude the site in Search Console.

## 2. Does AI get it right?

The questions were saved during setup, in `questions` in `site.json`. If there are none, turn the table in `core/business-types.en.md` into this company's five. The first four leave out the company name. The fifth asks what the company is.

Open a **new chat** in each tool, somewhere without this material. Leave the model and effort at their defaults, because you want the answer an ordinary person gets. Ask in the language customers use. Ask ChatGPT, Gemini and Copilot once each and paste the answers back. For each one:

`python tools/seo.py ai --tool ChatGPT --question 1 --mentioned no --cited "" --wrong ""`

- Record only what the answer says. Don't fill gaps for the AI, and don't play the part of another AI yourself.
- Keep “mentions the name” and “cites the website” apart.
- If question 5 is wrong, fix the company facts first. If the earlier ones don't mention the company, first see whether a page covers that topic.
- Ask the same questions each month. Answers change every time, so talk about a trend only after three rounds or more.

## 3. How many people does Google's AI bring?

The generative AI performance report in Search Console is free and has been open to every website since 31 August 2026: https://search.google.com/search-console/performance/search-analytics/ai

- It shows impressions, clicks and CTR from AI Overviews and AI Mode, by page, country, date and device. The help page doesn't list search queries.
- It leaves out the Gemini app and ChatGPT. For those, only the five questions help.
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

- Fix the ones you control first.
- Real mentions you can work for: associations, partners, distributors, trade show websites, and local or industry media covering a real project.
- Don't buy mentions, post fake comments or hide instructions for AI in a page.

## Further reading

`sources/live-visibility-and-entity.md` (recording and honesty), `google-ai-optimization-guide.md`, `geo-citability.md`, `geo-brand-mentions.md`, `geo-platform-optimizer.md`, `llmstxt-evidence.md`. The statistics in these files haven't been rechecked one by one, so don't repeat them to the user as facts.
