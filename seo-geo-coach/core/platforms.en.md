# Where to change things on each platform

The tool prints the platform when it checks a website and saves it as `platform` in `site.json`. Once you know it, **read only that section**, explain the path in the user's words, and change one field at a time.

Paths come from each platform's official help, checked on December 24, 2026. Menus get renamed. **If something isn't there, ask the user for a screenshot instead of guessing button names**, and follow the newer path when you find one.

## True on every platform

- **Titles and descriptions can change at any time.** No redirect is needed. Save, and on some platforms publish too.
- **Don't change addresses casually.** People have linked to and saved the old ones. If you must, set a 301 redirect from old to new. On most platforms it only works once the old address no longer opens.
- **Leave the keywords field empty.** Google ignores it. Spend the time on titles and text.
- **The sitemap is usually automatic**, normally at `address/sitemap.xml`. Just submit it once in Search Console.
- **The theme usually outputs structured data.** Test with https://search.google.com/test/rich-results first. If it is already there, don't paste a second copy.
- **Before you change a theme, code or DNS,** duplicate it or take a screenshot of the current settings, and ask the user.
- Nobody needs to change platform for SEO. If the main pages open and the titles and text can be edited, you can start.

## SHOPLINE

| Change | Where |
|---|---|
| Product | Products & Categories > Products > Edit > Search Engine Optimization tab: title (up to 55 characters), description (up to 230), SEO-friendly URL |
| Category | Products & Categories > Categories > Edit, at the bottom |
| Home page | Online Store Design > Pages > Edit beside Home > SEO Settings |
| Other pages | Online Store Design > Pages > Edit > Design > SEO Settings. Pages made in SHOP Builder have an SEO icon on the left, where the Searchable switch controls indexing |
| Image alt text | Products > Edit > Images. For images in the description, turn on Edit Image Alt Tag |
| Redirect | Settings > Domain Settings > 301 Redirect. If it's missing, install “301 Redirect” from the App Store. Excel import is available |
| Search Console | Settings > Basic Settings > Third Party Domain Tools. Paste only the code between the quotation marks in `content="…"` |

Product structured data depends on the plan. It is automatic on e-Commerce. Premium, O2O and Enterprise need the “Structured Data SEO” app.

## CYBERBIZ

| Change | Where (menus are in Chinese) |
|---|---|
| Product | 商品 > 所有商品 > the product > 設定 > SEO 設定 |
| Product group | 商品 > 商品自訂分類 > 編輯群組 > Meta Tag 設定 |
| Home page and whole site | 網站外觀 > 套版主題管理 > 網站設定 > 公司品牌, or 全站設定 on drag-and-drop themes |
| Blog | 網站外觀 > 部落格管理 > the blog > edit the article |
| Image alt text | Right-click the image in the product description editor > 影像屬性 > 替代文字 |
| Redirect | 管理中心 > 網站轉址. The old address must already return 404, and it can take a day. Excel import is available |
| Search Console | Paste the HTML tag into `theme.liquid` under 網站外觀 > 套版主題管理 > CSS/HTML 編輯器. This edits code, so ask support if you aren't comfortable |

## EasyStore

| Change | Where |
|---|---|
| Products, collections, pages, articles | Open the item, scroll to the bottom and click Edit website SEO. You can change the address and the description (up to 255 characters) |
| Home page | Channels > Online Store > Pages > Home, also at the bottom |
| Search Console | With your own domain: Channels > Online Store > Domain settings > Edit, then add a TXT record. Otherwise install the Google Search Console extension |

## 91APP, WACA, QDM, meepShop and other platforms

No complete public instructions were found for these, so don't invent a path. Ask the user to look in the admin area for **SEO, search engine, meta, page title, description, permalink or alt text** and send you a screenshot. If they can't find it, they can send this to support:

> Hello, I'd like to edit my website's SEO settings. Where in the admin area can I change these, and are there plan limits?
> 1. The page title and description for the home page, products, categories and articles
> 2. Image alt text
> 3. 301 redirects after an address changes
> 4. The Google Search Console verification code, and the sitemap address
> 5. Keeping a single page out of search engines

After QDM's update on October 9, 2026, the home page's SEO title can be set separately.

## Shopify

