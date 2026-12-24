# When something like this happens

Read only the section that matches what the user describes. Each one finds out what happened first and changes things second, one step at a time. It covers only what affects being found on Google or by AI. The official pages were checked on December 24, 2026, and the links are at the end.

## Traffic or rankings suddenly dropped

1. **Ask first, one question at a time:** Which day did it start? The whole site, or a few pages? What changed around then, for example a redesign, new hosting, new addresses or deleted pages?
2. **Confirm the drop is real:** Ask the user to export Performance from Search Console and run `gsc`. It compares each 28 days with the 28 before and with last year, and points to the week with the biggest fall. If there is no Search Console, set it up today, because data starts on the day you add the site.
3. **Judge by what you see:**

| What you see | Suspect first | Do next |
|---|---|---|
| Many pages fell together, impressions and clicks | The site is down, set to stay out of search, hacked or penalized | Run `audit`, then check Pages, Security issues and Manual actions in Search Console |
| Impressions steady, fewer clicks | Titles changed, or the results page now has AI answers, maps or ads | Search for it in a private window and look |
| Only a few pages fell | Those pages were changed or deleted, or someone answers better | Open the pages that now rank first and compare who answers faster |
| A slow decline over months | Out-of-date content or less demand | Check the main terms in Google Trends, then choose which pages to update |
| It drops at the same time every year | Low season | Nothing to fix |

4. **If the site itself is broken, have the web team fix that before you look at search:**
   - It won't open: a short outage usually has no lasting effect. If errors go on, Google slowly drops the pages, so ask for the date it will be fixed.
   - Search Console shows a security issue, or `site:yourdomain` lists pages you didn't make: the site may have been hacked. Once the **whole site** is clean and the fake pages return 404 or 410, choose Request review. It takes several days to weeks. Don't send it again while you wait.
5. **When the date matches a Google update:** Check the dates at https://status.search.google.com/summary. Wait at least a week after it finishes, then compare the week after with the week before it began.
   - A small move, such as position 2 to 4, needs no big change. Review the whole site only when many terms fall from around 4 to the twenties or thirties.
   - An update isn't a penalty. Google compared everyone again. Don't rush to change titles or addresses, or delete lots of pages. Deleting content is the last resort.
   - Improvements can show in days or take months, and nobody can promise the old position back.

Core updates in 2026: March 27 to April 8, May 21 to June 2, November 10 to 24, and December 2 to 18. A spam update also ran on December 8 and 9. Google has announced another for January 2027, about how fresh content is and how well it answers longer questions.

## Redesigning, changing platform or changing domain

**Before you start**

1. Run `audit` to keep a record. It saves each page's address, title, description and length, so you can compare later. Export the Pages report from Search Console too.
2. Change one thing at a time. Keep a new domain, a new platform and a new design apart if you can. Otherwise nobody can tell what went wrong.
3. Keep the addresses if you can. If you can't, make a list that sends each old address to the new page with the **closest content**. Don't send everything to the home page. Google treats those pages as gone.
4. Ask the web team to put a password on the test site. Avoid launching in high season.

**Launch day**

1. Check that the setting that hides the site from search engines is off. This is the most common accident.
2. Set 301 redirects from the old addresses straight to the final page, with no detours.
3. Run `moved`. It takes the list from before the redesign and shows where each old address goes now: still fine, right page, home page or broken.
4. Submit the sitemap again, and check that the codes for Search Console and analytics are still there.
5. Run `audit` and compare with before.

**Afterwards**

- Rankings often move around for a few weeks. Look at Search Console weekly for the first month.
- After a domain change, use the Change of Address tool in Search Console's settings. You don't need it for http to https, www or folder changes.
- Keep the redirects for at least a year, and for good if you can. Keep renewing the old domain too, or someone else may buy it.

## Google can't find a new site or page

1. **The whole site is missing:** Search Google for `site:yourdomain`. If the home page isn't there, run `audit` and look at “Page is set to stay out of search” and robots.txt first. `platforms.en.md` says where each platform keeps the switch.
2. **One page is missing:** Paste its address into URL Inspection at the top of Search Console, then choose Request indexing. It usually takes a day to two weeks and isn't guaranteed. Pressing it again doesn't speed it up.
3. **Read Google's reason:**
   - “Crawled - currently not indexed”: Google saw it and didn't think it was needed. Usually there is too little on it, or it is too close to another page. Add something nobody can copy.
   - “Discovered - currently not indexed”: Google knows about it but hasn't looked. Link to it from the home page or a related page, and check that it is in the sitemap.
   - “Duplicate”, “Alternate page” and “Page with redirect” are usually normal.
4. A site with fewer than 500 pages doesn't need to watch that report. The home page and main pages being indexed is enough. Don't buy “instant indexing” services.

## Several branches

