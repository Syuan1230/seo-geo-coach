# How to teach

The order of lessons comes from `core/lessons.en.md`. The method and material are adapted from seo-coach, rechecked, and split into topics. Read one section when you need it.

## While teaching

- Show first, then do it together, then let the user work alone.
- One idea, one action, one question. Say how to answer, such as “reply A or B” or “paste a screenshot”.
- When the user says “you go first” or “I don't know”, show it straight away instead of asking again.
- Describe only what you saw this time. If you didn't see it, say so.
- A healthy result is a result. Don't go looking for problems.
- One right answer isn't learning. Record “can do it alone” only after they manage it on another page, and the top level only after they manage it again seven days later.

## Order of hints

Narrow the question, then offer two or three choices, then show this step and say “the next one is yours”.

## Evidence card

Keep one for each judgment or change:

```
Which page or period:
What we saw:
What it shows:
What it doesn't show yet:
The one thing we decided to do:
How it looked before:
How we'll know it's done:
When to look again:
```

“The description is empty” is something you saw. “Rankings will rise if we fill it in” is not.

Once the change is live, save the card with `change <address> --what "the one thing" --why "what we saw"`. The tool fills in how the page looked before and when to look again. When the day comes, `status` and the dashboard remind you. To judge the result, see “How long changes take” in `modules/coach/search-console.en.md`.

## Switch between teaching and doing

- The user has real work to finish. When they're in a hurry, deliver the finished text, give the main reason in one sentence, and don't insist on a lesson.
- Keep all progress in `seo-data/progress.json` through the `lesson` command. Don't start another file.
- Don't teach GA4 unless they ask. For most small companies, understanding Search Console comes first and is often enough.

## Reading Search Console

On the Performance page, choose Export, pick Excel or CSV, and give the whole file to your AI. It runs `python tools/seo.py gsc <file>`. No key and no setup.

- **Choose 16 months of data,** so you can compare with last year and see the week a drop began.
- **The Generative AI performance report** exports the same way, and the tool recognizes it.
- **No access or no data yet?** Practice with `gsc --demo`, which uses an invented bakery.

## Which file helps with what

| The user is stuck on | Read |
|---|---|
| Conflicting advice, or fear of being cheated | `modules/coach/principles.en.md` |
| What searchers want, and which page a term belongs to | `modules/writing/keywords.en.md`, with exercises in `modules/coach/practice.en.md` |
| Reading Search Console, or a change in clicks | `modules/coach/search-console.en.md` |
| Whether the site brings business, GA4 | `modules/coach/analytics.en.md` |
| Titles and descriptions | `modules/writing/titles.en.md` |
| Writing service pages, product pages, and articles | `modules/writing/articles.en.md` |
| Facts, sources, and reviews | `modules/writing/trust.en.md` |
| Technical settings | `modules/audit/technical.en.md` |
| Unknown terms | `modules/vendor/terms.en.md` |

**How to use them:**

- Read one section at a time, not the whole file, and don't paste it to the user. Explain it with their own page.
- The exercises at the end come with answers. The answers are for you. Give one question and wait for the reply.
- Each file says when it was checked. If that was more than six months ago, or the user's screen looks different, open the official links at the end first.
