# Writing: plan, draft, verify, publish

Adapted from claude-blog's planning, writing, editing, and fact-checking, and claude-seo's content planning. There are no scores here, only one gate you can't skip: **no evidence, no publishing.**

## 1. Decide whether to write

1. Run `brief <address>` to see the terms for that page, then look at `keywords` in `site.json` to see whether a page already covers the topic.
2. If one does, improve it. Consider a new page only if there is none. If two pages compete, read “Two pages after the same term” in `modules/writing/keywords.en.md`.
3. Search for it once and see whether product pages, company pages, maps or articles come first. If the type doesn't match, change the topic or the page.

## 2. Gather material

Run `python tools/seo.py brief <address>` for the current state and topic. It saves the old text in `drafts/` under a name containing “before”. Use that file to compare with and to go back to.

Then ask the user for first-hand material, one question at a time, for example:
- What do customers most often get wrong or leave out before they contact you?
- When would you advise someone not to buy it or do it?
- Which part do people most often want changed or customized, and why?
- What happened the last time something went wrong, and what did you change?
- Are there site photos, reports, records or examples you can publish?

If there is no material, hand over a list of what is needed instead of filling the page with empty words.

## 3. One-page plan

```
Page and address:
Who it is for:
What they want to get done:
Question to answer at the top:
What only you know:
Subheadings (each answers one thing):
Pages to link to:
Evidence and sources:
Still missing:
```

Show the user the plan before you write.

## 4. Write

- Answer the title's question in the first two or three sentences. Don't begin with industry background.
- Begin each paragraph with a clear name, not “it” or “this”. It should make sense when cut out on its own.
- Use specifications, process, limits and examples instead of adjectives. Saying what it doesn't suit makes you more believable.
- Put specifications in a table and process in a numbered list. End with what to prepare next, and link to the contact, buying or booking page.
- Don't pad the length, repeat keywords or invent an FAQ.
- In a lesson, the user writes the key sentences first, then you give the one most important suggestion.

There is an outline for service pages, product pages, home pages, how-tos, comparisons, case studies, and common questions. Read the matching section of `modules/writing/articles.en.md`. For titles and descriptions, read `modules/writing/titles.en.md`.

## 5. Terms and AI phrasing

1. Ask the user about trade terms you aren't sure of, one at a time, and save the answers with `term`.
2. Remove AI phrasing with `modules/humanize/guide.en.md`.
3. Run `check new.txt --before old.txt` to confirm that model numbers, figures and conditions didn't change. The old file is the one `brief` saved. A new article has none, so save a copy before you remove AI phrasing.

## 6. Verify

1. Save the draft as a text file and run `python tools/seo.py check draft.txt`.
2. Fix everything under “Fix first”.
3. Fill in the evidence for **every** sentence listed:
   - Company facts: who confirmed it, in which document, on which day. Record it with `fact`.
   - Outside data: open the source, confirm the page gives that figure, and note the address and date.
   - Not found: delete it, or write something that needs no evidence.
4. The tool checks format and wording. It can't tell whether something is true, so don't call the facts correct because the check passed.

## 7. Publish and look back

1. Use `core/platforms.en.md` to tell the user where to paste it.
2. Once it is live, run `change <address> --what "what you changed" --why "why"`. It confirms that the live page changed, keeps the old and new versions, and sets a date 30 days later to look again. If it sees no change, the page usually hasn't been published or the website cache is still old.
3. When the day comes, compare the two periods it lists in Search Console, or give the exported file to `gsc`. To decide whether to keep, change or restore the page, see “How long changes take” in `modules/coach/search-console.en.md`.
4. Record it with `change <address> --result "what you saw and what you decided"`.

## Other languages

Confirm the facts in the main language first, then rewrite the way local customers talk instead of translating line by line. A native speaker reads it before it is published. Use the matching section of `modules/humanize/guide.en.md`. For the steps and each country's formats, read `modules/audit/languages.en.md`.

## Topics

Read one section at a time.

| To handle | Read |
|---|---|
| Finding terms, assigning them to pages, two pages competing | `modules/writing/keywords.en.md` |
| Titles, descriptions, subheadings | `modules/writing/titles.en.md` |
| Outlines for each kind of page, improving old pages, how often to update | `modules/writing/articles.en.md` |
| Fact-checking, author details, reviews, health and money topics | `modules/writing/trust.en.md` |
| AI phrasing and the company's voice | `modules/humanize/guide.en.md` |
