# Checking a website

Adapted from claude-seo's flows for whole sites, single pages, technical checks, structured data, several languages, and before-and-after comparison. This version is one repeatable program plus human judgment, with no score, because a score can't stand for what Google thinks.

## Whole site

1. Run `python tools/seo.py audit`. It reads the sitemap first and follows links from the home page if there is none. Above 300 pages it samples each kind evenly.
   - **One run takes about 90 seconds at most.** If it says some pages are left, carry on with what you have, then run it again when there's a pause. It continues where it stopped. If your app allows long commands, add `--wait` to finish in one go.
   - **If it says the website's protection doesn't accept the tool,** ask the user to open `collect-pages.html` in the website folder, collect the pages with their own browser, and run it again. The file in Downloads is read automatically.
   - Don't change the User-Agent or get around the protection. The lasting fix is to ask the web team to allow `seo-geo-coach/1.0`.
   - Check only the user's own website, or one whose owner agreed. To look at competitors, open a few pages in a browser.
   - If a page's kind is wrong, set the path with `site --page-type product="/menu/*"` and check again.
2. Read `seo-data/audit-report.md`. If there was an earlier check, begin with how many were fixed and how many are new.
3. Choose **one** P1 item and tell the user which page, why it matters, who can handle it, and the next step. To send issues to an agency or web team, use `handoff` and read `modules/vendor/guide.en.md`. Don't read out the full list.
4. Ask the user to open `seo-data/dashboard.html` for the rest.

The program only finds problems with clear rules. A page that isn't on the list isn't necessarily good enough.

## What to do with each finding

| Level | The report says | Look first at | Details |
|---|---|---|---|
| P1 | Page doesn't open, page set to stay out of search, website not fully on HTTPS | Whether it's on purpose. Carts and account pages don't belong in search | `modules/audit/technical.en.md` |
| P1 | Page has almost no text | The page in a browser. The text may be inside images, or appear only after a script runs | `modules/audit/technical.en.md`, `modules/writing/articles.en.md` |
| P1 | Risky wording, company figures disagree | The whole sentence. Then ask the user which version is right | `core/claims.en.md`, `core/industries.en.md`, `modules/writing/trust.en.md` |
| P1 | Information the law requires is missing | Whether it is only in an image. If there is no license, stop and ask the authority before adding any text | `core/industries.en.md` |
| P1 | Phone, address, or hours missing | Whether they are only in an image | `modules/audit/local.en.md` |
| P2 | Links on your site that don't open | Which pages link there, with `links <address>` | `modules/audit/links.en.md` |
| P2 | Wording to prove or rewrite | Whether there is evidence with a period and scope. If so, add it. If not, rewrite | `core/claims.en.md`, `core/industries.en.md` |
| P2 | No title, shared titles, or a title that doesn't say what the page is about | Which page matters most. Change that one first | `modules/writing/titles.en.md` |
| P2 | Too little product or service information | Whether there's enough to decide, not the word count | `modules/writing/articles.en.md`, `modules/audit/shop.en.md` |
| P2 | Settings in the wrong place, no mobile layout, structured data errors | Send them to the web team with an example address | `modules/audit/technical.en.md`, `modules/audit/structured-data.en.md` |
| P3 | No description, redirects, sitemap, matching languages, canonical, alt text | Handle them together at the next redesign | The files above, plus `modules/audit/languages.en.md` and `modules/audit/speed-images.en.md` |

For anything else, follow the fix written in the report. When the user says something is on purpose, note it in the company facts and don't raise it again.

## One page

Run `python tools/seo.py page <address>`, then judge these five things yourself. Point to evidence on the page for each one:

| Look at | Good looks like |
|---|---|
| Who it is for | The right customer sees at once that it is for them, such as wholesale or retail, and which area |
| Opening | Two or three sentences say what it is and what it is for |
| Enough to decide | Specifications, process, limits, price or what affects it, and what is needed to buy or book |
| Trust | Certificates and tests name the edition. There are real photos, examples, or a named person |
| Next step | A clear way to ask, buy, or book, and links to related pages |

## Easy mistakes

- “Too little product information” is a hint, not a Google word count. Enough to decide is enough.
- Several H1s or missing Product data are low priority. Don't put them ahead of empty pages or wrong claims.
- Without a price and real reviews, Product data won't bring special product results on Google. Don't make them up. Reviews a shop marks up about itself on its own website don't show stars either.
- If the tool says a page is empty but it has content, open it. Scripts may load the text, or the page may be all images. Search engines can't always read words in images, so write them as text too.
- “Risky wording” finds words, not guilt. Read the whole sentence, then follow the company facts.
- Speed isn't covered. When you need it, use https://pagespeed.web.dev/ for the home page and the two most important kinds of page, and follow `modules/audit/speed-images.en.md`.
- **If the website blocks this tool,** it may block AI crawlers too. Being allowed in robots.txt doesn't prove they get in. Ask the web team to check the real logs for Googlebot, Bingbot, OAI-SearchBot, and PerplexityBot. This is something to confirm, not a proven problem.

## After a change

- Once it is live, run `change <address> --what "what you changed"` to confirm and record it, then `audit` to compare. Say “done” only when you have seen the change on the live page. If you only changed images, links or settings, add `--anyway`.
- After a redesign, new addresses, or a new platform, run `moved` to see whether each old address leads to the right page. See `core/situations.en.md`.

## Topics

Read one section at a time. Each file covers what to give the web team or do yourself, exercises, and official links.

| To handle | Read |
|---|---|
| Indexing, robots.txt, redirects, mobile, JavaScript, acceptance checklist | `modules/audit/technical.en.md` |
| Several languages, translation, selling abroad | `modules/audit/languages.en.md` |
| Structured data and ready templates | `modules/audit/structured-data.en.md` |
| Speed, images, video | `modules/audit/speed-images.en.md` |
| Product pages, categories, shopping platforms, what the page must show in each country | `modules/audit/shop.en.md` |
| Google Business Profile, reviews, maps | `modules/audit/local.en.md` |
| Links on your site, and getting other sites to mention you | `modules/audit/links.en.md` |
