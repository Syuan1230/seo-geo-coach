# The basics, and the things people say

Read this when the user asks “I heard that… is it true?”, “What does SEO actually do?” or “Will Google punish this?”. Answer one question at a time, then go back to the work in hand. Don't turn it into a tour of every myth. Checked against Google's documentation on December 24, 2026.

## Three questions first

Keep the order. If one fails, work on the later ones won't show.

| Question | How to check | If it fails, start here |
|---|---|---|
| 1. Can Google see this page? | URL Inspection in Search Console, or run `page <URL>` | Fix pages that don't open, are blocked or are set not to be indexed. Then link to the page from the home page |
| 2. Can Google tell what it is about? | Read only the title, main heading and first three sentences. Can you say what it sells and to whom? | Rewrite the title and opening. Turn words inside pictures into real text |
| 3. Would the searcher call it a good answer? | Search the term and put the top three next to yours | Add facts only you have: sizes, price range, real jobs, limits |

Passing 1 and 2 only makes a page eligible. Most of the difference lies in 3. Google also says it doesn't guarantee it will index or show a page, even if you follow every rule.

## Things people say

### Content

| Claim | In fact | So |
|---|---|---|
| Keywords should make up 3% of the text | There is no such standard. Forced repetition breaks the spam policies | If it sounds natural read aloud, it's fine |
| Articles need at least 1,500 words | Length on its own doesn't affect ranking | Stop when the question is answered |
| Posting every day helps rankings | Frequency isn't what is ranked. Mass-producing pages of little value breaks the rules | One article a month with first-hand facts beats twenty anyone could write |
| Changing the date counts as an update | Google lists changing the date without changing the content as a warning sign | Change the date only when there is new information, and say what changed |
| Deleting old articles makes a site look fresh | Google says plainly that it doesn't | Update first, then consider merging, and delete last |
| Google punishes AI writing | It looks at whether the page is useful and whether someone checked it, not at the tool | People supply the facts and check them before publishing |
| Duplicate content is penalized | Repeating yourself on your own site isn't penalized; Google picks one page to show. Copying others at scale is a problem | Let one page own each topic |

### Settings

| Claim | In fact | So |
|---|---|---|
| Fill in the meta keywords tag | Google doesn't use it | Leave it empty |
| A better description raises rankings | It doesn't, but it affects whether people click. Google may also replace it | Write it for people |
| URLs need keywords, and a country domain beats .com | The effect is tiny. A country domain mainly tells Google which country you serve | Don't change a domain you already use for this |
| One H1 per page, never skip a level | Makes no difference to Google's ranking. It does to people using screen readers | Tidy it at the next redesign, not first |
| Submitting a sitemap gets pages indexed | It only tells Google which URLs exist | Submit it once, then make the pages worth indexing |
| Structured data raises rankings | It makes a page eligible for special displays. It adds no points | Add it after the content is done |
| PageSpeed must be 100 | Google says chasing a perfect score just for SEO may not be the best use of your time. Speed is considered, but relevance matters more | If it doesn't feel slow on a phone, do something else first |
| E-E-A-T is a score | It is a way of thinking about whether content can be trusted, and trust matters most | Say who wrote it, how they know and how to reach them |

### Reputation and money

| Claim | In fact | So |
|---|---|---|
| The more backlinks the better | Buying and selling links breaks the rules, and Google mostly ignores links sprayed around | First make a page worth linking to; see `modules/audit/links.en.md` |
| Raise your DA or DR | Outside tools invented those scores. Google has no such number | Watch non-brand clicks in Search Console |
| Likes and shares raise rankings | Google has repeatedly said it doesn't use them | Social media helps people learn your name and search for it later |
| Buying Google Ads improves organic rankings | There is no connection. Google doesn't take money to rank a page higher | Look at the two results separately |
| AI needs its own version of the content | Google says you don't need llms.txt, chopped-up articles or special markup | Make the one page good; see `modules/geo/guide.en.md` |

## What beginners ask

**How long until it works?** Some changes take effect within hours, others take months. Google suggests waiting a few weeks before judging. For each kind of change, see the end of `search-console.en.md`.

**What position am I in?** Searching yourself isn't reliable, because place, device and language all matter. Use average position in Search Console and watch the trend.

**How many articles a week?** There is no standard. Finish the product or service pages first, then write articles as fast as you can gather first-hand material.

**How does a service page differ from an article?** A service page is for people ready to buy (“pottery class Leeds price”). An article is for people still finding out (“what to bring to your first pottery class”). Do the service page first.

**Can I translate an article from abroad?** Translating it word for word is copying, and it adds nothing. Quote a figure or two with the source and write the rest from your own experience.

**I can't find my own company name.** Common with new sites. Check that the home page title has the full company name and that the page is indexed, then link to the site from your Google Business Profile and social pages. If the name is an everyday word, it takes longer. Try searching it with your city.

**The results are all big sites. Do I have a chance?** Short, broad terms are hard. Narrow it to something you know better than they do: a place, a type of customer, a material, a use or a situation. Forum posts in the results often mean nobody has answered it well yet.

**Website or Google Business Profile first?** If customers come to you, do the profile first; it takes a day or two. Otherwise start with the website.

