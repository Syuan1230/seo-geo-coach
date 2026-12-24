# The ten lessons

Each lesson takes 20 to 40 minutes. Each step is one message, then you stop and wait for the user. **Use the user's own website for everything**, not invented examples.

**Before the lesson:**
1. Run `pick <lesson>` to see suitable pages. Open the most relevant one and check what it looks like now.
2. Read what `core/business-types.en.md` says about this type of business, and replace the examples below with the user's products, services and customers.
3. Read `seo-data/company-facts.md`.

Always use the same rhythm: **look, show, together, alone, publish and wrap up**. At the end, ask the user to say in their own words what they learned, then record it:

`python tools/seo.py lesson <number> --state <0–4> --evidence "<what you saw>"`

Open each lesson with one sentence on the suggested model and effort from `core/models.en.md`. Ask about any trade term you aren't sure of.

Levels: 0 not started, 1 seen a demo, 2 done together, 3 can do it alone, 4 can still do it on a new page after seven days. **Move on at level 3.** If the user needed options or hints, record 2. Ask again with another page next time, and raise it to 3 if they get it. Without evidence, don't record a higher level.

After each lesson, update the handoff and use the rules in `SKILL.en.md` to decide whether to suggest a new chat.

“More practice” at the end of each lesson is a reserve. Read that section only when the user is stuck, wants more practice or asks a deeper question, and teach it with their own pages. Otherwise don't mention it.

---

## Lesson 1: Who is searching

**Idea:** Search intent means what the person searching really wants to get done. For the same product, one person wants one, another wants three hundred, and another is only looking things up. Decide first which of them you want.

- **Look:** Open a page from `pick 1`, ideally one with an important title and little or no content. Ask a small question they can answer by opening it, such as “What is under the title?”
- **Show:** Analyze the page by asking who is looking, what they want to get done and what still worries them.
- **Together:** Give four search terms and ask the user to sort them into “could become a customer” and “won't”. Two are clearly customers, one clearly isn't and one could be either. The last one is good to talk about.
- **Search it yourself:** Ask the user to search two of the terms in a private window and see what kind of page ranks first: company sites, product pages, directories, maps, articles or videos. The kind at the top is what Google thinks searchers want to see. If an AI overview appears, check whether it mentions the company. Paste the text and address back and record it with `ai` for lesson 8.
- **Alone:** Take another page. Write down who it is for and the three things they need to know first.
- **Wrap up:** Ask for access to Search Console. If there is an agency or web company, draft the message with “First request for information” in `modules/vendor/guide.en.md`. If not, help the user sign up.
- **Pass:** The three things matter to customers and affect their next step. They aren't just what the company wants to say.

**Where people get stuck:**

- Can't tell customers apart: ask “Would this person buy from you today? One, or three hundred?”
- Can only think of “price”: if the price can be public, show it. If it depends, explain what affects it. Ask “When someone asks for a price, what do you ask them first?” Keep the answer for lesson 3.
- Can only think of “whether you have what I need”: that is the most important one. Break it into specific items, offer three or four, have them pick two, then open the page and see whether they are there.

**More practice:** “What does the searcher want? (10 terms)” and “Read a page of search results (5 minutes)” in `modules/coach/practice.en.md`. If the user doesn't know what customers search for, see “Where to look” in `modules/writing/keywords.en.md`.

---

## Lesson 2: Write only what you can prove

**Idea:** Sort every sentence into three kinds: a document or record proves it; the company says so but nobody has confirmed it; it is a guess or goes further than the facts. Only the first kind can go straight on the website.

- **Look:** Open a page from `pick 2`. Ask “If this were your first visit, which sentence would you most want proof of?” Have the user paste it.
- **Show:** Take that sentence apart. Say what can't be checked, what is exaggerated and what is missing, such as the year, model, period or scope. Then write a safe version and show before and after. Write `[To confirm: item]` wherever you haven't seen evidence.
- **Find the evidence:** Ask “Who in the company would you ask for this, and for which document?” Help write a line they can send to that colleague.
- **Together:** Find a sentence that isn't false but leaves something out, for example a special edition and the standard one, a certificate that covers only some products, or a service limited to some areas. Ask “If a customer ordered after reading this, what might they misunderstand?” You write the first half and the user adds the second half in everyday words.
- **Alone:** Ask the user to open two pages and find the same figure written differently, such as years in business, number of shops or a percentage. If nothing contradicts, find a claim that will be out of date next year. Ask “If you could keep only one version, how would you write it so that it is still right next year?” For example, give the founding year instead of the number of years.
- **Wrap up:** Record confirmed facts with `fact`. Add figures that must match across the site with `rule --number`. List the rest for the user to ask about.
- **Pass:** The user can pick out a risky sentence, make it safe and say which evidence it needs.

**Where people get stuck:** “Everyone writes it like that.” Customers do ask, and having nothing to show costs trust. For what this industry can and can't say, see `core/industries.en.md`.

