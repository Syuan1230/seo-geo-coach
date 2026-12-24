# Structured data: say what's on the page again, in a form machines read

Read this when the tool says “missing structured data” or “structured data has a format error”, when someone suggests adding schema, or when you want prices or breadcrumbs in search results. Checked against Google's documentation on 2026-12-24.

## What it can and can't do

- It is a block of text in the page's source, often called schema or JSON-LD. Visitors don't see it.
- Some types can add a price, stock status, picture or path to your search result. **Adding it doesn't guarantee it will show.**
- It isn't a ranking bonus. Google also says you don't need special structured data to appear in AI answers.
- Get the title, text, photos and contact details right first.

## Test before you add anything

Many platform themes already include it. Take three minutes to look:

1. Open https://search.google.com/test/rich-results and paste the address of a product page or article.
2. See which items are listed and whether there are errors. Fix errors. “Non-critical issues” can wait.
3. If Search Console shows “Shopping” or “Enhancements” on the left, open them to see errors across the site.

The `page` command also lists the types it finds. A few platforms show this data only to Google's crawler, so the tool may say there is none. Trust Google's test in that case.

## Which type for which page

| Page | Type | At minimum | What it may do |
|---|---|---|---|
| Home or About | Organization | Name, website address, logo, phone, address, official social accounts | Helps Google confirm the company name and logo |
| Home or branch page of a physical shop | LocalBusiness, using the closest type, such as Bakery, Dentist or HairSalon | Shop name, address | Opening hours, phone. Google Maps still relies mainly on your Business Profile |
| Product that can be bought online | Product with Offer | Product name, image, price, currency | Price, stock, shipping, returns |
| Product sold by quote only | Product needs a price, a review or an average rating. With none of these, skip it | | No special display without a price or reviews |
| Article, how-to, news | Article or BlogPosting | Nothing is required. Headline, author, dates and image are recommended | A clearer title, image and date |
| Page inside a category | BreadcrumbList | At least two levels | On desktop, the address becomes a path |
| Page where a video is the main thing | VideoObject | Name, thumbnail, upload date | Video results |
| Recipe | Recipe | Name, image | Recipe results |
| Forum where members reply | DiscussionForumPosting, QAPage | See Google's documentation | Discussion results |

Event listings are shown only in some countries, including the US, UK, Canada, Australia and India. Service has no special display. It does no harm and it isn't urgent.

## What no longer deserves your time

- **FAQPage:** Google stopped showing it in May 2026. FAQs on the page still help customers, and leaving the code there does no harm, but don't pay anyone to add it.
- **HowTo:** ended in 2023.
- **Course info, estimated salary, learning video, special announcement, vehicle listing, fact check:** ended in 2025.
- **“AI schema” or “GEO schema”:** there is no such thing. If someone quotes you a price for it, ask for the address of Google's documentation.

## Three lines not to cross

1. **If visitors can't see it on the page, don't put it in.**
2. **Don't make anything up.** Prices, reviews and awards must be real. If a review was given in return for a discount or gift, say so clearly on the page.
3. **Don't mark up reviews of your own company.** Google doesn't show stars for ratings a business publishes about itself on its own site. Embedding your Google Maps reviews doesn't change that.

Breaking the rules can bring a manual action, which removes your eligibility for special displays. In fields such as healthcare, the law may restrict customer reviews altogether. See `core/industries.en.md`.

## Templates

For the coach: fill in only what is in `site.json`, on the page or confirmed by the user. Delete the whole line for anything unknown and never leave brackets on the live site. Validate with Google's test before publishing.

