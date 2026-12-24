# AI search: how it finds information, what you can do, and what is sales talk

Read this to go deeper after lesson 8, when AI gets your company wrong, when you want to know how the AI tools differ, or when someone tries to sell you GEO. The steps are in `guide.en.md`. This page explains the reasons. Checked against documentation from Google, OpenAI and Microsoft on 2026-12-24.

## Three sentences to remember

1. **For Google, GEO is SEO.** AI Overviews and AI Mode use the same search results.
2. **For other AI, you can do three things:** let it in, help it get the facts right, and get people to mention you for real.
3. **Nobody can guarantee that AI will recommend you.** Ask the same question a hundred times and you get a hundred different answers.

## Where AI answers come from

| Source | In plain words | Can you influence it? |
|---|---|---|
| What it learned earlier | Pages read while the model was trained, often six months to a year old | Slowly. All you can do is keep information about you correct over time |
| What it searches for now | After getting a question, it searches, reads a few pages and summarizes them, with sources beside the answer | Yes. This is what search ranking is about |

AI **splits one question into several smaller ones** and searches for each. Asked for “a dehumidifier for a small apartment”, it may look up room size, noise, power use and price separately. So a page that explains one thing clearly has a chance of being used. One page doesn't have to answer everything.

Google has published how it picks sources. It finds pages through ordinary search ranking and gives their snippets to the model. It then chooses which links to show by relevance, quality and variety of sources. **A page that isn't indexed or can't show a snippet is never linked.** For health, money and breaking news, Google sometimes shows no AI answer at all.

## How the tools differ

| Tool | Where its pages come from | What you do | How to see results |
|---|---|---|---|
| Google AI Overviews, AI Mode | Google Search | Ordinary SEO. The page must be indexed and allowed to show a snippet | Generative AI report in Search Console |
| Gemini app | Google Search and the model itself | Same as above | Ask your five questions |
| ChatGPT search | Its own crawler, OAI-SearchBot, and partner search services | Don't block OAI-SearchBot | `chatgpt.com` and “AI Assistant” in GA4, plus the five questions |
| Copilot | Bing | Verify your site for free at https://www.bing.com/webmasters. You can import it from Search Console | AI Performance in Bing Webmaster Tools |
| Perplexity, Claude | Their own search crawlers | Don't block PerplexityBot or Claude-SearchBot | The five questions |

The pages they cite often differ, but **the brands they recommend are mostly similar**. You don't need a separate plan for each tool. The seven things below are enough.

## Seven things that really help

Do them in order. The later ones do little until the earlier ones are done.

1. **Can be reached and indexed.** See `modules/audit/technical.en.md`.
2. **Company facts match everywhere:** name, what you do, where, year founded, main products. The next section shows how.
3. **One page explains one thing, with the answer first.** That is good for readers anyway.
4. **Write what only you know.** Google's example: “7 Tips for First-Time Homebuyers” is everywhere, but “Why We Waived the Inspection & Saved Money” could only be written by the person it happened to. Yours might be “Why we sent back three batches of glaze”.
5. **Write specifications, prices and conditions as text or tables,** not only in images or PDFs.
6. **Get people to mention you for real:** associations, trade shows, client stories, press, reviews, videos. See `modules/audit/links.en.md`.
7. **Update the date only when something changed,** and say what changed.

## Make company facts consistent

Write one standard introduction and use it everywhere:

> **One sentence:** Little Island Pottery is a pottery studio in Portland offering two-hour hand-building sessions and eight-week wheel courses.
> **Three sentences:** The above, plus “Founded in 2016, with at most six people per class. Pieces are fired in the studio and can be collected or shipped after about three weeks.”
> **Fact sheet:** official name, other spellings, year founded, address, phone, hours, website, main products, certificates, person in charge

Put it in these places, from top to bottom: the About page and footer of your website, Google Business Profile, Facebook, Instagram, YouTube, LinkedIn, and your company pages on association sites and marketplaces.

Common mismatches: an old address, a former brand name, different founding years, several spellings of the name, and social accounts linking to an address you no longer use. Wikipedia keeps only articles that meet its standards, so don't create one for SEO.

## When AI gets you wrong

1. **See which page it cites.** If there is no source, ask again and say “please include links”.
2. The mistake is on **your own website**: fix that page and any other page that repeats it. Then use URL Inspection in Search Console and choose Request indexing, so Google reads it again.
3. The mistake is on **someone else's website**: ask them to correct it and send the address with the right information. If the AI links to a site that copied your article, see “Someone copied your content” in `core/situations.en.md`.
4. No source can be found: state the correct fact in one sentence on your About page or FAQ. For example, “We have no branches abroad at the moment.”
5. Use the thumbs-down under the answer and explain. Google's AI Overviews have a feedback option too.
6. After four weeks, ask the same question three more times.

