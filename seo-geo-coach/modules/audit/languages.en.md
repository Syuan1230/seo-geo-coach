# Other languages and overseas customers: check that people want to buy, then translate

Read this when you're thinking about a version in another language, when a translation is about to go live, or when the tool says “language versions don't match up”. Google's rules were checked against its documentation on 2026-12-24. For local law this page only points out common items. Ask someone who knows the local rules before you start selling.

## Decide whether to do it

| Question | If you don't know yet |
|---|---|
| Do people from abroad already contact you? From where, and in which language? | Look at “Countries” in Search Console and at languages in GA4, then ask whoever answers the phone |
| Can someone reply in that language? | Prepare reply templates first. If you can't reply, don't start yet |
| Can you deliver there and take payment? | Ask your courier and payment provider, and state on the page what you can do |
| Do people there search for this? | Search once in their language and see whether page one shows similar shops or companies |

If you can answer three of the four, one trial page is worth making. You don't have to translate the whole site first.

## Which pages come first

1. **One overview page:** what you do, where you deliver, how to pay, how soon you reply and how to reach you.
2. **The one to three products or services people from abroad ask about most.**
3. **One FAQ page:** shipping, minimum order, lead time, certificates, returns.

Run it for a month or two and see whether anyone gets in touch before choosing the next page. Old articles and news don't need translating. Don't publish an empty version of a page that hasn't been translated.

## Where to put the pages

| Approach | Example | Good for |
|---|---|---|
| Folder | `example.com/es/` | **Most small companies.** Easy to manage, no extra domain |
| Subdomain | `es.example.com` | Platforms that only support this |
| Country domain | `example.jp` | Companies with an office and staff in that country |

- Every language needs its own address. If one address switches languages by itself, Google sees only one of them.
- **Don't send people elsewhere automatically based on IP address or browser.** Google mostly visits from the United States and would miss the other languages. A visible language menu is enough.
- Write “Español” and “日本語” in the menu and don't use flags. Many languages are spoken in more than one country.
- Switching language should lead to the **same page** in the other language, not back to the home page.
- Use one language per page. Side-by-side translations are hard to read for everyone and harder for Google to identify.

## Six steps to a good translation

1. **Finish the original first.** Confirm numbers, models, materials and warranty before translating, or one mistake becomes three.
2. **Make a word list.** Decide how product names, materials, units and brand names are written, and which ones stay as they are.
3. **Find out what people there say.** The dictionary word is often not the one people search for. English alone has travel mug, insulated bottle and thermos, bought by different people for different uses. See `modules/writing/keywords.en.md`.
4. **Rewrite for local readers.** Change the order and the examples if needed. If a figure only applies to one country, say which. Never swap in another country's name and present it as local data.
5. **Change the formats.** Dates, prices, sizes and phone numbers. See the table below.
6. **Ask a native speaker to read it.** Ask them to mark three things: wrong meaning, understandable but nobody says it that way, and unpleasant to read. A person must check prices, contracts, safety and medical content.

To remove an AI tone, open `modules/humanize/guide.en.md` and use the file for that language.

**Can you use AI or machine translation?** Yes, for a first draft. Google acts against pages produced in bulk that nobody checked and that don't help readers, not against translation tools. If you switch on an automatic translation plugin and leave it, model numbers, negatives and prices go wrong first.

## What readers expect in each market

| Language and region | Tone | The page needs | Watch out for |
|---|---|---|---|
| Spanish | Varies by country, so choose one market first | Payment methods, support hours | Spain and Latin America use different words |
| French | Use “vous” | Company details, warranty | Canadian French differs from French in France |
| German | Use “Sie” | Specifications, certificates, company details | Text runs about a third longer than English, so leave room on buttons |
| Japanese | Polite form (です・ます), no pressure | Company profile, track record, lead time, contact person | Online shops need a “特定商取引法に基づく表記” page |
| Korean | Polite form | Specifications, reviews, shipping time | Check both Naver and Google |
| Traditional Chinese (Taiwan) | Friendly and concrete | Price, delivery, LINE contact | Taiwan and Hong Kong use different words |
| Simplified Chinese (China) | Direct | Examples of work, live contact | Not just a change of characters. Google doesn't work there, so plan separately |
| English (US) | Direct and short | Price, return policy, reviews | Give inches and pounds |
| English (UK, Australia) | A little more reserved | Prices including tax, metric sizes | Different spelling, such as colour |
| Vietnamese, Thai, Indonesian | Polite and warm | The messaging app people use | Zalo in Vietnam, LINE in Thailand, WhatsApp in Indonesia |

This is a starting point, not a rulebook. Messages from local customers are the best guide, so copy down the words they use.

**Selling to consumers in the EU:** online buyers have 14 days to withdraw. Since 2026-06-19 the website also needs a clearly visible withdrawal function, and this applies to sellers outside the EU too. Personal data rules (GDPR) apply as well. Check the rules before you accept orders.

