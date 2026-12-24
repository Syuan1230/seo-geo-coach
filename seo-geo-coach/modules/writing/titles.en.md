# Titles, descriptions and headings

Read this for lesson 4, when changing a title, or when the user asks “How do I write a title?” or “Why did Google change my title?”. Checked against Google's documentation on December 24, 2026. The companies in the examples are made up.

## A good title answers three questions

1. **What is this page?** Use the customer's word and put it first.
2. **For whom, where, or in what situation?** Pick the one or two that set it apart.
3. **Why click this one?** Add one concrete fact: price, quantity, time, size or year.

Formula: `[what it is] + [for whom or where] + [one concrete fact] | [brand]`

When teaching, let the user write it and give one suggestion at a time. Only when time is short should you hand over two versions to choose from.

## Before and after

| Page | Before | After | What changed |
|---|---|---|---|
| Home | Home | Little Island Pottery: Wheel Classes in Bristol | Nobody searches “home”. Give the name, place and what you do |
| Local service | Services - CoolAir | Air Conditioner Cleaning in Leeds from £60, This Week | Place, service and price are what people search |
| Category | HOT!! BEST DEALS bottles!! | Stainless Steel Bottles: 350 ml to 1 Liter, How to Choose | Shouting puts people off and says nothing |
| Product | A-203 | Glass Lunch Box 800 ml, Microwave Safe, Divided \| A-203 | Say what it is first. The model number at the end helps returning customers |
| Manufacturing | OEM/ODM Service | Custom Steel Bottles: 500 Piece Minimum, Food Contact Test Reports | Buyers look for the minimum and the proof first |
| Service | Professional bookkeeping you can trust | Bookkeeping for Small Companies in Manchester: Monthly Fees Explained | Anyone can write “professional” and “trust” |
| Article | The Ultimate Guide to Storing Bread | How to Store Sourdough: 2 Days Out, 3 Months Frozen | Part of the answer is in the title |
| Comparison | A vs B | Clear Aligners vs Braces: Time, Cost and Visits | Says what is being compared |
| About | About us | About Good Day Bread, a Neighborhood Bakery in Portland | People searching the name want to know they've found the right one |

Replace the figures with the user's own, and make sure the page shows them. A title that says £60 above a page that says £80 is worse than no price.

## When to add these

| Element | Good for | Not for |
|---|---|---|
| Numbers | A real count of steps, sizes or money | Padding it out to “7 secrets” |
| A question | When customers ask it that way and the first paragraph answers it | Teasing without answering |
| A year | Prices, rules and comparisons that change yearly | Changing the year without the content. An old year is also a reason Google rewrites titles |
| Brackets | Saying what is included: “(with size chart)” | “(Must read)”, “(Ultimate)” |
| A place | When people come to you, or you only serve that area | Five cities in one title |
| Best, first, only | Almost never. You need third-party data, a period and a scope | See `core/claims.en.md` |

Claims such as “titles with numbers get more clicks” mostly come from third-party studies of English-language sites, and the same reports find little difference for questions. Treat them as ideas to try and test them in your own Search Console.

## Length

Google sets no limit. It cuts titles to fit the screen, usually at around 60 characters, so put what matters in the first 40. If only the brand is cut off, fine. If the price or the use disappears, reorder it.

## Descriptions

Descriptions don't affect ranking, but they do affect clicks. When a sentence on the page fits a search better, Google shows that instead.

Pattern: `[what this page solves] + [two or three concrete facts] + [next step]`

| Before | After |
|---|---|
| Founded in 1996, we are committed to integrity and offer the highest quality service. Contact us today. | Leaking, smelly or not cooling? Check these three things first. Home cleaning in Leeds and Bradford from £60 a unit. Send a photo for a quote. |
| Handmade mugs, the perfect choice for quality living. | Wheel-thrown mug, about 250 ml. Dishwasher safe, not for microwaves. Glazes vary slightly. Posted from Bristol within 7 days. |

- Start with the home page and the ten pages that bring in business. The rest can wait.
- Make each one different. If you can't, leave it empty and let Google choose.
- Don't use a list of keywords. Google says those are less likely to be shown.