**Shop** (fictional example)

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Bakery",
  "name": "Good Day Bread",
  "url": "https://example.com/",
  "image": "https://example.com/images/storefront.jpg",
  "telephone": "+1-503-555-0123",
  "priceRange": "$3–$14",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "12 Example Street",
    "addressLocality": "Portland",
    "addressRegion": "OR",
    "postalCode": "97205",
    "addressCountry": "US"
  },
  "openingHoursSpecification": [{
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
    "opens": "08:00",
    "closes": "18:00"
  }],
  "sameAs": ["https://www.facebook.com/example", "https://www.instagram.com/example"]
}
</script>
```

For a company without a shop, change `Bakery` to `Organization`, remove the opening hours and price range, and add a `"logo"`.

**Product**

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Handmade mug, 12 oz",
  "image": ["https://example.com/images/mug-12.jpg"],
  "description": "Use the description people can see on the page",
  "sku": "MUG-12",
  "brand": { "@type": "Brand", "name": "Little Island Pottery" },
  "offers": {
    "@type": "Offer",
    "url": "https://example.com/shop/mug-12",
    "price": "24.00",
    "priceCurrency": "USD",
    "availability": "https://schema.org/InStock"
  }
}
```

**Article**

```json
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "Can handmade mugs go in the dishwasher?",
  "image": ["https://example.com/images/mug-care.jpg"],
  "datePublished": "2026-12-01T09:00:00-06:00",
  "dateModified": "2026-12-20T15:00:00-06:00",
  "author": { "@type": "Person", "name": "Alex Island", "url": "https://example.com/about" }
}
```

**Path**

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "Mugs", "item": "https://example.com/shop/mugs" },
    { "@type": "ListItem", "position": 2, "name": "Handmade mug, 12 oz" }
  ]
}
```

## Where to put it

Go down this list and stop at the first one that works:

1. Fields the platform already has, such as product price, stock and shop details. Fill them in and the data is created for you.
2. An SEO plugin or app the platform recommends. Use only one. Two at once create duplicates.
3. Ask the web team to add it to the template so the data comes from your product records.
4. Paste it into “custom code” yourself. This suits company details that rarely change. **Don't paste product prices by hand,** because the next price change will be forgotten.

Don't leave two contradicting sets on one page.

## After adding it

1. Run Google's test again, then `page <address>`.
2. Use URL Inspection in Search Console to request indexing. One page is enough.
3. Check for errors after two to four weeks. No special display is normal too.

| Common error | How to fix it |
|---|---|
| Price written as `$1,200` | Use the number `1200` and put the currency in `priceCurrency` |
| Date written as `12/1/2026` | `2026-12-01`. If you give a time, add the time zone, such as `-06:00` |
| Image or link written as `/images/a.jpg` | Use the full address starting with `https://` |
| The whole block can't be read | Usually a missing quote or an extra comma, or an editor that turned straight quotes into curly ones |
| Doesn't match the page | The page is right. Change both together |
| Uses a type that has ended | No hurry to delete it, but don't add more |

## What to send the web team

> Please output Product and Offer (JSON-LD) from the product page template. Name, image, price, currency and stock should come from the product record and match the page. Output Organization on the home page and BreadcrumbList on pages inside a category. Please don't add ratings or anything that isn't on the page. When it's done, send screenshots of Google's Rich Results Test for three addresses.

## Exercises

The answers are for the coach. Let the user try first.

1. **A vendor says, “Add schema and your ranking will go up.”** No. It helps Google understand the content and may add detail to your result. It doesn't guarantee ranking.
2. **Our products are sold by quote only. Should we add Product?** Without a price or real reviews there is no special display, so it can wait. Clear specifications and a list of what you need for a quote are more useful.
3. **Can we put our 4.8 stars from Google Maps into the structured data on our own site?** No. It won't show, and it may break the rules.
4. **The test shows two Product items with different prices.** The theme and a plugin are probably each creating one. Keep the one that updates itself.

## Official documentation

- Types you can use https://developers.google.com/search/docs/appearance/structured-data/search-gallery | General rules https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- Company https://developers.google.com/search/docs/appearance/structured-data/organization | Shop https://developers.google.com/search/docs/appearance/structured-data/local-business | Article https://developers.google.com/search/docs/appearance/structured-data/article | Path https://developers.google.com/search/docs/appearance/structured-data/breadcrumb
- Product https://developers.google.com/search/docs/appearance/structured-data/product | Products you sell online https://developers.google.com/search/docs/appearance/structured-data/merchant-listing | Reviews https://developers.google.com/search/docs/appearance/structured-data/review-snippet
- Test https://search.google.com/test/rich-results

Adapted from seo-coach and claude-seo (MIT). See `CREDITS.en.md`.