- **Google Business Profile:** One for each location, with the same name and main category. Don't add the area or words like “best”. The name must match the sign.
- **Website:** One page for each branch with its own address, phone, hours, parking, real photos and anything only that branch offers. Copying one page and swapping the place name doesn't help customers and may count as spam.
- **Title:** Include the area and what you do, for example “Custom cakes in [area] | [shop name]”.
- **You visit customers and have no shop:** Hide the address in the profile and set a service area. You don't need a near-identical page for every town.
- **Clinics and practices:** The practice has one profile. Doctors and lawyers who see clients themselves can have their own.
- Record each branch in `company-facts.md`, so the website, profiles and social media agree.

## No website yet

Run `setup --no-site --company NAME` first. It creates the folder and a blank company facts form, and lessons can start.

1. **Customers come to you, or you go to them:** Begin with a free Google Business Profile. Filling in the name, category, phone, hours, photos and services helps sooner than rushing a website.
2. **You only sell online:** You can't have a Business Profile. Write good product descriptions on the marketplace or social account you already use. You can move the text to a website later.
3. **Take lessons 1, 2 and 3 as normal,** with “what goes on the first page” as the exercise. One page is enough to begin: what you sell, to whom, where, the price or how you price, photos, and how to get in touch.
4. **Ask four things before you choose a platform:** Can I edit the title and description of each page? Can I use my own domain? Can I set redirects? Can I take my content with me if I leave? Buy the domain in the company's name.
5. When the site is live, run `setup ADDRESS --folder ORIGINAL-FOLDER` and your progress carries on.

**If you only have a Facebook Page or Instagram,** treat it as your first web page. Make the account public, put what you do in the name next to the business name, and use the bio for where you are, what you sell and how to buy. Write prices, times and how to book as text in a pinned post. Google and AI can't see messages or stories.

**If you only have a marketplace store,** see “Selling on a marketplace without your own site” in `modules/audit/shop.en.md`.

## A one-page website

Ask the user to click the menu items and watch the address bar:

- **The address changes:** There is more than one page, but the home page code doesn't link to the others, so the tool can't find them and Google may not either. Check those pages with `page ADDRESS`, then ask the web team to make the menu ordinary links (`<a href>`) and add a sitemap.
- **The address stays the same, or only gains something like `#services`:** This really is a one-page website. Google Search generally doesn't treat the part after `#` as another page.

**One page is enough** when most customers come through a recommendation, your sign or the map, and only want to check what you do, where you are and how to reach you. Use lessons 1, 2, 3 and 5 on the parts of that page.

**Split it** when customers use different searches to find you, such as “AC installation”, “AC cleaning” and “AC not cooling”. One page has one title, so it can hardly answer all three. To split it:

1. List the services people search for separately. For each one you should be able to say who it suits, what is included, how you price it, how long it takes, one real job and the questions people ask. If you can't yet, leave it on the home page.
2. Start with the one that earns the most or gets the most questions. One page at a time.
3. Keep the home page address. Leave two or three sentences about each service there and link to the new page. Point the menu at it too, instead of only scrolling. Don't keep the details in both places.
4. Don't add pages that only swap the place name, such as “AC cleaning Beaverton” and “AC cleaning Gresham”.
5. When a page goes live, run `change`, submit the address in Search Console and look again after 30 days.

**If you sell from a single page,** show the business name, address, a phone number someone answers and how returns work. Don't use fake countdowns or reviews.

## You took over a website and can't see Search Console or the Business Profile

1. **Search Console:** If you can edit the site or its DNS, you can verify yourself as an owner without waiting for the last person.
2. **Google Business Profile:** Choose Request ownership on the profile. The current owner has 3 days to answer. If they don't, you can usually verify it yourself, and you can appeal a refusal.
3. Make a company account the owner of both. Suppliers are only users.
4. Run `setup` to see where things stand, then use `modules/vendor/guide.en.md` for the handover from the previous company.

## Someone copied your content

1. Search for an unusual sentence from your page in quotation marks to see who uses it.
2. If they rank below you, it is usually not worth your time. Add newer facts only you have.
3. If they rank above you, write first and ask them to remove it, with your address and date. If they ignore you, use Google's copyright removal form. Only the rights holder can file it.
4. A dealer using your catalog text isn't copying. Ask them to rewrite part of it and link to your product page.

## Official pages

- Traffic drops https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops, core updates https://developers.google.com/search/docs/appearance/core-updates
- Site moves https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes, Change of Address https://support.google.com/webmasters/answer/9370220
- Page indexing report https://support.google.com/webmasters/answer/7440203, security issues https://support.google.com/webmasters/answer/9044101
- Business Profile rules https://support.google.com/business/answer/3038177, requesting ownership https://support.google.com/business/answer/4566671
- Copyright removal https://support.google.com/legal/troubleshooter/1114905
- `#` in addresses https://developers.google.com/search/docs/crawling-indexing/url-structure