| Change | Where |
|---|---|
| Product, collection | Open it > the pencil at Search engine listing: Page title (up to 70 characters), Meta description (up to 160), URL handle |
| Page, blog post | Online Store > Pages > the page > Edit website SEO |
| Home page | Online Store > Preferences > Social sharing image and SEO |
| Image alt text | Products > the image > Edit alt text |
| Redirect | Content > Menus > URL redirects > Create URL redirect. The old address must already be broken. CSV import is available |
| Keep out of search | Set a product to Unlisted. For pages and posts, set the metafield `seo.hidden` to `1` |

`robots.txt` is already set up and rarely needs a change.

## WordPress and WooCommerce

WordPress has no description field for each page, so you need an SEO plugin. **Install only one.** Two at once output two sets of tags. The tool tells you which one is active.

| Change | Where |
|---|---|
| Yoast: pages, posts, products | In the editor, open Search appearance in the Yoast panel: SEO title, meta description, slug |
| Yoast: home page | Yoast SEO > Settings > Content types > Homepage. With a static home page it links you to that page |
| Rank Math | The Rank Math icon at the top right of the editor > General > Edit Snippet |
| Image alt text | Click the image on the page. Editing the Media Library alone doesn't update images already placed in posts |
| Whole-site switch | Settings > Reading > “Discourage search engines from indexing this site” must be **unticked**. New websites often forget this one |
| Address format | Settings > Permalinks. Choose Post name on a new site. Don't change it on a site that already gets traffic |
| Redirect | Redirections in Rank Math, Yoast Premium, or the free Redirection plugin |

Back up before you update plugins or themes. WooCommerce products use the same SEO plugin.

## Wix

| Change | Where |
|---|---|
| One page | Pages & Menu in the editor > More Actions beside the page > SEO basics: title tag, meta description, Let search engines index this page |
| Products, posts, many at once | Dashboard > SEO & GEO > Tools and settings > SEO Settings > Edit by page type |
| Structured data | Advanced in the same panel > Structured data markup. Look at the defaults before you add any |
| Redirect | SEO & GEO > Tools and settings > URL Redirect Manager |
| Search Console | SEO & GEO > Tools and settings > Site Verification. Needs a paid plan and your own domain |

Changes go live only after you publish.

## Squarespace

| Change | Where |
|---|---|
| Pages, posts, products | Pages > the settings icon beside the page > SEO tab: SEO Title, SEO Description |
| Home page | SEO/AI Visibility panel > SEO Settings > Home |
| Redirect | Developer Tools > URL mappings, one per line: `/old -> /new 301`. Delete or disable the old page first |

## Webflow

- Pages and CMS collections: Pages > page settings > SEO settings. On a collection, use Add field to pull in each item's name.
- Redirects: Site settings > Publishing > 301 redirects.
- Publish again after any change.

## Google Sites, Blogger and GoDaddy

- **Google Sites:** There is no description field for each page, so the page name, first heading and opening two sentences matter most. Open the arrow beside Publish > Publish settings and check that “Request public search engines to not display my site” is off. Consider another platform once the business grows.
- **Blogger:** Under Settings > Privacy, turn on Visible to search engines. Under Settings > Meta tags, enable search description, and each post then shows a Search Description field. Set the address with Permalink before you publish.
- **GoDaddy Websites + Marketing:** Website builder > SETTINGS > SEO Settings, or Marketing > SEO.

## Sources

SHOPLINE https://support.shoplineapp.com/hc/en-us/articles/205465565, CYBERBIZ https://help.cyberbiz.io/ec/website-management/seo/seo-guide/, EasyStore https://support.easystore.co/en/article/edit-website-seo-mjks4d/, Shopify https://help.shopify.com/en/manual/promoting-marketing/seo, Yoast https://yoast.com/help/, Rank Math https://rankmath.com/kb/seo-meta-tags/, Wix https://support.wix.com/en/article/customizing-your-seo-settings-1420929, Squarespace https://support.squarespace.com/hc/en-us/articles/206016198, Webflow https://help.webflow.com/hc/en-us/articles/33961237278611, Google Sites https://support.google.com/sites/answer/6372880, Blogger https://support.google.com/blogger/answer/41373, GoDaddy https://www.godaddy.com/help/improve-my-websites-seo-20110
