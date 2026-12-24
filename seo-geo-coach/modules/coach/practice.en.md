# Practice exercises

Use these when the user has no website yet, is waiting for access, wants one more go, needs to show they can do it on a different page, or is reviewing after seven days. The companies and figures are made up.

## How to set an exercise

- One at a time. Ask the user to **guess** first, then open it. Guessing first is what makes the answer stick.
- You demonstrate the first. The user does a second of the same kind. The third changes one condition: a phone instead of a computer, another town, another trade. Only a correct third answer without hints counts as doing it alone.
- Without a website, practise on a shop or company the user has been a customer of. Look only at public pages and search results, and don't judge the owner.
- Not knowing is normal. Offer two options. If that doesn't help, demonstrate it and say “The next one is yours.”

## Read a page of search results (5 minutes)

**Guess first:** for “air conditioner cleaning cost”, is page one mostly company websites, articles, forums or a map?

**Do it:** search in a private window and count down the page, naming each item.

| You see | It means |
|---|---|
| A map and three businesses at the top | People want somewhere nearby. Look after your Google Business Profile first |
| Several ads first | The term brings business, but organic results are pushed down |
| An AI Overview with the answer | Simple questions are already answered. Your page needs what the overview lacks: real prices, photos, limits |
| Almost all articles | People are still finding out. A service page will struggle |
| Almost all product or category pages | People are ready to buy. An article will struggle |
| Forum or social threads | People want real experience, or nobody has answered well yet |
| Videos near the top | This is quicker to watch than to read. Consider a short clip on your page |
| Ten big platforms | Go narrower: add a place, a customer type, a material or a situation |

**Wrap up:** ask the user to finish the sentence “People who search this want ____, so the right page to answer it is ____.”

## What does the searcher want? (10 terms)

Four common purposes: **finding out** (how, why, what is), **comparing** (best, vs, reviews, cost), **acting** (buy, book, near me, quote) and **going somewhere** (a company name, a login). One term can have two.

Ask for the purpose and the kind of page that should answer it. Check against these:

| Term | Suggested answer |
|---|---|
| what size dehumidifier do I need | Finding out. An article or a size chart, linking to products |
| best dehumidifier for small room | Comparing. A buying guide or comparison table |
| dehumidifier repair bristol | Acting. A service page plus a Business Profile |
| little island pottery | Going somewhere. The home page must show address and booking at once |
| couples pottery class london | Comparing, close to acting. A class page with price and times |
| can you cut mould off bread | Finding out. A short note will do; it won't bring orders |
| custom steel bottle minimum order | Acting. A manufacturing page with minimums and process |
| how much does an accountant cost | Comparing. A pricing page that explains what changes the price |
| apple | Can't tell. Fruit or phone? Don't target terms like this |
| camping tent | Mixed. Search it and see whether products or articles come first |

**Common mistake:** taking “cost” to mean “ready to buy”. Many people only want to know if it is expensive. Trust the real search results over the wording.

## Is this term worth it? (choose one of four)

Take one term the user has in mind. Ask in order and stop at the first match:

1. The searcher won't become a customer, or you can't answer reliably → **Skip it.** Write down why, so you don't debate it again next month.
2. A page already answers it → **Improve that page.** Don't start another.
3. No page yet, but there is demand, you have the facts, and you can say something others can't → **Create a page.**
4. It might work, but information is missing → **Park it.** Write “Look again when we have ____” and a date.

The user should name the choice and one thing seen in the results that supports it. If all they have is “I think so”, look again.

## Which title would you click? (5 minutes)

**Do it:** on one page of results, pick the title you'd most like to click and the one you'd least like to, and say why.

The good ones usually show **who it is for, what it solves and something concrete** (price, steps, place, year). The bad ones say “Welcome to our official website” or list keywords. The standard the user just applied is the one to use on their own title. For before-and-after examples see `modules/writing/titles.en.md`.

## Find customers' words in the search box (5 minutes)

1. Type a word from your trade into Google, add a space, don't press Enter, and copy five suggestions.
2. Add another word, such as “how”, “cost”, “best” or “near me”, and copy three for each.
3. Press Enter and read “People also ask” and the related searches at the bottom.
4. Circle three that **customers have really asked you**.

Suggestions are clues, not proof of demand. The ones that match real customer questions are worth the most.

## Look at a website for ten minutes

Pick a company the user has bought from, open its site on a phone and answer “yes”, “no” or “can't tell”:

1. Do you know within three seconds what it sells and where?
2. Can you find a price, or how the price is worked out?
3. Can you find the phone number, address and hours? Do they match Google Maps?
4. Which sentence would be just as true of any competitor?
5. Is there one fact only this company could give?
6. Search its name plus “reviews”. What do you see first?