## Main heading and subheadings

- The main heading (H1) is the most prominent line on the page. It says the same thing as the title and can be fuller. Google uses it when deciding what to show in results, so avoid “Welcome” or a picture on its own.
- Write subheadings the way customers ask: “How often should I clean it?” beats “Cleaning frequency”. “Features” and “Our advantages” say nothing.
- Someone reading only the subheadings should get the main points in order. Ask the user to read them aloud. If they sound like a conversation, they work.
- If you want bigger text, change the style. Don't use heading levels for size.

## Google changed my title

It is common and it isn't a penalty. A third-party study from early 2025 found about three quarters of titles changed in some way, most often by dropping the brand name. Look at whether the new version is worse. If not, leave it.

| Reason | What to do |
|---|---|
| Empty titles: “Home”, “Products”, “\| Company” | Say what the page is |
| Title and content are about different things | Make the title, main heading and opening agree |
| Many pages differ by a word or two | Add the real difference, such as size, place or audience |
| Stuffed with keywords | Keep one main phrase |
| An out-of-date year | Update the content and then the year, or remove it |
| Different language from the page | Write the title in the page's language |
| Something else is the largest text on the page | Fix the layout so the main heading stands out |

Google needs to visit again, which takes days to three weeks. If it is urgent, request indexing once in URL Inspection.

## The site name in search results

The small line above the title is the site name, not the title. If it shows your domain or the wrong name:

1. Use the same name in the home page title, main heading and footer.
2. Ask the web team to add `WebSite` structured data to the **home page** with `name`, `alternateName` (a short form) and `url`. Many platforms and plugins add it already, so check for duplicates first.
3. Request indexing again and allow days to weeks. Each domain has one site name; folders can't have their own.

## Changing many pages at once

With hundreds of products a fixed pattern beats writing each by hand, as long as every part comes from real data:

`[product type] [material or use] [capacity or size] | [brand] [model]`

- Try ten pages and check that empty fields don't leave “| |” behind.
- Still write the ten best sellers by hand.
- Export the old titles first.

## Did it work?

1. Choose a page at positions 3 to 15 with steady impressions and a low click-through rate. Below about a hundred impressions a month you can't tell.
2. **Change only the title and description this time.** Leave the content alone.
3. Once it is live, run `change <address> --what "title"`. It keeps the old title and lists the two periods to compare 30 days later.
4. Search a few days later to confirm that results show the new title. If it is still the old one after three weeks, see “Google changed my title” above.
5. Read CTR together with position. A higher position raises CTR by itself. If nothing improved, try another approach or accept that the content is the problem.

## Before you hand it over

- Would someone who has never heard of the company know what is on the page?
- Is every number and claim in the title also on the page?
- Does another page on the site have the same title?
- Would it still be true with a competitor's name in it? Then make it more specific.

## Exercises

The answers are for the coach. Let the user go first.

1. **“Professional, dedicated, honest builders | Oak Tree Homes”. What needs changing?** No place, no type of work, no idea of price. For example, “Victorian House Renovation in Hackney: Costs and Timescales”.
2. **“The Latest 2024 Tax Guide”. What now?** Change the year only after updating the content. If there's no time, remove “Latest 2024” and state at the top which tax year it covers.
3. **One mug, six colors, six pages with the same title. What do you do?** If people search for the colors, put each color in its title. If not, combine them into one page with a color choice.
4. **Two weeks after the change, CTR went from 2.1% to 2.4%. Success?** Can't say yet. Check the number of impressions and whether the position moved, and wait for the full 28 days.

## Official pages

Title links https://developers.google.com/search/docs/appearance/title-link, snippets https://developers.google.com/search/docs/appearance/snippet, site names https://developers.google.com/search/docs/appearance/site-names
Third-party data: title rewrites https://searchengineland.com/google-changed-76-of-title-tags-in-q1-2025-heres-what-that-means-454847, click-through rates https://backlinko.com/google-ctr-stats

Adapted from seo-coach (MIT). See `CREDITS.en.md`.
