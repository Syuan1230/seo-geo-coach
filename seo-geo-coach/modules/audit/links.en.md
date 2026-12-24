# Links: connecting your own pages and earning links from others

Read this for lesson 7, when you want a page to be easier to find, when a vendor offers to sell you backlinks, or when strange websites suddenly link to you. Checked against Google's documentation on 2026-12-24.

## Two kinds of links

- **Internal links** go from one of your pages to another. You can add them today for free, and they are the ones people forget.
- **External links** come from other websites. They depend on other people's goodwill. You can't control them, and you shouldn't buy them.

Get the internal links right first.

## Internal links: one page at a time

1. Choose **one page** you most want customers to see, usually a main product, service or category page.
2. Run `python tools/seo.py links <address of that page>`. It lists the pages that already link there, and the pages that mention the topic but don't.
3. Pick two or three where a link really helps the reader. If you can't say why someone would want to click at that point, leave it out.
4. Rewrite the sentence so people know what they'll see.
5. Once it's live, open the page and click the link to make sure it works.

**Example**

> Before: We have many kinds of mugs.
> After: If you need one for the dishwasher, look at our [high-fired mugs]. The others should be washed by hand.

## How to write link text

| Poor | Good | Why |
|---|---|---|
| Click here, More info | Air conditioner cleaning prices | It makes sense on its own |
| best cheap AC cleaning Austin | Areas we cover in Austin and how to book | No stuffed keywords |
| A whole paragraph as the link | Two to six key words | Easier to see and tap |
| `https://example.com/p?id=12` | How often to service a wall-mounted unit | Nobody can read an address |

You don't have to vary the wording on purpose. Natural is fine. When an image is a link, its alt text is the link text.

## Clear paths through the site

- Home page → category → product or article. Important pages should be within three clicks of the home page. Three clicks is an easy way to check, not a Google rule.
- Keep the menu to the five to seven most important entries. Twenty choices are no choice.
- **Pages nothing links to** are hard for Google to find and impossible for visitors to reach. `pick 7` lists pages with few links.
- If you have several articles on one topic, make an overview page and link them to each other.
- Every page should offer a next step: see the product, see prices, book or ask for a quote.
- There is no standard number of links per page. Add those that help the reader.

## Technical points

- Use ordinary links (`<a href="…">`). Google may not be able to follow buttons made with code.
- Link straight to the final address, not through a redirect. `audit` finds links that lead to broken pages.
- Linking to other websites does no harm. When you quote a source, link to the original. Readers trust you more.
- **Links you were paid for** in money or gifts need `rel="sponsored"`. Links in visitors' comments need `rel="ugc"`. Most blog platforms already do this for comments.

## How much external links matter

Google uses links to discover pages and as one of several ways to judge importance. But:

- One mention from a website people in your field really read is worth more than a hundred from sites nobody reads.
- DA and DR are scores made up by tool companies. **Google doesn't use them,** and they are easy to inflate.
- Many small shops and companies find customers without any link building. Get your content, internal links and Business Profile right first.

## Honest sources, easiest first

| Order | How |
|---|---|
| 1. Fix the links you already have | Open the “Links” report in Search Console and see which pages others link to. Add a 301 for any that no longer open. Nothing else gives you this much for so little work |
| 2. Mentions without a link | Search `"your company name" -site:yourdomain` and ask for a link |
| 3. People you already know | Supplier dealer lists, authorized shops, trade association members, partner shops, client case studies |
| 4. Events you took part in | Exhibitor lists, award lists, pages for talks and markets |
| 5. Local | Local news, community groups, school partnerships, tourism sites |
| 6. Something worth quoting | Things only you have: a year of price data, a size chart, a free template, real test results |
| 7. Expert opinion | Give an interview, or write one useful article for a trade publication and say who you are |

You can give a product to a blogger to try. Ask them to say it was a gift and to mark the link as `sponsored`.

**A letter asking for a link** (fictional example)

> Subject: Thank you for including Good Day Bread, and a small favor
> Hello, I run Good Day Bread. Thank you for mentioning us in your guide to breakfast in Portland. There isn't a link in the article, so readers may not find our current hours. If it's easy to do, could you link our name to https://example.com/ ? We're open Tuesday to Saturday. The article says Sunday, but we now close that day. Thank you.

Start with something useful to them, such as an updated detail. Don't open with SEO. Send one letter, and let it go if there's no reply.

## Don't buy or trade links

| What the vendor says | What it is |
|---|---|
| “200 links a month from DR 40+ sites” | Buying links in bulk, which breaks Google's rules |
| “We have our own network of blogs” | Fake sites that exist only to hold links |
| “50 guest posts with your keyword as the anchor” | Mass posting with engineered link text also counts |
| “Listing in 300 directories” | Nobody reads them, and most are simply ignored |
| “Link exchange with partner sites” | Large-scale swapping for ranking breaks the rules. Real partners introducing each other is fine |

Usually Google ignores such links and the money is wasted. In serious cases you get a manual action, and the responsibility falls on your website, not the vendor.

**Already bought some?** Stop first. Ask the vendor for the full list and have the links removed. If Search Console shows a manual action, follow the instructions in the notice.

## Strange websites are linking to me

They are mostly junk sites created by programs. Everyone has them and Google ignores them. **You can look and move on.**

- Ignore emails that say “your site has toxic links, pay us to clean them”.
- Use Google's disavow tool only when both are true: you have a large number of artificial spam links, and they have caused or are likely to cause a manual action. Used wrongly, it can hurt your site.
- If Google notifies you of a copyright complaint about content you wrote yourself, object through the link in the notice and attach your drafts, publishing dates and original photo files. This is why it's worth keeping drafts of important content.

## Check every three months

Open the “Links” report in Search Console and keep an export so you can compare next time. Look at three things: whether the most-linked pages are your important ones, whether any new real website mentions you, and whether every linked page still opens.

## Exercises

The answers are for the coach. Let the user try first.

1. **An article ends with “To learn more, click here”. How would you change it?** Say what they will see, for example “See prices and stock for all three sizes”.
2. **A vendor quotes $300 a month for 30 guaranteed DR 50 links.** Don't buy. Ask to see the links from their last client and check whether real people read those pages.
3. **The tool shows 500 new Russian websites linking to you.** Check for a manual action and a change in traffic. If there's neither, do nothing.
4. **Your link on the trade association's member list doesn't open.** Ask them to update it, and add a 301 from the old address on your own site.

## Official documentation

- How to write links https://developers.google.com/search/docs/crawling-indexing/links-crawlable | Marking paid and user links https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links
- Link spam https://developers.google.com/search/docs/essentials/spam-policies#link-spam | Disavow https://support.google.com/webmasters/answer/2648487 | Links report https://support.google.com/webmasters/answer/9049606

Adapted from seo-coach and claude-blog (MIT). See `CREDITS.en.md`.
