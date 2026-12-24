# Do searchers become customers?

Read this when the user asks “Is SEO working?”, “Which page brings business?” or “How do I read GA4?”. Search Console covers what happens **before** someone reaches the site: what they searched for, whether they saw you, whether they clicked. GA4 covers what happens **after**: where they came from, which page they saw, whether they did what you wanted. Checked against Google's help pages on December 24, 2026.

## Decide what to measure

Ask one question: “When the website works, what does a customer do?” Choose one main action:

| Business | Main action | How to measure it without GA4 |
|---|---|---|
| b2b | Sends a request for a quote | Qualified inquiries in the inbox each month |
| shop | Completes an order | Orders in your shop's admin that came from organic search |
| local | Calls, books or asks for directions | Performance in Google Business Profile, plus asking new customers “How did you hear about us?” |
| service | Books a consultation | Consultations and how many became clients |
| content | Subscribes, downloads, comes back | New names on the mailing list |

**A small shop doesn't have to install GA4.** Asking every new customer and filling in this table once a month is often more accurate:

```
Month | Non-brand clicks (Search Console) | Inquiries or orders | How many said “I searched” | Sales value | What we changed this month
```

It is working when non-brand clicks go up **and** inquiries or orders go up. If only the first one rises, check whether the right people are coming and whether the page gives them a next step.

## Five things to do after installing it

1. Create it with the company's Google account and give suppliers only the access they need.
2. Paste the measurement ID (it starts with G-) into your website platform's settings. Most platforms have a field for it, so no code is needed. Don't install it through both the platform and a plugin, or every number doubles.
3. **Set Admin > Data settings > Data retention to 14 months.** The choice is 2 or 14. It only affects Explorations, but the earlier you change it, the more you keep.
4. **In Admin > Data display > Events, mark the action you want as a key event.** Form submissions and phone taps must first be sent by the platform or web team before you can mark them.
5. Link Search Console under Admin > Product links. Then publish its collection under Reports > Library, or it won't appear in the menu. You can link your Business Profile the same way.

To check it works, open Reports > Realtime, visit the site from your phone on mobile data, and see whether the number goes up by one.

The site will use cookies. Whether you need a consent banner depends on your customers' country. If you aren't sure, ask the web team or a lawyer.

## Six questions, one number each

Answer one at a time. If a menu has moved, type the report's name into the search bar at the top.

### 1. How many people came from Google search?

**Reports > Acquisition > Traffic acquisition.** Look at sessions in the Organic Search row. Choose the last 28 days and compare with the same period last year.

- Sessions are visits, not people. Someone who comes twice today counts twice.
- Visitors from AI Overviews and AI Mode are included in Organic Search.

### 2. How many came from ChatGPT and similar tools?

The AI Assistant row in the same report. It was added in May 2026 and covers ChatGPT, Gemini, Copilot and others.

- It undercounts. Clicks from phone apps often carry no source and land in Direct.
- A tiny number is normal. The five questions in lesson 8 tell you more.

### 3. Which pages bring in searchers?

**Reports > Engagement > Landing page,** filtered to Session default channel group = Organic Search.

- If the page you worked hardest on isn't in the top five, check its impressions in Search Console. No impressions means it hasn't been found. Impressions without clicks point to the title.
- `(not set)` can't be assigned to a page. Ignore it if it is small.

### 4. Do visitors actually read it?

Engagement rate in the same table. A session counts as engaged if it lasts more than 10 seconds, has two or more page views, or includes a key event.

- Compare only two pages of **the same kind**. A page people read in one glance, such as opening hours, is naturally low.
- There is no rule that “over 50% is healthy”.

### 5. Does it bring inquiries or orders?

Key events in the Organic Search row of Traffic acquisition.

- Zero usually means nobody set it up, not that there is no business.
- Check it against your own records each month. If they differ a lot, trust your records.

### 6. Which search term brings business?

**No report answers this directly.** Search Console knows the terms and GA4 knows what happened next, but they only meet at page level. You can say “this page is mostly found through these terms, and it brought three inquiries”. You can't say “this term brought three inquiries”.

## Don't panic when you see this

| On screen | In plain words |
|---|---|
| GA4 and Search Console disagree | One counts visits, the other clicks, and ad blockers and consent banners get in the way. Check that they move in the same direction |
| Direct is high | Everything without a known source goes here. It isn't all returning customers |
| A sudden drop today or yesterday | The data isn't complete. Look at two days ago and earlier |
| One country jumps, with zero seconds on the page | Mostly bots. Exclude that country and look again |
| Some rows are missing | Google hides rows with very few people, for privacy |
| Twenty visits a day and engagement fell 5% | Too small a sample to say anything |

## Turn it into money

```
Monthly value of search = qualified inquiries from organic search × share that buy × average profit per sale
```

For example, 6 qualified inquiries a month, 30% of them buy, and $700 profit each comes to about $1,260. Use the company's own three figures. If you don't have them, record them for three months first. It is an estimate: people may search first and come back weeks later another way.

**When you tell the boss,** start with inquiries or orders, then non-brand clicks, then what you did. Leave out domain scores and average position. Show at least six months, never one.

## Exercises

The answers are for the coach. Let the user go first.

1. **Visits from organic search rose 40% but inquiries didn't change. Why might that be?** Which page did the extra people read? If it is an article that has nothing to do with the product, they were never customers.
2. **GA4 shows no key events from organic search, but sales says two inquiries last week came from search. Who is right?** Sales. Check whether the form submission is set as a key event.
3. **The agency says AI traffic grew 300%. What do you ask?** From what to what? Going from 1 to 4 is also 300%. How many inquiries did it bring?
4. **Two weeks after a title change, visits to the page are down 15%. Change it back?** Look at the page's impressions and CTR in Search Console first and compare with last year. If visits are few, wait two more weeks.

## Official pages

Channel groups https://support.google.com/analytics/answer/9756891, Traffic acquisition https://support.google.com/analytics/answer/12923437, key events https://support.google.com/analytics/answer/13128484, data retention https://support.google.com/analytics/answer/7667196, linking Search Console https://support.google.com/analytics/answer/10737381, what's new https://support.google.com/analytics/answer/9164320

Adapted from seo-coach (MIT). See `CREDITS.en.md`.
