# Site technology: make sure Google can get in

Read this when the audit shows a P1 item or "ask the web team", when pages won't get indexed, or before anyone touches robots.txt, noindex, canonicals or redirects. You don't need to code to follow it. For the parts someone else has to do, the acceptance checklist near the end can be handed over as it is. Checked against Google's documentation on 2026-12-24.

## A five-minute check by eye

`audit` and `page` cover most of this. Without the tools:

| Look at | How | If something is wrong |
|---|---|---|
| Does it open? | Open the home page and two main pages on a phone, using mobile data | Doesn't open or very slow: start with the host or platform |
| Is Google blocked? | Open `yourdomain/robots.txt` and look for `Disallow: /` with nothing after it | That line blocks the whole site |
| Is it set to stay out of search? | Paste the address into URL Inspection in Search Console | If it says "noindex", turn that off in the website settings |
| Does Google see what you see? | URL Inspection > "Test live URL" > "View tested page" and look at the screenshot | A blank screenshot suggests the content only appears after code runs |
| Are there several versions of the address? | Open http, https, with www and without www | All four should end at the same address |
| Do links lead to the new page? | Can you reach it within three clicks from the home page? | Add links from the menu, category pages or related pages |

Don't judge how much is indexed from the number shown for `site:yourdomain`. It is only a rough estimate.

## Which setting does what

This is where most people get mixed up.

| Setting | What it does | What it can't do |
|---|---|---|
| robots.txt | Tells crawlers which paths not to fetch | **It can't remove a page from Google.** Once a page is blocked, Google can't see a noindex on it either |
| noindex | Asks for the page to stay out of search results | Google has to be able to open the page to read it |
| canonical | When content is duplicated, suggests which page is the original | It is only a suggestion. It can't merge pages with different content |
| 301 redirect | Moves an old address to a new one for good. Visitors and Google are both taken there | A redirect to an unrelated page is treated as if the page were gone |
| 404 or 410 | The page really is gone and drops out of results after a while | If there is a replacement page, use a 301 instead |
| Sitemap | Lists the addresses you want indexed | It doesn't guarantee indexing or affect ranking |
| Password | Truly keeps people out | Test sites and internal material need this. None of the above is enough |

**In short:** don't want it fetched, robots.txt. Don't want it shown, noindex. Duplicated, canonical. Moved, 301. Gone, 404. Confidential, password.

## Before changing robots.txt, noindex or canonicals

Get one of these wrong and pages disappear from Google over days or weeks while the website itself looks perfectly normal.

1. Copy the whole current setting and save it.
2. Change one thing only.
3. Straight away, run "Test live URL" on the home page and one main page.
4. Look again a week later. If something went wrong, paste the original back and request indexing. Recovery usually takes days to weeks.

A small website's robots.txt needs no more than this. If the platform creates it for you, leave it alone:

```
User-agent: *
Disallow: /cart/
Disallow: /account/

Sitemap: https://yourdomain/sitemap.xml
```

- Don't block CSS, JavaScript or images. Google would see a broken page.
- For whether AI services may use your content, see the crawler section of `modules/geo/guide.en.md`.

## When security tools keep Google out

If the site opens for you but not for Google, the cause is often a firewall or a service such as Cloudflare.

- **If the site uses Cloudflare, check this once.** In July 2026 it split its AI crawler settings into search, agent and training, and from September 15 it applies stricter rules to crawlers that do both search and training. A site that once turned on "Block AI bots" may be blocking Google's or Bing's crawler as well. Go to Security > Settings, filter by Bot traffic and look at the AI crawler settings. Make sure search is allowed, then confirm with "Test live URL".
- Check the host's own "bot protection" and country blocking too. Google crawls mostly from the United States.
- If the test shows a 403, keeps loading or shows a verification screen, send the screenshot to the web team. Ask them to let Googlebot and Bingbot through and to verify them by reverse DNS, because anyone can copy the name.

## Addresses

- Short, readable, lowercase words joined by hyphens: `/ceramic-mug`, not `/p?id=1234`.
- Google can read addresses in other scripts, but they turn into a long string of codes when pasted elsewhere. Use English words for new pages, and don't change old addresses just to make them look nicer.
- Google ignores whatever comes after `#`, so don't rely on it alone to switch important content.
- Tracking tags such as `?utm_source=` need no work as long as the canonical points to the version without them. Most platforms already do this.

## Redirects and missing pages

- Use a 301 for a permanent move and a 302 only for something temporary, such as a campaign page.
- Go there in one step: A straight to C, not A to B to C. Change the links on your own site to C as well.
- Redirect only when a page with the same content exists. Otherwise let it be a 404. Sending everything to the home page is the most common approach and the least useful one.
- A good 404 page has a search box, the main categories and a way to contact you.
- **A page that looks like a 404 but reports "OK"** is called a soft 404, for example "No products found". Add content, or ask the web team to return a real 404.
- After a redesign, `moved` checks every old address in one go.

## The mobile version

Google indexes and ranks the mobile version. So:

- Text, titles and images should match the desktop version. A paragraph removed on phones to save space is a paragraph Google doesn't see. Putting it in a section people can expand is fine.
- Text should be readable without zooming, buttons easy to tap with a thumb, and the screen shouldn't slide sideways.
- Ads and sign-up windows that cover the screen on arrival hurt the experience. Consent windows required by law and small banners are fine.

## Content that only appears after code runs

Some websites send an empty page first and fill it in with JavaScript. Google can usually read it, but it is slower and breaks more easily. Many AI crawlers don't run code at all and see a blank page.

- If the tool says the page is empty but you can see text in the browser, this is usually why.
- Ask the web team to have the server prepare the content (server-side rendering or static pages). At the very least the title, description, main text, price and canonical should be in the page source.
- "Load more" buttons and infinite scrolling need real page addresses behind them, because crawlers don't press buttons.

## Sites with a lot of products

Under about a thousand pages you rarely need to worry about Google not getting through them. Read this only if you have many products and filters:

- **Filters and sorting** can create tens of thousands of addresses, such as `?color=red&sort=price`. Block the combinations nobody searches for in robots.txt, or keep them out of the index. For the ones people do search for ("black travel mug"), make a proper category page.
- **Numbered pages** should each have their own canonical. Don't point them all at page one, or products further back may never be found. Connect the pages with ordinary links.
- **A product listed in several categories** should have one address, and every canonical should point to it.
- **Sold-out products:** if it will be restocked, keep the page and show "out of stock" and the expected date. If it is discontinued and there is a newer model, use a 301. If there is nothing to replace it, let it be a 404.

## Sitemap

- Include only the final addresses you want indexed. Leave out redirects, 404s and pages you keep out of search.
- One file holds up to 50,000 addresses or 50 MB. Platforms split it for you.
- `lastmod` must be the real date of change. If every page says today, Google stops believing it. Google ignores `priority` and `changefreq`.
- Submit it once in Search Console. You don't need to submit it again.

## Security and basic upkeep

- Use HTTPS on every page, with a certificate that renews itself. "Not secure" means the certificate has expired, the site is still on http, or the page loads images or code over http.
- Keep the system, theme and plugins up to date and delete the ones you don't use. Outdated plugins are the most common way in for hackers.
- Does the Back button work? Some ad scripts trap visitors, and Google has acted against that since June 2026.
- Back up automatically every week, and try restoring a backup at least once.
- Know when the domain and hosting expire, and make sure someone reads the billing email.

## Acceptance checklist for the web team

Before a redesign, a platform move or a repair job, paste the lines you need and agree on how each one will be confirmed.

- [ ] We can edit the title, description, address, main heading, body text and image alt text on every page ourselves
- [ ] http, https, www and non-www all lead to one address in a single step
- [ ] Addresses that don't exist return a 404 and don't go to the home page
- [ ] noindex and `Disallow: /` are removed at launch, and test sites are protected by a password
- [ ] The main text, title and price are visible in the page source
- [ ] The mobile version has the same content as the desktop version
- [ ] A sitemap is created automatically and contains only final addresses
- [ ] Every page has its own canonical, and filter and sorting addresses are dealt with
- [ ] Old addresses have a complete 301 list
- [ ] Googlebot, Bingbot and the AI search crawlers you agreed to are not blocked
- [ ] IndexNow for Bing is switched on if the platform offers it. Google doesn't use it
- [ ] The company owns the domain, hosting, website admin, Search Console and analytics accounts

## Exercises

The answers are for the coach. Let the user try first.

1. **To remove an old campaign page from Google, is adding it to robots.txt right?** No. If Google can't get in, it can't see a noindex, and the address may stay. Set noindex, or delete the page so it returns a 404.
2. **The web company says, "We redirected all 200 old addresses to the home page." What's the problem?** Google treats those pages as gone, and customers don't find what they came for. Match them one by one.
3. **A competitor has 30,000 pages indexed and we have 80. Should we add more?** The number of pages isn't the goal. First see how many of the 80 bring in customers.
4. **The tool says the home page is empty, but it clearly has content.** The content may only appear after code runs. Check the "Test live URL" screenshot and the page source.

## Official documentation

- Minimum requirements https://developers.google.com/search/docs/essentials/technical | robots.txt https://developers.google.com/search/docs/crawling-indexing/robots/intro | noindex https://developers.google.com/search/docs/crawling-indexing/block-indexing
- Duplicate addresses https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls | Redirects https://developers.google.com/search/docs/crawling-indexing/301-redirects | URL structure https://developers.google.com/search/docs/crawling-indexing/url-structure
- Mobile https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing | JavaScript https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics | Numbered pages https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading | Filter pages https://developers.google.com/crawling/docs/faceted-navigation
- Sitemaps https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap | Cloudflare's AI crawler settings https://developers.cloudflare.com/bots/additional-configurations/block-ai-bots/

Adapted from seo-coach and claude-seo (MIT). See `CREDITS.en.md`.