Then ask: “How would your own website do on the same six?”

## Read an SEO ad or quote (5 minutes)

Ask the user to paste a real one with prices and personal details covered. Look for:

- **Can you see what will be done?** How many pages, which ones, who writes them?
- **What exactly is promised?** “Page one” means nothing without the search term. It's easy to rank first for something nobody searches.
- **Does anything break the rules?** Compare it with “Practices that cause trouble” in `principles.en.md`.
- **The one question to ask back.** The user writes it; you help shorten it.

## Read Search Console with practice data (6 questions)

Run `python tools/seo.py gsc --demo`. The data belongs to a made-up bakery called Good Day Bread.

| Question | Suggested answer |
|---|---|
| 1. Of 101 clicks, how many might be new customers? | The 21 non-brand clicks. The other 80 searched for the shop by name |
| 2. “best bakery springfield” has 960 impressions and 1 click. Is the title bad? | Can't say yet. At position 14.6 most people never reach it. First see what kind of page ranks above |
| 3. “can you freeze bread” has 540 impressions and no clicks. Write an article? | Would the searcher come and buy? AI Overviews usually answer this one. Low priority |
| 4. If you could work on only one term, which? | “sourdough bakery near me”. It is close to the top, the searcher is nearby, and it is exactly what the shop sells |
| 5. Clicks fell 32% but impressions only 4%. What do you suspect first? | People still see it but click less. Check whether the title changed or something new appeared above it |
| 6. Can you say “Google's update did it”? | No. First check what changed on the site that week, then compare the update dates |

## From symptom to cause (6 made-up cases)

Read out the symptom, ask “What would you check first?”, then tell the rest. The aim is the habit of checking before changing. Don't use the numbers as benchmarks.

1. **Fifty articles in a year, fewer than 100 visitors a month.** Check whether they are indexed and where they rank. All target huge terms like “weight loss”, and several cover the same thing. Fix: rewrite five for narrower questions and leave the rest. **Lesson: get one to work, then repeat it.**
2. **Traffic halved in two weeks and the boss says Google punished us.** Check the manual actions report and what changed on the site. A new theme had set every title to “Home”. Fix: restore the titles. **Lesson: look at your own changes first.**
3. **Live for three months and nowhere on Google.** Check URL Inspection. It says “Excluded by ‘noindex’ tag”, a setting left over from development. Fix: turn it off and request indexing. **Lesson: don't blame Google first.**
4. **A service page gets 3,000 impressions a month, 8 clicks, position 7.** Check how it looks in the results. The title is “Services | Company” while its neighbours show places and prices. Fix: put the service, the place and one concrete detail in the title. **Lesson: a good title in seventh may beat an empty one in fourth.**
5. **Traffic doubled but enquiries didn't move.** Check which page grew. It was a trivia article. Fix: decide whether those readers matter to the business; if not, stop writing more of the same. **Lesson: traffic isn't the goal.**
6. **Three months after changing URLs, traffic is still under half.** Run `moved` on the old addresses. They all go to the home page. Fix: redirect page by page. **Lesson: every old address should lead to the new page with the same content.**

## Review questions after seven days

Use a different page and give no hints. Record level 4 only if the answer reaches the last column. If it falls just short, keep level 3 and ask again next time.

| Lesson | Ask | Pass |
|---|---|---|
| 1 | Open a new page. In 30 seconds: who finds it, and what three things do they want to know first? | Names a specific person, and the three things affect whether they get in touch |
| 2 | Which sentence here most needs proof? Who would you ask, and for what? | Finds the risky sentence and names the document or the person |
| 3 | From the first three sentences alone, what does a stranger learn? What is missing? | Names the missing fact and adds a sentence on the spot |
| 4 | Without examples, write a title and description for this page | What it is comes first, there is a concrete detail, and no other page has the same |
| 5 | Turn one specification into a sentence that helps a customer decide | Has the number and “so it suits…” |
| 6 | What is the one thing worth doing from this month's data? Which number says so? | Separates seen from guessed, and gives the date to look again |
| 7 | Merge these two pages, split their jobs or leave them? | Judges by what the reader wants, not by matching words |
| 8 | What did AI get wrong this time? Where does it need fixing? | Finds the same mistake on your own pages and on outside sites |
| 9 | Who will you interview for the next article, and what will you ask? | The question gets at something only that person knows |
| 10 | Last month's change: continue, stop or wait? | Has the numbers from before the change, and the reason isn't a feeling |

Adapted from seo-coach (MIT). See `CREDITS.en.md`.
