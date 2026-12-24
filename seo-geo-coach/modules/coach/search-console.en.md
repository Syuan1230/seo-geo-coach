# Reading Search Console

Read this for lesson 6, the monthly check, or when the user asks what a number means. Use `gsc` to analyze an export. If traffic has suddenly dropped, start with `core/situations.en.md`. Checked against Google's help pages on December 24, 2026.

## First setup

1. Sign in at https://search.google.com/search-console with **the company's** Google account, not a supplier's or an employee's own.
2. Choose “Domain” if you can. It covers www, http and every subdomain, but needs one DNS record where you bought the domain. If that isn't possible, choose “URL prefix” and paste the verification code into your website platform. `core/platforms.en.md` says where.
3. Submit the sitemap once, usually `sitemap.xml`. The platform keeps it up to date, so you don't need to submit it again.
4. Data starts on the day you add the site and nothing earlier can be recovered. Set it up now even if you won't look at it yet.
5. Add your SEO agency under Settings > Users and permissions. Only company accounts should be owners.

## The four numbers

| Name | Meaning | Easy to misread |
|---|---|---|
| Impressions | Your link was on the results page the person loaded | A normal result counts even if they never scrolled to it. In a carousel, they must swipe to it |
| Clicks | They clicked the link and left Google for your site | Not the same as visitors, and not inquiries |
| CTR | Clicks ÷ impressions | There is no universal pass mark. Ads, maps and AI answers push it down |
| Average position | Your highest place for each query, averaged over all queries | Nobody actually sees this rank. A few new queries at position 60 make the average worse |

An AI overview takes up one position and every link inside it shares that position. “Position 1” can mean a small link beside an AI answer.

**Look at the trend in clicks and impressions first, and at position last.** Google recommends the same.

## What the data can't show

- **The table adds up to less than the total. That is normal.** Rare queries are hidden for privacy, and the table exports at most 1,000 rows.
- It goes back 16 months. Save an export every six months if you want to compare further.
- Dates follow US Pacific Time. Only the 24-hour view uses your computer's time. A dotted line means the data isn't complete, so don't compare it with full days.
- The Pages table counts clicks on duplicates toward the canonical page.
- You can filter branded and non-branded queries, but AI does the sorting and makes mistakes, and sites with few impressions don't get the filter. `gsc` uses the brand spellings you saved, so the two will differ.
- It can't show who someone was or whether they bought. For that you need GA4 and your own orders. See `analytics.en.md`.

## How often to look

**Five minutes a week:** Open the Insights report. If one page is clearly up or down, look at it. If not, you're done.

**Fifteen minutes a month:** Export the last 16 months, run `gsc` and answer in this order:

1. Are non-brand clicks up or down on the previous 28 days and on last year?
2. Which non-brand queries at positions 5 to 20 have the most impressions, and which page is in charge of each?
3. Which page is seen a lot but rarely clicked?
4. Are the important pages all indexed?
5. Choose **one** thing. Write down today's number and the date you'll look again.

## What you see, and what to do

Find the matching row, do the check, then decide. Don't skip the check and start changing things.

| What you see | Likely reason | Check first | Usual decision |
|---|---|---|---|
| Position 5–20 with steady impressions | The page fits but the answer is incomplete | Search in a private window. What do the top three answer that you don't? | Add a section with facts, and one or two internal links |
| Top 10, few clicks | The title is unclear, the searchers aren't your customers, or AI answers, maps or ads sit above you | Look at the real results page | Right people: rewrite the title and description. Wrong people: ignore the term |
| Impressions up, CTR down | New queries at lower positions pull the average down | Has CTR changed for the queries you already had? | If not, this is good news. Leave it |
| Impressions steady, fewer clicks | Google rewrote your title, or an AI answer now sits above you | Does the title in the results match yours? | If rewritten, bring the title closer to the text. If there is an AI answer, see whether it cites you |
| One query shows two of your pages | Two pages cover the same thing | Do readers of both want the same thing? | Merge or split the work only if they do. See lesson 7 |
| Almost everything is brand queries | Only people who know you can find you | Do your main products or services have their own pages? | Create those pages, not more news posts |
| Mobile is far worse than desktop | Hard to read, small buttons or slow | Click through from the results on your own phone | Ask the web team to fix the template |
| Traffic from countries you don't sell to | The content happens to fit searches there | Has it brought any inquiries? | If not, ignore it. Don't block it |