## Formats

| Region | Numbers | Date | Price | Phone |
|---|---|---|---|---|
| US | 1,234.5 | Dec 24, 2026 | $1,200.00 | +1 512-555-0123 |
| UK | 1,234.5 | December 24, 2026 | £1,200.00 | +44 20 7946 0123 |
| Germany | 1.234,5 | 24.12.2026 | 1.200,00 € | +49 30 12345678 |
| France | 1 234,5 | 24/12/2026 | 1 200,00 € | +33 1 23 45 67 89 |
| Japan | 1,234.5 | 2026年12月24日 | 1,200円（税込） | +81 3-1234-5678 |
| Korea | 1,234.5 | 2026. 12. 24. | 1,200원 | +82 2-1234-5678 |
| Taiwan | 1,234.5 | 2026/12/24 | NT$1,200 | +886 2 1234 5678 |

- `03/04/2026` is March 4 in the US and 3 April in the UK. **Writing the month as a word is safest.**
- Add the country code to phone numbers and drop the leading 0.
- State the currency, and whether tax and shipping are included. If you only take your own currency, say so.

## Tell Google which pages belong together (hreflang)

Use this when you have two or more languages with matching content. A platform's multilingual feature usually adds it for you. Run `audit` to look for errors before asking anyone to change it.

```html
<link rel="alternate" hreflang="en" href="https://example.com/mug" />
<link rel="alternate" hreflang="es" href="https://example.com/es/mug" />
<link rel="alternate" hreflang="ja" href="https://example.com/ja/mug" />
<link rel="alternate" hreflang="x-default" href="https://example.com/mug" />
```

1. The whole set goes on **every language version**, including the page itself. If one side doesn't link back, Google ignores the pair.
2. Write full addresses starting with `https://`, and use the final address.
3. **Each language's canonical points to itself.** If the Spanish page points to the English one, you are telling Google not to index the Spanish page. This is the most common mistake.
4. Link only pages that exist and have the same content.
5. `x-default` is for everyone else. It can be the English page or a page for choosing a language.

| You mean | Right | Common mistake |
|---|---|---|
| UK English | `en-GB` | `en-UK`, `uk` |
| Japanese | `ja` | `jp` |
| Korean | `ko` | `kr` |
| Vietnamese | `vi` | `vn` |
| Traditional Chinese | `zh-Hant`, `zh-TW`, `zh-HK` | `tw`, `cht` |
| Simplified Chinese | `zh-Hans`, `zh-CN` | `cn`, `chs` |

A country on its own isn't valid. If a plugin handles this, choose the languages in the plugin and don't paste in a second set.

## Same language, different countries

For the US and the UK, or Taiwan and Hong Kong, you can make one page each if only the currency and contact details differ, and mark them `en-US` and `en-GB`. If the content is exactly the same, one page is enough. Say on it that you ship to both.

## After it goes live

- Put one person in charge: when a price or specification changes in the main language, the other languages change the same day. An outdated price hurts trust more than a missing translation.
- Once a month, use the country filter and the folder address in Search Console to look at each version separately.
- Count the messages that arrive in each language, not just visits.
- Ask AI your five questions in the local language and record them with `ai`. A right answer in English doesn't mean a right answer in Spanish.
- When a native speaker points out a mistake, thank them and fix it that day.

## What people forget most often

Titles and descriptions, text inside images, alt text, buttons, form error messages, automatic replies, the payment page, the footer and the privacy policy. Before launch, go through the whole site on a phone, including sending the form once for real.

## Exercises

The answers are for the coach. Let the user try first.

1. **Little Island Pottery got three messages in Japanese. Should they translate the whole site?** No. Make one Japanese page first: classes, prices, times, how to get there, whether lessons are possible in Japanese or English, and how to book.
2. **The Spanish page's canonical points to the English page. What's wrong?** It suggests that Google index only the English page. Each language should point to itself.
3. **The developer says, “We check the IP address and send Americans to the English version.”** Google mostly visits from the US and would never see the other versions. People traveling abroad would be sent away too. Use a menu.
4. **Can “100% natural” be translated as it is?** First ask whether the original has evidence. If it doesn't, the claim can't be used in any language.

## Official documentation

- Marking up language versions https://developers.google.com/search/docs/specialty/international/localized-versions | Multi-regional sites https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites
- Content produced in bulk https://developers.google.com/search/docs/essentials/spam-policies#scaled-content
- EU withdrawal rules (summary by Shopify) https://help.shopify.com/en/manual/compliance/legal/eu-right-of-withdrawal

Adapted from claude-seo and claude-blog (MIT). The original concept is by Chris Muller (Pro Hub Challenge). See `CREDITS.en.md`.