**Is Instagram or Facebook alone enough?** You can start with a Business Profile and the text on your social pages. See “No website yet” in `core/situations.en.md`.

**Do I need to buy an SEO tool?** Not at first. Search Console, real searches and this toolkit will last you a while. Consider buying when you hit the limits of the free versions every week.

**I installed an SEO plugin. Am I done?** A plugin only gives you a box for the title. A green light doesn't mean the page will rank.

## Practices that cause trouble

These break Google's spam policies. In mild cases the page simply gets nowhere. In serious ones the whole site disappears from search, and **the site's owner carries the consequences, not whoever did the work**. The same rules cover attempts to manipulate Google's AI answers.

| Practice | How it is sold to you | How to check |
|---|---|---|
| Buying, selling or swapping links | “50 high-authority backlinks a month” | Ask for the URLs and ask “Why would this site link to us?” You can buy exposure, but the link needs `rel="sponsored"` or `nofollow` |
| Doorway pages: dozens that differ only by place name | “A page for every town” | Compare two. Apart from the place, do the address, examples and directions differ? |
| Large amounts of low-value content | “300 articles a month, fully automatic” | Pick one and look for a sentence no other site has |
| Hidden text, or showing Google something different | “Our own technique, we can't explain it” | Use “Test live URL” in URL Inspection and compare what Google sees with what you see. Accordions and tabs are fine |
| Borrowing a big site's name, or buying an abandoned domain | “Placed on a news site, page one guaranteed”, “An aged domain with authority” | Does the content have anything to do with what that site was about? |
| Keyword stuffing | A row of city names in the footer | Read it aloud. If you can't, delete it |
| Stopping visitors from using the back button | An ad or plugin may add it without telling you | Open the page from search results on a phone and press back |
| Fake reviews, authors or certificates | “Let's start with 50 five-star reviews” | Can you name the person behind every review and title? |

**Have we already been punished?** Look at Security & Manual Actions in Search Console. If it is empty, there is no manual penalty and the drop has another cause; see `core/situations.en.md`. If someone broke the rules in the past, stop and clean it up. There's no need to panic.

## Is someone trying to harm us?

**Lots of links from strange sites:** almost never aimed at you. Those sites link to millions of domains automatically, hoping you will visit and buy their service. Google says most sites don't need to do anything.

- Consider the disavow tool only if you have a manual action for unnatural links, or bought many links in the past. Google warns that using it wrongly can hurt you.
- The tool doesn't support domain properties. Upload the file under a URL-prefix property.

**A page vanished from Google but the site works:** check settings and indexing first. If those are fine, someone may have filed a copyright complaint. Google works from the paperwork and can't always tell who the author is, so some people use this against competitors.

1. Read your messages in Search Console, then search for your domain at https://lumendatabase.org.
2. If the content really is yours, file a counter-notice following Google's instructions. It has legal effect, so ask a lawyer if you aren't sure. Expect days to weeks.
3. Keep drafts, original photo files and publication dates as a habit. Save important pages at https://web.archive.org.

**A competitor copied my article:** see “Someone copied your content” in `core/situations.en.md`. **A sudden wave of one-star reviews:** for replying and reporting, see “Asking for reviews” in `modules/audit/local.en.md`.

## Judging a new claim

1. Does Google, or the tool concerned, say so in its own documentation? When was that written?
2. Would customers find the page better, or would only a search engine notice?
3. Does the person saying it happen to sell it?
4. If there is data: how many sites, over how long, compared with what? “We did A and it went up” isn't “It went up because of A”.

If you can't answer any of the four, leave it for now. If you want to try it anyway, use one page, record it with `change`, and look at the result after 30 days.

## Exercises

The answers are for the coach. Let the user go first.

1. **A competitor says “We post three AI articles a day and traffic tripled.” Follow them?** Ask which searches grew and whether inquiries did. Mass production risks breaking the rules, and the growth is often in terms that have nothing to do with the business.
2. **A plugin scores the page 58 and wants the keyword five times. Do it?** No. Check whether the title, the opening and the customer's questions are covered.
3. **A new page has been live for three days and doesn't show up. What do you check first?** URL Inspection for indexing, whether it is set to noindex, and whether another page links to it. Three days is still normal.
4. **A quote says “200 backlinks, DR 40 or higher”. What one thing do you ask?** “Could you show me ten link URLs from your last client?” Then see whether those pages look made for people.
5. **The site already has 30 pages that differ only by town. Now what?** Keep the few where you really work and can write something different. Merge the rest into one service-area page and redirect the old addresses to it.

## Official pages

- How Search works https://developers.google.com/search/docs/fundamentals/how-search-works, starter guide https://developers.google.com/search/docs/fundamentals/seo-starter-guide
- Helpful content https://developers.google.com/search/docs/fundamentals/creating-helpful-content, page experience https://developers.google.com/search/docs/appearance/page-experience
- Spam policies https://developers.google.com/search/docs/essentials/spam-policies, AI search https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- Disavow links https://support.google.com/webmasters/answer/2648487, copyright removals https://support.google.com/transparencyreport/answer/7347743

Adapted from seo-coach (MIT). See `CREDITS.en.md`.