## Before you compare

“Up”, “down” and “gone” need two periods that **can be compared**: the same website, the same number of days, the same countries and devices, matching weekdays, and no long holiday in one of them.

- With only one period, you can describe how things are now, not whether they improved.
- With single-digit clicks, one or two people swing the percentage. Say there is too little data and look at impressions.
- On the day you change something, right-click that date on the Performance chart and add a note saying what changed and where. You can keep 200 notes of 120 characters. They are deleted after 500 days. Leave out personal details.

## A page isn't indexed

Google says sites with fewer than 500 pages usually don't need the Page indexing report. Check that the home page and main pages are indexed. For a single page, use URL Inspection in the search bar at the top. Don't treat the number of `site:` results as a count.

| Reason shown | In plain words | What to do |
|---|---|---|
| Crawled - currently not indexed | Google looked and didn't think it was needed | Too little content, or too close to another page. Add something only you have, then ask again |
| Discovered - currently not indexed | Google knows it exists but hasn't looked | Link to it from the home page or a related page and wait a week or two |
| Alternate page with proper canonical tag, Page with redirect | You named another page as the official one | Usually nothing |
| Duplicate without user-selected canonical, or Google chose a different one | Google picked another page | Merge them if they really are the same. If not, make the difference clear |
| Excluded by ‘noindex’, Blocked by robots.txt | Your site asks to stay out | Change it only if you want the page found. See `core/platforms.en.md` |
| Soft 404 | It opens but looks like a missing page | Add content, or return a real 404 |
| Not found (404) | The page is gone | Redirect it if there is a replacement. Otherwise leave it |
| Server error (5xx), 403, 401 | Google can't get in | Ask the web team, and check that the firewall isn't blocking Googlebot |

- “Request indexing” has a daily limit and no guarantee. Pressing it again doesn't help.
- “URL is on Google” means the page can appear, not that it will.
- After you fix a whole group, press Validate fix once. It usually takes up to two weeks. Don't press it again while it runs.

## Pages nobody clicked in 90 days

The more of these you have, the harder it is to see which pages matter. Handle at most 30 at a time and choose one option for each:

- **Customers still ask about it:** Add a case, a price range, a limit, or a question a customer really asked.
- **Another page covers the same thing:** Merge into the better one and redirect the old address with a 301.
- **No use to the business, and nobody links to it:** Remove it. Check for outside links and past inquiries first.
- **It was never meant for search,** such as warranty registration or a thank-you page: Keep it.

Don't delete hundreds of pages at once. Google calls removing content a last resort.

## When Google releases an update

Keep three kinds of statement apart, so that a coincidence doesn't become a cause:

1. **Official facts:** Find the name, start and end dates at https://status.search.google.com/summary. Google rarely says what an update targets.
2. **Your data:** Wait at least a week after it ends, then compare the week after with the week before it began.
3. **What others observed:** News and SEO analysis. Say who, and what data they looked at. It isn't Google speaking.

Then separate one thing only: Is it the whole site or one kind of page? Brand or non-brand? Did you change the site that week? What about the same time last year? A matching date means it is worth checking, not that it is the cause.

## The Generative AI performance report

https://search.google.com/search-console/performance/search-analytics/ai

