# Checking a website

Adapted from claude-seo's flows for whole sites, single pages, technical checks, structured data, several languages and before-and-after comparison. The original runs many agents and gives a total score. This version is one repeatable program plus human judgement, with no score, because a score can't stand for what Google thinks.

## Whole site

1. Run `python tools/seo.py audit`. It reads the sitemap first and follows links from the home page if there is none. Above 300 pages it samples each kind evenly. It usually takes one to three minutes.
   - If it says the website's protection does not accept the tool, ask the user to open `collect-pages.html` in the website folder, collect the pages with their own browser, and run it again. The file in Downloads is read automatically.
   - Don't change the User-Agent or get around the protection. The lasting fix is to ask the web team to allow `seo-geo-coach/1.0`.
   - Check only the user's own website, or one whose owner agreed. To look at competitors, open a few pages in a browser.
   - If a page's kind is wrong, set the path with `site --page-type product="/menu/*"` and check again.
2. Read `seo-data/audit-report.md`. If there was an earlier check, begin with how many were fixed and how many are new.
3. Choose **one** P1 item and tell the user which page, why it matters, who can handle it and the next step. To send issues to an agency or web team, use `handoff` and read `modules/vendor/guide.en.md`. Don't read out the full list.
4. Ask the user to open `seo-data/dashboard.html` for the rest.

The program only finds problems with clear rules. A page that isn't on the list isn't necessarily good enough.

## One page

Run `python tools/seo.py page <address>`, then judge these five things yourself. Point to evidence on the page for each one:

| Look at | Good looks like |
|---|---|
| Who it is for | The right customer sees at once that it is for them, such as wholesale or retail, and which area |
| Opening | Two or three sentences say what it is and what it is for |
| Enough to decide | Specifications, process, limits, price or what affects it, and what is needed to buy or book |
| Trust | Certificates and tests name the edition. There are real photos, examples or a named person |
| Next step | A clear way to ask, buy or book, and links to related pages |

## Easy mistakes

- “Too little product information” is a hint, not a Google word count. Enough to decide is enough.
- Several H1s or missing Product data are low priority. Don't put them ahead of empty pages or wrong claims.
- Without a price and real reviews, Product data won't bring special product results on Google. Don't make them up. Reviews a shop marks up about itself on its own website don't show stars either.
- If the tool says a page is empty but it has content, open it. Scripts may load the text, or the page may be all images. Search engines can't always read words in images, so write them as text too.
- “Risky wording” finds words, not guilt. Read the whole sentence, then follow the company facts.
- Speed isn't covered. When you need it, use https://pagespeed.web.dev/ for the home page and the two most important kinds of page, and note LCP, INP and CLS.
- **If the website blocks this tool,** it may block AI crawlers too. Being allowed in robots.txt doesn't prove they get in. Ask the web team to check the real logs for Googlebot, Bingbot, OAI-SearchBot and PerplexityBot. This is something to confirm, not a proven problem.

## After a change

Once it is live, run `page` on that page, then `audit` to compare. Say “done” only when you have seen the change on the live page.

## Further reading

Read one at a time and only when needed: `sources/seo-page.md`, `seo-technical.md`, `seo-schema.md`, `seo-images.md`, `seo-sitemap.md`, `seo-content.md`. For several languages, `seo-hreflang.md` and `hreflang-*.md`. For comparison rules, `drift-comparison-rules.md`. For speed limits, `cwv-thresholds.md`.
