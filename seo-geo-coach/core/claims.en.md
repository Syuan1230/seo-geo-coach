# Things you must not get wrong

A wrong claim can lead to complaints, returns, fines or lost trust, so it is better to write less. These are reminders, **not legal advice**. For a sentence you aren't sure about, have the user ask their lawyer, the regulator or their trade association.

## For every company

1. **Never invent** prices, lead times, warranty periods, client names, reviews, awards, test results, patent numbers or locations. Write `[To confirm: item]` for what is missing and list it for the user to ask about.
2. **Mention a certificate or test only after you have seen the document.** Check three things: is it for this model or item, which year's edition of the standard is it, and did every part pass? If only some passed, list only those.
3. **“First”, “only”, “largest” and “cheapest”** need third-party data with a period and scope. Otherwise delete them. Most countries have rules against misleading advertising.
4. **Custom isn't the same as stock.** If a special version was made for a celebrity, a large client or an event, say how it differs from the standard one. Also check that the company may use their name and photos in public.
5. **Unless you are a clinic or sell medicine, don't claim medical effects.** Describe only features people can see.
6. **Reviews and testimonials must be real.** Don't buy them, write them yourself or trade discounts for them. Google Business Profile forbids offering anything for reviews.
7. **Don't do these:** buy links, post fake comments, make a page for every keyword variation, mass-produce articles, or copy one page for every city with only the name changed.

## Checks by industry

Choose the industry during setup, and `audit` and `check` apply its rules. You can choose more than one.

| Code | Industry | Main point |
|---|---|---|
| `food` | Food, supplements, restaurants | No medical claims, no exaggeration |
| `cosmetic` | Cosmetics and skincare | No medical claims |
| `medical` | Clinics, dentists, aesthetic medicine | Content and methods are restricted. The person responsible approves before publishing |
| `finance` | Finance, investment, insurance, property | No promised returns and no “risk-free” |
| `education` | Tutoring, courses, consulting | Explain how pass rates and results were worked out |
| `furniture` | Office furniture | BIFMA doesn't certify products |

`python tools/seo.py site --industry food,cosmetic`

The rules catch common wording in English and Chinese, and the Chinese ones follow Taiwanese law. **The law that counts is the law where the customers are.** Search for the regulator's advertising rules in that country, sum them up in three to five points, have the user confirm them, and add them with `rule`. Do the same for an industry that isn't in the table.

## Add this company's own red lines

Find two or three during setup and add more as you come across them:

- How special editions, projects or collaborations differ from normal products
- Certificates, materials or warranties that cover only some products
- Names that were discontinued, changed or can't be used any more
- Clients, prices or methods the company doesn't want published

```
python tools/seo.py rule "words to catch" --why "why this is wrong and what to write instead" --unless "fine if this appears"
```

For a figure that must be the same everywhere, such as the number of shops, use `rule --number`:

```
python tools/seo.py rule "(\d+) (?:shops|stores)" --number "number of shops"
```

Google Business Profile's review policy: https://support.google.com/business/answer/3474122
Rules change. Before you quote a penalty or the text of a law, open the regulator's website and check the current version.