- It covers AI Overviews and AI Mode, not the Gemini app. You get impressions, clicks and CTR by page, country, date and device, but no queries or positions.
- These numbers are already included under “Web” in the main report. Don't add them again.
- Export it and run `gsc`. The tool recognizes it.
- Look first at the pages that appear most and check that their figures and conditions are right. AI repeats them.
- **To see which topics AI links to you for,** open the Insights report and find the “Generative AI features” card. It groups similar searches and tells you roughly what share of the AI answers in each group linked to your site, in five bands from 0–20% to 80–100%. A group needs more than 100 impressions to get this figure, and the original queries aren't shown. Google has been opening it up in stages since December 2026, so you may not have it yet.
- If you can't see the report, there are usually too few impressions. The site may also be set to exclude generative AI features in Settings. That removes it from AI Overviews and AI Mode, so leave it alone unless the company has really decided to do that.

## When someone suggests connecting Search Console to your AI

You don't need to. One export a month is enough for everything in this guide, and nobody else gets into your account.

If you still want to try it, ask three things first:

1. **Who made it?** As of December 2026, Google hasn't announced an official way to do this. Most guides online use a connection built by another company or an individual.
2. **What access does it want?** Agree only if the consent screen says “view”. If it says “manage”, or asks for your password, stop.
3. **How do you take it back?** Go to https://myaccount.google.com/linkedapps, open “Access to your Google Account”, pick the name, then choose See details > Remove access. If you were only trying it out, do this the same day.

## How long changes take

These come from experience and are not promises. Look for a problem only after the time on the right.

| What you did | Usually | Look again if |
|---|---|---|
| New page gets indexed | One day to two weeks | Four weeks: check noindex, internal links and whether there is enough content |
| New title or description | A few days to three weeks | Still the old one after three weeks: Google may have rewritten it. Compare the title with the text |
| Removed a mistaken noindex | Days to a few weeks | Four weeks: use URL Inspection to see what Google sees |
| Improved the content | Weeks to a few months | Impressions unchanged after three months: check whether anyone searches for the topic |
| Moved or changed addresses | Several weeks of ups and downs | Not back after two months: run `moved` to check the redirects |

On the day it goes live, run `change <address> --what "what you changed"`. It sets a date 30 days later and lists the two periods to compare. Then decide like this:

- **CTR is higher and position is about the same:** the title works. Keep it, and write the next one the same way.
- **More impressions, or new queries:** the added content was right. Read the new queries and decide whether to add another section.
- **Nothing changed:** after a new title, try another version. After adding content, wait one more month.
- **It got worse:** check first whether the whole site fell, for example in a quiet season or after a Google update. If only this page fell, put the old text back. `brief` saved it in `drafts/`.
- **A difference of a few clicks:** you can't conclude anything yet. Record “too little data” and look again next month.

## Exercises

The user's own data is best. Without any, use `gsc --demo` or these. The answers are for the coach. Let the user go first.

1. **A query has 960 impressions, 1 click and position 14.6. What first?** Search for it and see what kind of pages rank in the top three, then check whether your page answers it. Don't start with the title. Most people never reach page two.
2. **CTR fell from 4% to 2%, impressions tripled, and clicks went from 40 to 60. Is that worse?** No. You gained impressions and clicks.
3. **80 brand clicks, 21 non-brand. The agency says “traffic grew 30%”. What do you ask?** Which kind grew? Are those 21 more or fewer than before?
4. **Clicks halved last Wednesday and impressions didn't change. Name three checks.** What changed on the site that day, whether the title in the results changed, and whether something new sits above you.
5. **40 pages are “Discovered - currently not indexed”. All are color filters. Do they need fixing?** No. They never needed to be indexed on their own.

## Official pages

Performance report https://support.google.com/webmasters/answer/7576553, how numbers are counted https://support.google.com/webmasters/answer/7042828, Page indexing https://support.google.com/webmasters/answer/7440203, URL Inspection https://support.google.com/webmasters/answer/9012289, notes https://support.google.com/webmasters/answer/16530728, Generative AI report https://support.google.com/webmasters/answer/16984139, data problems https://support.google.com/webmasters/answer/6211453

Adapted from seo-coach (MIT). See `CREDITS.en.md`.
