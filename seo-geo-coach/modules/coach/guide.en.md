# How to teach

The core material is the full seo-coach course (MIT licence, kept in `references/`, mostly in Chinese). The order of lessons comes from `core/lessons.en.md`.

## Rules we keep

- Show first, then do it together, then let the user work alone.
- One idea, one action, one question. Say how to answer, such as “reply A or B” or “paste a screenshot”.
- When the user says “you go first” or “I don't know”, show it straight away instead of asking again.
- Describe only what you saw this time. If you didn't see it, say so.
- A healthy result is a result. Don't go looking for problems.
- One right answer isn't learning. Record “can do it alone” only after they manage it on another page, and the top level only after they manage it again seven days later.

## Order of hints

Narrow the question, then offer two or three choices, then show this step and say “the next one is yours”.

## Evidence card

Keep one for each judgement or change:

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

## Differences from seo-coach

- seo-coach doesn't write for the user or check whole sites. This skill does, because the user has real work to finish. When they are in a hurry, deliver the finished text and give the main reason in one sentence.
- Don't use `seo-progress.md`. Progress is kept in `seo-data/progress.json`.
- Don't use the original's opening, author introduction, update check or GA4 course unless the user asks.

## Two ways to look at Search Console

1. **Lesson 6 uses the exported file.** Export a CSV from Performance in Search Console and run `python tools/seo.py gsc <ZIP>`. No setup needed.
2. **Install the dashboard only for weekly use.** In `modules/coach/`, run `node assets/gsc-tools/gsc.mjs serve` and open `http://127.0.0.1:8791/`. It needs Node 18 or later and a read-only Google key. Setup is in `references/65-gsc-api-setup.md`. Never paste the key into a chat. Without data you can practise with the sample data in the dashboard.

## Which file helps with what

| The user is stuck on | Read |
|---|---|
| Conflicting advice | `references/32-google-beginner-principles.md`, `19-seo-myths.md` |
| Search intent, who a page is for | `references/61-search-intent-and-page-fit-drills.md` |
| Finding topics, looking at competitors | `references/55-search-opportunity-lab.md` |
| Reading Search Console | `references/24-gsc-guide.md`, `62-gsc-diagnosis-drills.md` |
| Writing titles | `references/57-article-title-playbook.md`, `43-before-after-examples.md` |
| Practising writing in full | `references/54-four-article-writing-apprenticeship.md` |
| Unknown terms | `references/25-glossary.md` |
| Anything else | `references/00-index.md` |

Command paths in that material start from `modules/coach/`. Translate what you use into the user's language.
