"""從公開頁面的原始碼認出網站用什麼平台架的。每個平台去哪裡改，寫在 core/platforms.md。"""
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


def detect(html):
    """傳回平台名稱，例如 "WordPress+WooCommerce+Yoast SEO"；認不出來傳回空字串。"""
    name = next((n for n, rx in SIGNS if re.search(rx, html)), "")
    return "+".join([name, *(n for n, rx in PLUGINS if re.search(rx, html))]) if name == "WordPress" else name


def most(names):
    """每頁各認一次，取最常見的。"""
    got = Counter(n for n in names if n).most_common(1)
    return got[0][0] if got else ""
