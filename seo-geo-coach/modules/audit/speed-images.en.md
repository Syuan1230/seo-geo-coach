# Speed, images and video

Read this when the site opens slowly, when images have no alt text, when you're unsure how to take or place photos, or when you want to show a product on video. Checked against Google's documentation on 2026-12-24.

## How much speed matters

- It decides whether people wait, and Google takes it into account. Speed won't save a page with the wrong content, but between two similar pages the faster one has an edge.
- The goal is that nobody leaves while waiting, not a score of 100. Once it's green, stop and spend the time on content.
- If someone tries to sell you something with “your site only scores 38”, look at **real-user** data first, as shown below, before paying.

## Measure it in three minutes

1. Open https://pagespeed.web.dev/ and paste your home page. Then test one important product page and one article.
2. Look at “Mobile” first, then desktop.
3. **The top half is data from real users** over the past 28 days. Go by this. The bottom half is a simulated test for finding causes, and its score changes every time.
4. Sites with few visitors don't get the top half. That's normal. Turn off Wi-Fi and open the page on your own phone. If you can see the main content within three seconds, it's fine.

| Measure | In plain words | Good | Poor | Usual cause |
|---|---|---|---|---|
| LCP | How soon the biggest piece of content appears | Within 2.5 s | Over 4 s | Huge home page image, slow host |
| INP | How soon something happens after a tap | Within 0.2 s | Over 0.5 s | Too many plugins, ads and chat widgets |
| CLS | Whether the page jumps around | 0.1 or less | Over 0.25 | No space reserved for images, banners that appear late |

## What to fix first

**You can do these yourself:**

1. Shrink and compress large photos (see the next section). This usually helps most.
2. Keep one image in the home page slider. Few people see the others, and each one has to be downloaded.
3. Remove plugins, widgets, pop-ups and tracking codes you don't use.
4. Load YouTube videos only when someone clicks. Many platforms have this option.

**Ask the web team to:**

- Load the large image at the top first and **not** lazy-load it. Lazy-load only the images people scroll down to.
- Create several sizes and WebP versions of images automatically, with width and height set.
- Turn on caching and a CDN, and move non-urgent scripts to the end.
- Reserve fixed space for ads and embedded content.

Wait at least four weeks after a change for real-user data to catch up. If your platform's theme is heavy by nature, do the first four and leave it there. Speed alone is no reason to change platforms.

## Before you upload a photo

| Use | Width | Target size |
|---|---|---|
| Full-width image | 1600–2000 pixels | Under 300 KB |
| Product and article photos | 1000–1200 pixels | Under 200 KB |
| Thumbnails | 400 pixels | Under 50 KB |

These are easy targets to remember, not Google rules.

1. Open https://squoosh.app, choose WebP at quality 75–80, resize to the width above and download. The image is processed on your own computer.
2. Convert HEIC files from an iPhone to JPG or WebP first. Many browsers can't open HEIC.
3. Give the file a descriptive name: `ceramic-mug-12oz.webp`, not `IMG_4821.jpg`. Files already on the site can stay as they are.
4. If your platform converts images for you, just upload a sharp JPG.

## Alt text

Alt text is read aloud to people who can't see the image, and it tells Google what the image shows. **Imagine describing the photo to someone on the phone in one sentence.**

| Image | Poor | Good |
|---|---|---|
| Product photo | `mug handmade mug best mug wholesale mug` | `Off-white handmade mug with a blue glaze ring around the rim` |
| Service photo | `photo1` | `Technician on a ladder cleaning the filter of a wall-mounted air conditioner` |
| Flow chart | `flow chart` | `How to book: choose a time, pay the deposit, get a confirmation text`, and write it in the body text too |
| Icon people can tap | `icon` | `Message us on WhatsApp`. Say what happens when it is tapped |
| Decorative line | `decorative line` | Leave it empty so screen readers skip it |

- Don't add keywords to every image. For ten photos of one product, write what is different in each.
- `audit` lists the pages that have none. Start with product pages and main services.

## Don't put text inside images

A menu, price list, specification table or set of rules made as one image is hard to read on a phone, and search engines and AI may not read it either. Keep the image and **write the same information as text on the page**. When a price changes, update both.

## Which photos to take

Real photos you took yourself are more convincing than stock photos, and nobody else has them.

- **Products:** front, side, close-up, held in a hand to show size, in use, and what's in the box.
- **Shop:** the view from the street, the entrance, seating and parking. Customers use this one to find you.
- **Services:** the work being done, the tools, and before and after from the same angle.
- **Team:** the people customers will really meet, with their names and what they do.

Stand near a window, wipe the lens and clear the background. If customers, children, license plates or homes are in the picture, get permission or crop them out. Phone photos record where they were taken, so if you work from home, remove the location before uploading.

## Can you use AI-generated images?

- Yes, for illustrations, diagrams and backgrounds.
- **Not** to stand in for the real product, dish, finished work, venue or staff. When customers get something different, you get returns and bad reviews, and it may count as misleading advertising.
- For products listed with Google Merchant Center, AI-generated images must keep the “made with AI” tag stored in the file.
- People soon notice when a whole site uses the same style of AI image. Use real photos on the main pages at least.

## Video

- It doesn't have to look professional. Thirty seconds showing how to use it, how to install it or how to find the shop is very helpful.
- Upload it to YouTube and place it on the related page, with a heading above and three to five sentences of key points below, so people who can't play it still understand.
- To appear in Google's video results, a page should be about that one video. A video on a product page still helps customers but is less likely to appear on its own.
- Use a question customers ask as the YouTube title. Put the main point and your website address in the first two lines of the description, and add captions and chapters. Make sure text on the thumbnail is readable on a phone.
- When a price or specification in the video goes out of date, update the description and put the date on the page.

## Exercises

The answers are for the coach. Let the user try first.

1. **The simulated test scores 42, but all three real-user measures are green. Do you need to act?** No hurry. Go by real users.
2. **The home page image is 6 MB. What's the first step?** Resize it to 1600–2000 pixels and convert it to WebP. That usually removes more than 90% of the size.
3. **A photo shows the owner at the shop door holding a fresh loaf. What is the alt text?** For example, “The owner at the shop door holding a freshly baked loaf”. Don't squeeze in “best bakery in Portland”.
4. **The menu is only a photo.** Keep the photo and list the items and prices as text on the same page.

## Official documentation

- Images https://developers.google.com/search/docs/appearance/google-images | Video https://developers.google.com/search/docs/appearance/video | Page experience https://developers.google.com/search/docs/appearance/page-experience
- Thresholds https://web.dev/articles/vitals | Speed test https://pagespeed.web.dev/ | Labeling AI images https://support.google.com/merchants/answer/14743464

Adapted from seo-coach and claude-seo (MIT). See `CREDITS.en.md`.
