"""認出網站用什麼平台架的，以及哪些網址根本不是自己的網站。每個平台去哪裡改，寫在 core/platforms.md。"""
import re
from collections import Counter

# 自己架的系統放前面：WordPress 網站常會嵌入 Shopify 之類的按鈕，反過來很少
SIGNS = [
    ("WordPress", r"/wp-content/(?:themes|plugins|uploads)/|/wp-includes/"),
    ("SHOPLINE", r"shoplineapp\.com|shoplineimg\.com|myshopline\.com"),
    ("91APP", r"\b91app\.com|\b91mai\.com"),
    ("CYBERBIZ", r"cybassets\.com|cyberbiz\.(?:io|co)\b|CYBERBIZ_"),
    ("EasyStore", r"easystore\.(?:co|blue|pink)\b"),
    ("WACA", r"\bwaca\.(?:ec|net|store|shop)\b"),
    ("QDM", r"\bqdm\.(?:cloud|tw)\b"),
    ("meepShop", r"meepshop\.|meepcloud\."),
    ("Ghost", r"content=.Ghost \d"),
    ("Shopify", r"/cdn/shop/|Shopify\.theme|cdn\.shopify\.com/s/files|myshopify\.com"),
    ("Wix", r"static\.(?:wixstatic|parastorage)\.com"),
    ("Squarespace", r"static1?\.squarespace\.com|SQUARESPACE_CONTEXT"),
    ("Webflow", r"data-wf-site|website-files\.com"),
    ("Weebly", r"editmysite\.com"),
    ("Google Sites", r"sites\.google\.com/(?:view|site|[\w.-]+\.\w+)/|googleusercontent\.com/sitesv"),
    ("Blogger", r"blogger\.com/static|blogblog\.com|\.bp\.blogspot\.com"),
    ("GoDaddy", r"img1\.wsimg\.com"),
    ("Strikingly", r"strikinglycdn\.com"),
    ("Framer", r"framerusercontent\.com"),
    ("Jimdo", r"jimdo(?:site|free|static)?\.com"),
    ("Webnode", r"webnode\.\w+"),
    ("OpenCart", r"route=(?:product|common)/|catalog/view/(?:theme|javascript)/"),
    ("Magento", r"text/x-magento-init|/static/version\d+/frontend/"),
    ("Joomla", r"/media/(?:jui|system)/js/|option=com_content"),
    ("Drupal", r"/sites/(?:default|all)/(?:files|themes|modules)/|drupal-settings-json"),
]
PLUGINS = [("WooCommerce", r"/plugins/woocommerce/"), ("Yoast SEO", r"yoast-schema-graph|Yoast SEO (?:Premium )?plugin"), ("Rank Math", r"rank-math-schema|by Rank Math"),
           ("All in One SEO", r"aioseo-schema|All in One SEO"), ("SEOPress", r"/plugins/wp-seopress")]

# 開在別人平台上的一頁，不是自己的網站：不能改標題和版型，也不該去爬整個平台
BORROWED = [
    (("地圖或搜尋結果的連結", "a Google Maps or Google Search link"), r"maps\.app\.goo\.gl|goo\.gl|g\.page|g\.co|share\.google|(?:(?:maps|search|business)\.)?google\.TLD"),
    (("社群帳號", "a social media account"),
     r"(?:[a-z-]+\.)?facebook\.com|fb\.(?:com|me)|instagram\.com|threads\.(?:net|com)|tiktok\.com|youtube\.com|youtu\.be|(?:twitter|x)\.com|(?:[a-z]+\.)?linkedin\.com|(?:page\.|liff\.)?line\.me|lin\.ee|xiaohongshu\.com|xhslink\.com|dcard\.tw"),
    (("放連結的頁面", "a page of links"), r"linktr\.ee|portaly\.cc|lit\.link|bio\.site|beacons\.ai|heylink\.me|taplink\.cc"),
    (("購物或貿易平台上的賣場", "a store on a marketplace"),
     r"shopee\.TLD|ruten\.com\.tw|(?:(?:24h|shopping|seller)\.)?pchome\.com\.tw|pcstore\.com\.tw|momoshop\.com\.tw|(?:tw\.)?(?:bid|mall|buy)\.yahoo\.com|(?:tw\.)?coupang\.com|(?:tw\.)?carousell\.TLD|pinkoi\.com|(?:item\.)?rakuten\.TLD|myship\.7-11\.com\.tw|mall\.iopenmall\.tw|amazon\.TLD|ebay\.TLD"
     r"|minne\.com|creema\.jp|(?:[\w-]+\.)*(?:etsy|alibaba|taobao|tmall|1688|made-in-china|globalsources|taiwantrade)\.com"),
    (("訂位、外送、訂房或店家資訊平台上的頁面", "a page on a booking, delivery or business listing site"),
     r"inline\.app|ubereats\.com|foodpanda\.TLD|eztable\.com|gomaji\.com|booking\.com|agoda\.com|airbnb\.TLD|(?:tw\.)?trip\.com|tripadvisor\.TLD|klook\.com|kkday\.com"
     r"|yelp\.TLD|opentable\.TLD|doordash\.com|grubhub\.com|toasttab\.com|thumbtack\.com|angi\.com|houzz\.TLD|nextdoor\.com|tabelog\.com|(?:beauty\.)?hotpepper\.jp|(?:r\.)?gnavi\.co\.jp|jalan\.net"),
    (("人力銀行或文章平台上的頁面", "a page on a job site or blogging platform"), r"104\.com\.tw|1111\.com\.tw|medium\.com|vocus\.cc|matters\.town|note\.com|ameblo\.jp"),
]


def borrowed(host):
    """網址在別人的平台上時，傳回那是什麼（中文、英文）；自己的網站傳回空的。"""
    host = re.sub(r"^(?:www|m)\.|:\d+$", "", host.lower())
    return next((name for name, rx in BORROWED if re.fullmatch(rx.replace("TLD", r"[a-z.]{2,6}"), host)), ())


def detect(html):
    """傳回平台名稱，例如 "WordPress+WooCommerce+Yoast SEO"；認不出來傳回空字串。"""
    name = next((n for n, rx in SIGNS if re.search(rx, html)), "")
    return "+".join([name, *(n for n, rx in PLUGINS if re.search(rx, html))]) if name == "WordPress" else name


def most(names):
    """每頁各認一次，取最常見的。"""
    got = Counter(n for n in names if n).most_common(1)
    return got[0][0] if got else ""