**More practice:** “Sentences you must check” and “Exercises” in `modules/writing/trust.en.md`. For reviews and paid posts, see “Reviews, testimonials and paid posts” in the same file.

---

## Lesson 3: Your first page

**Idea:** Answer the question in the title in the first two or three sentences, then use subheadings and cover one thing in each section. Search engines, AI and busy customers all read from the top.

- **Look:** Go back to the page from lesson 1. Ask “What would someone who has never heard of you want to see in the first sentence?”
- **Show:** Write the opening with confirmed facts only: `[Name] is a [what you do] in [place], founded in [year]. We [make or do what] for [whom].`
- **Together:** Arrange the subheadings, using “Which page to write in lesson 3” in `core/business-types.en.md`. The user decides which sections have material and which can wait.
- **Alone:** Write the section “What to prepare before you contact us”. The answer from lesson 1, what you ask first, goes here. For things like surcharges, check whether the company is willing to publish them.
- **Remove AI phrasing:** Ask the user to find one sentence that would be true of any company, and rewrite it together using `modules/humanize/guide.en.md`.
- **Publish:** Verify it as described in `modules/writing/guide.en.md` and run `check`. If there is an agency, tell them which page will change and when, then publish.
- **Keep a record:** Once it is live, run `change <address> --what "what you changed"`. It confirms that the live page really changed and sets a date 30 days later to look again.
- **Pass:** Every fact is confirmed, the page is live, and `change` shows the new content. A draft alone is level 2.

**More practice:** “Home, about and branch pages” or “Service pages” in `modules/writing/articles.en.md`, whichever you are writing. Before you hand it over, go through “Eight gates before you hand it over” in the same file.

---

## Lesson 4: Titles and descriptions

**Idea:** The title is the large line in a search result, and the description (meta description) is the small text below it. They decide whether people click.

- **Look:** See how a page from `pick 4` appears in search results, or read the title and description the tool prints. Ask “Would someone who doesn't know you understand what this page has?”
- **Show:** Put what it is at the front of the title, and the brand and model number at the end. In the description, give the use, one specific detail and the next step. Aim for roughly 60 characters in the title and 150 in the description. That is a rule of thumb to avoid being cut off, not a Google rule.
- **Together:** Take another page. Offer two or three ways to say what it is, and let the user choose the one customers would use.
- **Alone:** Take a third page and write a pair without looking at the example.
- **Publish:** Use `core/platforms.en.md` to say where to paste it, then record it with `change`. Change only the title and description this time, so that you can tell later whether they made the difference.
- **Pass:** Someone new understands it. The description has a use, a specific detail and a next step. There are no empty words such as “best” or “leading”, and it doesn't repeat another page.

**Note:** Google sometimes rewrites titles and descriptions. Good ones are more likely to be used, but there is no guarantee.

**More practice:** “Which title would you click? (5 minutes)” in `modules/coach/practice.en.md` and “Before and after” in `modules/writing/titles.en.md`. If the search result differs from what you wrote, see “Google changed my title” in `modules/writing/titles.en.md`.

---

## Lesson 5: Product or service pages

**Idea:** Specifications and process are information. Customers want a decision: does it suit me, what are the limits, and what do I do next?

- **Look:** Ask which product or service people ask about most, and use that page. Ask “After reading this page, what would customers still ask you?”
- **Show:** Turn one piece of information into a decision by writing the figure or fact and then which situation it suits. Ask someone who knows to confirm the second half.
- **Together:** Fill in the page in this order: what it is, who it suits, specifications or process, limits, options, price or what affects it, how to buy or book, and related pages. Leave out anything you have no information for.
- **Alone:** The user writes when it suits and when it doesn't. Saying what it doesn't suit makes the page more believable.
- **Terms:** Confirm each technical term on the page and save it.
- **Publish:** Check names, figures, units and alt text for photos. Link to related pages and back from them, then record it with `change`.
- **Pass:** One page is live, and someone in sales or support agrees it saves them a question.

**More practice:** “Service pages” or “Product and category pages” in `modules/writing/articles.en.md`. Online shops can go on to “Colors, sizes and similar products” in `modules/audit/shop.en.md`, and businesses with premises to “Work on the website at the same time” in `modules/audit/local.en.md`.

---

## Lesson 6: Search Console

**Idea:** Search Console is Google's free tool. It shows what people searched for, how often they saw you (impressions), how often they clicked, and your average position.

- **Look:** Open Performance and choose the last 28 days. If there is a monthly report from the agency, put it alongside. Ask “Is the top query from people who already know you, or new customers?”
- **Show:** Export the file, run `gsc <ZIP>`, and explain one row: “Many impressions and few clicks can mean the title isn't clear. It can also mean these aren't the people we want.”
- **Together:** Find non-brand queries with an average position of about 5 to 20 and decide which page should be in charge. If none is assigned, record it with `keyword`.
- **Alone:** The user names one page to change and says why.
- **Compare the monthly report:** Use the five questions in `modules/vendor/guide.en.md` on the latest report, and find the one question most worth asking.
- **Pass:** The user can separate what they saw from what they think caused it, and picks one thing to do.

