# Things you must not get wrong

A wrong claim can lead to complaints, returns, fines or lost trust, so it is better to write less. These are reminders, **not legal advice**. For a sentence you aren't sure about, have the user ask their lawyer, the regulator or their trade association.

## For every company

1. **Never invent** prices, lead times, warranty periods, client names, reviews, awards, test results, patent numbers or locations. Write `[To confirm: item]` for what is missing and list it for the user to ask about.
2. **“First”, “only”, “largest” and “cheapest”** need third-party data with a period and scope. Otherwise delete them. Most countries have rules against misleading advertising.
3. **Custom isn't the same as stock.** If a special version was made for a celebrity, a large client or an event, say how it differs from the standard one. Also check that the company may use their name and photos in public.
4. **Unless you are a clinic or sell medicine, don't claim medical effects.** Describe only features people can see.
5. **Reviews and testimonials must be real.** Don't buy them, write them yourself or trade discounts or gifts for them. Google Business Profile forbids offering anything for reviews. Label any post you paid for or sent a free product for.
6. **Turn green claims into facts.** Instead of “eco-friendly” or “carbon neutral”, write “the box is 100% recycled pulp”. For buyers in the EU, vague green claims without recognized proof have been banned since September 27, 2026.
7. **Don't do these:** buy links, post fake comments, make a page for every keyword variation, mass-produce articles, or copy one page for every city with only the name changed.

## Certificates and tests

**Write about one only after you have seen the document.** Check three things: is it for this model or item, which year's edition of the standard is it, and did every part pass? If only some passed, list only those. These are the usual mistakes:

| You often see | What it really is | Write instead |
|---|---|---|
| SGS certified | SGS is a testing company. A report covers only the samples that were sent | Tested by SGS in May 2026, none of 380 pesticides found, report no. [number] |
| FDA approved, FDA registered | The US FDA doesn't approve factories, cosmetics, supplements or ordinary food, and registering isn't approval | Say which material passed which test |
| CE certified | CE is the maker's own statement that the product meets EU rules, not a quality certificate | Meets EU directive [number], declaration of conformity available |
| ISO 9001 certified product | ISO 9001 covers how the company is managed, not the product | Our factory is certified to ISO 9001, valid until March 2027 |
| BIFMA certified | BIFMA doesn't certify products | After checking the report: Meets ANSI/BIFMA X5.1-[year] |
| Non-toxic, chemical-free | There is no fixed standard. US rules expect scientific evidence that it is safe for people and the environment, and Taiwan bans “無毒” on dish soap | Tested in May 2026, no lead or cadmium found, report no. [number] |
| BSMI mark in Taiwan | You may use only the number issued for your own model. Borrowing one is a crime | Commodity inspection mark R[number] |

## Checks by industry

Choose the industry during setup, and `audit` and `check` apply its rules. You can choose more than one, such as `food,alcohol` for a shop that sells both.

| Code | Industry | Main point |
|---|---|---|
| `food` | Food, supplements, restaurants | No medical claims, and nothing about changing the body. Food sold online in Taiwan needs a registration number |
| `cosmetic` | Cosmetics and skincare | No medical claims |
| `medical` | Clinics, dentists, aesthetic medicine | Offers, before-and-after photos and superlatives are restricted. The person responsible approves before publishing |
| `device` | Medicines, medical devices, wellness products | Ordinary goods can't claim medical effects. Licensed ones need approval for each ad |
| `beauty` | Beauty, massage, body care, fitness | No treatment and no names of conditions |
| `alcohol` | Alcohol and tobacco | No online sales in Taiwan, and every ad needs a warning |
| `finance` | Finance, investment, insurance, loans | No promised returns and no “risk-free” |
| `property` | Real estate sales and rentals | Areas as registered, and the brokerage's name |
| `legal` | Lawyers, accountants, notaries | No promised outcomes and no win rates |
| `education` | Tutoring, courses, consulting | Explain how pass rates were worked out. Cram schools show their license |
| `travel` | Travel agencies, hotels, guesthouses | Show the registration or license number and the full price |
| `pet` | Pet food, products, boarding, grooming | No medical claims for products. Boarding shows its license |
| `care` | Long-term care, nursing homes, postnatal care | Only the items the law lists |
| `home` | Renovation, electrical, air conditioning | Show the license and what the warranty covers |
| `furniture` | Office furniture | BIFMA doesn't certify products |

`python tools/seo.py site --industry food,alcohol`

The rules catch common wording in English and Chinese, and the Chinese ones follow Taiwanese law. **As soon as you have set it, read the section for that industry in `core/industries.en.md`.** It covers what not to write, what you can write, what the site must show, the fines and how to rewrite. For other countries, see “Selling abroad” in the same file. For an industry that isn't in the table, follow “Industries not listed here”.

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

## References

Taiwan's Fair Trade Act https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=J0150002, US rules on reviews and testimonials https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers, what the FDA approves https://www.fda.gov/consumers/consumer-updates/it-really-fda-approved, CE marking https://europa.eu/youreurope/business/product-requirements/labels-markings/ce-marking/index_en.htm, non-toxic and other green claims in the US https://www.ftc.gov/business-guidance/resources/environmental-claims-summary-green-guides, green claims in the EU https://enterprise.gov.ie/en/what-we-do/the-business-environment/empowering-consumers-for-the-green-transition/empowering-consumers-for-the-green-transition.html, Google Business Profile's review policy https://support.google.com/business/answer/3474122
Rules change. Before you quote a penalty or the text of a law, open the regulator's website and check the current version.
