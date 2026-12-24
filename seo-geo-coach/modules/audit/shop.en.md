# Online shops: category pages, product pages and getting products into Google

Read this if you sell online, whether you use Shopify, WooCommerce, Wix, Squarespace or your own site. Checked against Google's documentation on 2026-12-24. If you sell only on a marketplace such as Etsy or Amazon, go to “Selling on a marketplace without your own site” near the end.

## Which pages to start with

Don't work through every product from first to last. Go in this order, one page at a time:

1. **A category page with good margins, items in stock and people already searching.** One good category page often does more than ten product pages, because customers search “best travel mug” before they search for a model.
2. **Your three to five best sellers.**
3. **Shipping, returns and how to reach you.** If these aren't clear, people leave just before paying, however good the rest is.
4. **One article that helps people choose,** linking to the category page. See `modules/writing/articles.en.md`.

## Category pages

Many category pages are just rows of photos. Google can't see how they differ from other shops and customers can't tell what to choose. Add these:

| Position | What goes there | Example |
|---|---|---|
| Title | What this category is, and who or what it's for | Handmade Mugs, Microwave Safe \| Little Island Pottery |
| Two or three sentences at the top | What you have and how to choose | Our mugs come in two sizes: 8 oz for espresso drinks and 12 oz for filter coffee. |
| Products | Names that show the difference, with prices | “Handmade mug, 12 oz, off-white”, not “Classic A” |
| Below the products | What to look for, size chart, common questions | Is it dishwasher safe? How is the size measured? |
| Links | Related categories and one article on choosing | |

Keep two or three sentences at the top and put the rest below the products, so people don't have to scroll far to see them. **Every category should match something people search for.** Merge categories with only one or two products.

## Product pages

Whatever customers ask your support team is what the product page is missing. Go through this list:

- [ ] The name includes the type, size, material or color, not only the collection name
- [ ] The first paragraph says who it suits, where it's used and how it differs from the other model
- [ ] Size, weight, material, origin, what's in the box, storage or care
- [ ] Photos you took yourself, including one in a hand and close-ups (see `speed-images.en.md`)
- [ ] Price, stock, shipping cost and delivery time
- [ ] How returns work, with exceptions stated before people buy
- [ ] When it isn't the right choice. Saying so prevents many returns
- [ ] Reviews by people who really bought it

**Don't paste the supplier's text.** Dozens of shops use the same paragraph, so Google has no reason to pick yours. Rewrite your best sellers first: how it feels to use, how it compares, sizes you measured yourself and the question customers ask most.

## Colors, sizes and similar products

- If only the color or size differs, make **one page** and let people choose on it. Give a variant its own page only if people search for it by name (“black 32 oz bottle”), and write something specific to it.
- A product in several categories should have one address.
- Don't give them all the same title. Show a difference beyond the model number: capacity, material or use.

## Sold out, discontinued and seasonal products

| Situation | What to do |
|---|---|
| Temporarily out of stock | Keep the page, give the expected date and show similar items |
| Discontinued, with a newer model | Use a 301 to the new model and write “Replaces [old model]” there |
| Discontinued, no replacement | If people still look up its specifications or parts, keep the page and say it's discontinued. If nobody visits, let it be a 404 |
| A season that comes every year | **Use the same address every year,** such as `/mothers-day`. Afterwards, change it to “See you next year” with last season's content. Don't make a new page each year |

Don't send every discontinued product to the home page.

## Reviews

- A week or two after delivery, ask **every** customer for a review, not only the happy ones.
- If you gave a coupon or gift for it, say so clearly next to the review.
- Keep bad reviews and reply to them. Nothing but five stars makes people suspicious.
- Don't write or buy reviews, and don't present reviews from another platform as your own.

## Getting products into Google Shopping

Google Merchant Center lists products for free. They can appear in the Shopping tab, in Images and in regular search, and you don't need to buy ads. It works in about 48 countries and regions, including the US, UK, Canada, Australia and Taiwan.

1. Create an account at https://merchants.google.com and verify your website.
2. Shopify and other platforms have an official connection that keeps products in sync. Without one, Google can read the structured data on your site, or you can upload a file.
3. Fill in shipping and return policies.
4. Name, price and stock must match the website **exactly**. Mismatched products get removed.
5. Enter the barcode number (GTIN) if there is one. For things you make yourself, you can say there is none.

