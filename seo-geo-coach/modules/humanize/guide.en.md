# Remove AI phrasing and sound like this company

This combines four existing skills and adjusts them to each company's products, readers and website:

| Language | Read first | Look up when needed |
|---|---|---|
| English | `modules/humanize/english.md` | `modules/humanize/english-patterns.md` (word lists and rarer patterns) |
| Traditional Chinese | `modules/humanize/chinese.md` | |
| Japanese | `modules/humanize/japanese.md` | `modules/humanize/japanese-patterns.md` (word lists) |

Each file is written in its own language. Read the one for the language you're editing.

The aim is text customers can read easily and trust. It isn't to fool AI detectors. Other languages have no material of their own. Use the same three rules and order, then ask a native speaker.

## Three rules come first

1. **Facts don't change.** Keep names, model numbers, figures, units, prices, negatives and conditions. Compare with `check new.txt --before old.txt`.
2. **Add nothing.** No invented customer stories, experiences, scenes or “we found that”. If the original is empty, ask the user. If there is no answer, make it shorter.
3. **Ask about unclear terms. Don't guess.** See the next section.

These outrank every rule in the language files. For claims you must not get wrong, follow the company facts and `core/claims.en.md`.

## Ask about unclear terms

A customer who knows the field will doubt you as soon as they see the wrong name. **Stop and ask, instead of picking what looks right,** when:

- you can't tell from the page which item or method is meant
- the website has two or more names for the same thing
- a foreign term was translated word for word or by sound
- it is an abbreviation, a test, a material, a process, or the name of a course or treatment

**How to ask:** one at a time, with the page where you saw it, what you think it means, and two or three options:

> `/products/a` says “[wording]”. I think it means [your guess].
> What do you and your customers call it?
> A. [option one]  B. [option two]  C. Something else (type it, or send a photo)

- If the user isn't sure, suggest customer emails, orders, the catalog, or a colleague who works with it.
- Until there is an answer, record it so you are reminded: `term "name" --seen "spelling 1,spelling 2" --ask "question"`
- Meanwhile, write `[To confirm: note]` and carry on with the rest. Text with that mark can't be published.
- Save the answer so nobody has to ask again: `term "name" --en "official wording" --avoid "wording to stop using" --source "who confirmed it"`
- Without Python, keep it under “Confirmed terms” on the progress card.
- Use one name in the whole text and website. When you remove AI phrasing, **don't swap in synonyms to avoid repetition**. Repeating a technical term is right.

## The company's voice

Write this during setup, save it under “How the company talks” in `company-facts.md`, and follow it in every rewrite:

1. Read `stock-phrases.md` (made by `voice`). It lists the empty phrases **this website really uses most**. Deal with those first.
2. Read something the user or the owner wrote themselves, such as replies to customers or social posts. If there is nothing, ask the user to describe a product out loud and use that as the sample.
3. Fill in this card in five lines or fewer and show the user:

```
Sounds like: for example “someone with thirty years at the bench explaining it to a first-time customer”
What we call customers, and ourselves:
Things we would say: two or three real examples
Things we wouldn't say: three to five from the stock phrases
Words with a real meaning in this trade that must stay: for example “load capacity”, “first consultation”, “single origin”
```

| Page | The reader wants to know | Tone |
|---|---|---|
| Product, service | What it is, whether it suits me, what next | Short sentences, facts first, no stories |
| Category | How to choose, what differs | Compare directly |
| Company | Whether you are real and can be trusted | Years, people and process |
| Article | The answer to a real question | Answer, then explain. An opinion is fine |
| Email to a customer | What to do and what to send | Polite and clearly listed |

Don't force a chatty tone, jokes or rhetorical questions, and don't add “human touches” on purpose. Company and specification pages only need to be clear.

## English

**Order:** confirm facts and terms, read `modules/humanize/english.md`, or at least groups G and H, rewrite, then run `check --before`.

| Common wording | Change it to |
|---|---|
| “solutions” | The actual product or service |
| “high-quality”, “innovative”, “seamless”, “premium” | A figure, material, step or example. Delete it if there is none |
| “Whether you're… or…” | Cut the opening and start with a fact |
| “not only… but also…”, “not just X, it's Y” | Say the second part directly |
| “In today's fast-paced world” | Delete the sentence |
| “ensures”, “enhances”, “elevates” | Say how it works, or use “is” or “has” |
| “…, making it ideal for…” | A separate sentence on who it suits and why |
| Dashes, three-part lists, sentences of equal length | Periods, as many points as there are, and natural variety |

**One paragraph rewritten** (invented, only to show the method):

> Before: In today's health-conscious world, we are passionate about crafting premium artisan bread that not only tastes amazing but also elevates your breakfast experience.

> After: We bake at six every morning. The dough proves for 16 hours with [To confirm: type of starter] and no improvers. Loaves that don't sell that day aren't sold the next.

The times and methods in the new version must come from the user. Without them you can only shorten the text, not fill it in.

- Keep trade terms such as `load capacity` and `lead time`, and `features` as the heading of a specification column.
- If the English was translated word for word, work out what it means and rewrite it instead of swapping words. Group H of `english.md` lists common cases.

## Traditional Chinese

Read `modules/humanize/chinese.md`, or at least groups G, H, and I. Common problems are 優質服務, 專業團隊, 致力於, 打造 and 全方位, sentences in the form 不僅…更…, openings such as 在這個…的時代, and Mainland Chinese words such as 視頻, 質量 and 信息 where Taiwan uses 影片, 品質 and 資訊. A native speaker reads it before it is published.

## Japanese

**Order:** confirm the facts in the main language, read `modules/humanize/japanese.md`, rewrite, run `check --before`, then **publish only after a native speaker has confirmed it**.

- The usual problem is word-for-word translation. Name specifications the way Japanese companies in the trade do.
- Use です・ます throughout. The company calls itself 当社 or uses its shop name, not 私たち, and doesn't address readers as あなた.
- Replace 〜を提供します, 理想的な and 〜しましょう！ with facts, or delete them.
- Many Chinese words mean something else in Japanese. 階段 is a staircase, for example. Chapter 8 of `japanese.md` has a table, chapter 9 covers polite forms, and chapter 10 covers price display and online sales rules in Japan.

## What to hand over

```
The rewritten text
What changed: three points at most
Terms to ask about: give the number here, then ask one at a time
Facts still to confirm:
```

If the text isn't in the user's language, add one sentence saying what it says. In a lesson, ask the user to find a sentence that would be true of any company before you show how to change it.