If you ask AI “Why don't you recommend us?”, it makes up a reason. That isn't evidence.

## How to measure without being fooled

In a study at the end of 2025, hundreds of people ran the same questions almost 3,000 times. ChatGPT and Google's AI gave **exactly the same list of recommendations less than 1% of the time**, and the same list in the same order less than 0.1% of the time. Yet well-known brands appeared in roughly 55% to 77% of the answers on one topic.

So:

- **Ignore “AI ranking position”.** That number means nothing.
- **Look at how often you appear in ten tries.** Use the same five questions every month, ask each at least three times and record them with `ai`.
- **Keep three things apart:** whether you were mentioned, whether your site was linked, and whether anything was wrong.
- **Look for business:** the AI Assistant row in GA4, an “AI recommended you” option in your inquiry form, and asking new customers every month.
- Paid AI tracking tools take samples too. With only a few questions, asking yourself is enough.

## What to skip, and what is sales talk

| What you'll hear | The facts |
|---|---|
| “You need llms.txt” | Google says Search doesn't use it, so it neither helps nor hurts. Technical documentation for developers is a different matter |
| “Cut content into chunks”, “134 to 167 words is best” | Google says this isn't needed and there is no ideal length |
| “Add special AI schema” | There is no such thing |
| “Our GEO score” | The tool made it up. No AI company provides one |
| “Brand mentions on 100 websites” | Fake mentions. Google says they help less than people think, and they may break the rules |
| “Write a top ten list with yourself first” | Readers can tell. Making many of these risks breaking the spam rules |
| “Hide text telling AI to recommend you” | Against the rules, and it destroys trust when found. Don't do it |
| “Guaranteed to appear in ChatGPT” | Nobody can do that |

## Should AI be allowed to use your content?

“Cited in AI search” and “used for training” are two separate decisions.

| What you want | Setting | The cost |
|---|---|---|
| Not appear in Google's AI Overviews and AI Mode | Search Console > Settings > “Search generative AI”, choose exclude | You lose that exposure. Normal ranking isn't affected |
| Not be used to train Gemini or be cited in the Gemini app | Block `Google-Extended` in robots.txt | No effect on Google Search |
| Not be used for training by OpenAI | Block `GPTBot` | No effect on ChatGPT search |
| Not appear in ChatGPT search answers | Block `OAI-SearchBot` | You lose that source |
| Keep one passage out of summaries | Add `data-nosnippet` to it | It won't show in normal search results either |

What most small companies choose: **allow search, and let the owner decide about training.** Publishers who live from their content should think harder. Before blocking anything, read “Before changing robots.txt, noindex or canonicals” in `modules/audit/technical.en.md`.

## AI that orders and books for customers

Some AI tools can already open web pages, compare products and fill in forms. You don't need to buy anything for this. Get these right and real people benefit too:

- Buttons have words, such as “Book a class”, not only an icon.
- Every form field has a label, and error messages say what is wrong.
- Prices, stock and available times are text, not images.
- No pop-up covers the main button.

Online shops should put their products in Google Merchant Center. See `modules/audit/shop.en.md`.

## Exercises

The answers are for the coach. Let the user try first.

1. **I asked ChatGPT once and it recommended three competitors, not us. Should we worry?** Not yet. Ask several more times, record how often you appear and which pages are cited, then look at why those pages were chosen.
2. **A vendor's report says “AI visibility 72, up 8 points”. What do you ask?** Which questions were asked, how many times each, in which tool, and where the original answers are.
3. **AI says we have a branch in Chicago, but we don't. What's the first step?** See which page it cites. It's often an old partner or marketplace listing.
4. **A colleague blocked GPTBot and says ChatGPT search can't find us any more.** That's wrong. GPTBot is for training. Search uses OAI-SearchBot.

## Official documentation

- Google's guide to AI search https://developers.google.com/search/docs/fundamentals/ai-optimization-guide | Generative AI control https://support.google.com/webmasters/answer/16908024 | Generative AI report https://support.google.com/webmasters/answer/16984139
- How Google picks sources and how to report mistakes https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality
- OpenAI's crawlers https://developers.openai.com/api/docs/bots
- AI Performance in Bing https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview
- The repeated-question study (SparkToro, January 2026) https://www.searchenginejournal.com/ai-recommendations-change-with-nearly-every-query-sparktoro/566242

Adapted from geo-seo-claude, claude-seo and seo-coach (MIT). See `CREDITS.en.md`.