For how to add structured data, see `structured-data.en.md`.

## Shopping with AI

ChatGPT, Gemini and Google's AI Mode all recommend products, and this changes quickly. What you can do today is the same as for ordinary SEO:

- Put clear specifications, price, stock and who it suits on the product page, so AI has something to compare.
- Keep Merchant Center up to date. Google's AI uses it.
- Shopping in ChatGPT is only live in the US (checked December 2026). A Shopify store that sells to the US is added automatically, even if the business is based elsewhere. Etsy is connected too, and other sellers can apply and join a waitlist. If you don't sell to the US, leave this for later.
- If someone sells you “AI store listing”, ask which service it connects to, where the official documentation is and which countries it covers.

## What to measure

Three things a month are enough: orders from non-brand searches, category pages that are shown but not clicked, and products people view but don't buy. Profit per order matters more than visits. If many people leave after adding to the cart, check whether the shipping cost only appears at the last step.

## Rules sellers often miss

Follow the rules of the places you sell to.

- **US:** ship within the time you promised, or within 30 days if you gave none, and offer a refund if you can't. Buying fake reviews or hiding that a review was paid for can lead to fines.
- **UK and EU:** online buyers can generally cancel within 14 days without giving a reason. Exceptions must be stated before they buy. Since June 2026 the EU also requires a clear withdrawal function on the website.
- **Taiwan:** 7 days to return without a reason, with a short list of exceptions that must be stated before purchase. Alcohol can't be sold online at all.
- **Japan:** show the total price including tax, such as 1,200円（税込）. Consumption tax on food drops from 8% to 1% for two years from April 1, 2027, so remember to update those prices. Add a page called 特定商取引法に基づく表記 with your company name, representative, the address you really work from, phone, total price and shipping, payment, delivery time and return terms. This applies to sellers abroad too. If you state no return terms, buyers can return goods within 8 days and pay the postage themselves. The last page before payment must repeat the quantity, total, payment, delivery and how to cancel.
- **Everywhere:** show your business name, address and a way to contact you. A “was” price must be a price you really charged. Food, cosmetics, medical products, alcohol and pet products have their own rules. See `core/industries.en.md`.

## Selling on a marketplace without your own site

- Titles still matter: put the type, specification and use first, brand and collection last. Don't add unrelated popular words, or the marketplace may push the listing down or remove it.
- The marketplace controls the content and the rules. Keep a copy of your descriptions, photos and customer questions on your own computer.
- It's time for your own site when you have repeat customers, when people search for your shop by name, or when commissions cost more than a monthly plan.
- Once you have a site, don't use identical descriptions in both places. Give the site the more complete version.

## Exercises

The answers are for the coach. Let the user try first.

1. **A product is called “Morning Collection 01”. Can searchers find it?** No. Nobody searches for a collection name they don't know. Change it to “Handmade mug, 12 oz, off-white | Morning Collection”.
2. **We have 300 products with supplier text. Rewrite them all?** No. Start with the top five and one category page, then decide after a month.
3. **Is a new address for the Mother's Day page every year a good idea?** No. You'd start from zero each time. Update the same address.
4. **A product hasn't sold in six months, but 50 people a month visit from Google. What do you check first?** What they searched for, whether they wanted something else, and then price, shipping, photos and stock.

## Official documentation

- E-commerce sites https://developers.google.com/search/docs/specialty/ecommerce | Free listings https://support.google.com/merchants/answer/13692890 | Review rules https://developers.google.com/search/docs/appearance/structured-data/review-snippet
- ChatGPT for merchants https://chatgpt.com/merchants/ | US shipping rule https://www.ftc.gov/business-guidance/resources/business-guide-ftcs-mail-internet-or-telephone-order-merchandise-rule | UK distance selling https://www.gov.uk/online-and-distance-selling-for-businesses | Japan's mail-order rules https://www.no-trouble.caa.go.jp/what/mailorder/ and sellers abroad https://www.no-trouble.caa.go.jp/qa/foreign.html

Adapted from seo-coach and claude-seo (MIT). See `CREDITS.en.md`.