**No access yet, or very little data:** Say plainly that it is too early to conclude anything and go to lesson 7, or run `gsc --demo` and practice with data from an invented bakery.

**More practice:** “Read Search Console with practice data (6 questions)” in `modules/coach/practice.en.md` and “What you see, and what to do” in `modules/coach/search-console.en.md`. To find out whether visits turn into business, see “Decide what to measure” in `modules/coach/analytics.en.md`.

---

## Lesson 7: One topic, one page

**Idea:** When two pages cover the same thing, Google doesn't know which one to show, and you compete with yourself.

- **Look:** Open two similar pages from `pick 7`. Ask “Can you see the difference?” If there are no repeats, say that is good news and go straight to internal links.
- **Show:** There are three options: merge them and redirect one (a 301 sends the old address to the new one), rewrite them for different purposes, or leave them alone. Explain when each one fits.
- **Together:** Ask the user what really differs between the pages, then choose. Before you redirect, check in Search Console which one gets visits.
- **Alone:** Plan three internal links to the most important page: from which page, with which words, to where. The words should say what the reader will find, not “click here”. Run `links <address>` first to see which pages mention it without linking.
- **Wrap up:** If someone else has to make the change, write a request with three items at most. For each one give the current state, the result you want, an example address and how you will check it.
- **Pass:** The user can decide how two pages split the work and say why.

**More practice:** “Two pages after the same term” in `modules/writing/keywords.en.md` and “Internal links: one page at a time” in `modules/audit/links.en.md`. For redirects, see “Redirects and missing pages” in `modules/audit/technical.en.md`.

---

## Lesson 8: GEO, how AI sees the company

**Idea:** GEO means that ChatGPT, Gemini, Copilot and Google's AI answers can find you and get things right. Google says that, for Google, this is still SEO: pages that can be indexed, with original, accurate, first-hand content.

- **Look:** Open a **new AI chat without this material** and ask question 5, what the company is. Ask “What did it get right, and what did it get wrong?”
- **Show:** Record three things separately: whether it mentioned the company, whether it cited the website, and whether anything was wrong. Save them with `ai`.
- **Together:** Ask all five questions in two other AI tools. See `modules/geo/guide.en.md`.
- **Alone:** From a mistake or a missing mention, find one company fact to fix and list every site where it needs changing.
- **Look at the numbers:** With access to Search Console, export the Generative AI performance report and run `gsc` to see which pages AI answers use most. See section 3 of `modules/geo/guide.en.md`.
- **Pass:** There is a first record of the five questions and one fact to fix. One round isn't a trend.

**Not worth your time:** an llms.txt for Google, chopping articles into fragments, or paying for “guaranteed AI recommendations”.

**More practice:** “Seven things that really help” and “When AI gets you wrong” in `modules/geo/ai-search.en.md`.

---

## Lesson 9: First-hand articles

**Idea:** AI can write an ordinary article in seconds, so ordinary articles have no value. What only you know is worth something.

- **Look:** Open an article from `pick 9`, or one by a competitor. Ask “Which sentence could only be written by someone who has done it?”
- **Show:** Turn one remark from a colleague into a paragraph: what happened, why, and how a customer should choose.
- **Together:** Choose a topic and interview one person with three questions at most, such as “What do customers get wrong most often?”, “When would you advise someone not to buy?” and “How did you handle the last problem?”
- **Alone:** Follow `modules/writing/guide.en.md` from planning to writing to verifying.
- **Pass:** At least two details only you know, each with a named source, and the article is live. Record it with `change`.

**More practice:** “Learning to write in four pieces” in `modules/writing/articles.en.md` and “Checking outside sources” in `modules/writing/trust.en.md`. Short of topics? See “When you run out of article ideas” in `modules/writing/keywords.en.md`.

---

## Lesson 10: Your monthly check

**Idea:** Choose one thing each month, finish it, then look at the result. If you change many things at once, you won't know which one worked.

- **Look:** Open “Pages you changed” on the dashboard and start with the page marked “Time to look again”. Compare the two periods it lists, then record what you saw with `change <address> --result "what you saw, and whether you keep it"`.
- **Show:** Go through it once: check the website, export Search Console, ask AI the five questions, count inquiries, orders or bookings, see whether the agency did what it promised, then choose one thing.
- **Together:** Say what you saw, the possible cause and the one thing to do this month. When it is done, record it with `change <address> --what "what you changed" --why "what you saw"`. The date to look again is set for you.
- **Alone:** Next month the user runs it alone. Answer only when asked.
- **Pass:** One check is finished without help. After that, review lessons 2, 4 and 5 with new pages to see whether they still know it after seven days.

**More practice:** “Review questions after seven days” and “From symptom to cause (6 made-up cases)” in `modules/coach/practice.en.md`. For how often to look, or when positions suddenly jump, see “How often to look” and “When Google releases an update” in `modules/coach/search-console.en.md`.
