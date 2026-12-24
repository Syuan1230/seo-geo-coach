"""全站檢查：找出公開頁面，逐頁檢查，並和上次結果比較。適用任何網站，不綁平台與語言。"""
import gzip
import html as htmllib
import json
import os
import re
import socket
import ssl
import time
import urllib.error
import urllib.request
from collections import Counter
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from datetime import datetime, timedelta
from fnmatch import fnmatch
from functools import lru_cache
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

import platforms
import store
from i18n import both, listed, t, tr
from textkit import count_words, language, parse, parse_robots, risky, robots_allows

UA = "seo-geo-coach/1.0 (site owner audit)"
MAX_PAGES = 300
UNFINISHED = "audit-unfinished.json"
BOTS = [("Googlebot", ("Google 搜尋與 AI 回答", "Google Search and AI answers")), ("Bingbot", ("Bing 與 Copilot", "Bing and Copilot")), ("OAI-SearchBot", ("ChatGPT 搜尋", "ChatGPT search")),
        ("PerplexityBot", ("Perplexity 搜尋", "Perplexity search")), ("Claude-SearchBot", ("Claude 搜尋", "Claude search")),
        ("GPTBot", ("OpenAI 模型訓練", "OpenAI model training")), ("ClaudeBot", ("Anthropic 模型訓練", "Anthropic model training")), ("Google-Extended", ("Gemini 訓練與引用控制", "Gemini training and grounding control"))]
FILES = re.compile(r"\.(?:pdf|jpe?g|png|gif|webp|avif|svg|ico|zip|rar|docx?|xlsx?|pptx?|mp4|mp3|css|js|json|xml|gz|txt|woff2?)$", re.I)
NOISE = re.compile(r"(?:^|&)(?:sort|order|filter|utm_\w+|s|sid|session\w*|lang|return\w*|add-to-cart|replytocom|share|print)=|(?:&.*){3}", re.I)
PAGED = re.compile(r"/page/\d+|(?:^|[?&])(?:page|paged|p)=\d+", re.I)
SMALL = {0: ("連線失敗", "no connection"), 408: ("太久沒有回應", "took too long to answer"), 495: ("安全憑證有問題", "certificate problem")}
REFUSED = (401, 403, 406, 418, 429, 999)
# 防護系統的「請稍候」頁面，狀態碼可能是 200 或 503
CHALLENGE = re.compile(r"<title>\s*(?:Just a moment|Attention Required! \| Cloudflare|Access Denied|DDoS-Guard|Checking your browser|Vercel Security Checkpoint|Robot Check|Security Check(?:point)?\b|Human Verification|Request Rejected|請稍候\.\.\.|請稍等)|_Incapsula_Resource|cf-browser-verification|sgcaptcha|sucuri_cloudproxy_js|/_vercel/challenge", re.I)

UTIL = re.compile(r"/(?:cart|basket|checkout|log-?in|log-?out|sign-?(?:in|up)|register|(?:my-?)?account|members?|search|sitemap|wp-login|feed|wishlist|password|privacy(?:[-_]?policy)?|(?:terms|conditions)(?:[-_](?:of|and|&)[-_]\w+)*|cookies?(?:[-_]policy)?|polic(?:y|ies)|disclaimer|legal(?:[-_]notice)?|隱私權?(?:政策|條款|聲明)?|會員(?:登入|條款|中心)|購物車|結帳|(?:服務|使用)條款)(?:\.\w+)?(?:/|$)|route=(?:account|checkout)/", re.I)
LIST = re.compile(r"/(?:category|categories|collections?|tags?|archives?|authors?|topics?|labels?|product[-_](?:category|tag|list)|SalePageCategory|商品分類|產品分類)(?:/|$)|/page/\d+|route=product/category"
                  r"|/(?:products?|items?|goods|shop|store|blogs?|news|posts?|articles?|videos?|downloads?|portfolio|projects|works|gallery|產品|商品|最新消息|部落格|文章)/?(?:index\.\w+)?$", re.I)
PRODUCT = re.compile(r"/(?:products?|items?|goods|sale[-_]?page|product[-_]\w+|shop/p|產品|商品)/[^/]+|/product\w*\.\w+\?.|route=product/product", re.I)
ARTICLE = re.compile(r"/(?:blogs?|news|posts?|articles?|columns?|journal|stories|insights?|knowledge|magazine|case-stud(?:y|ies)|文章|部落格|專欄|最新消息)/[^/]+|/\d{4}/\d{1,2}/", re.I)
FORM = re.compile(r"contact|inquir|enquir|booking|reserv|appointment|聯絡|聯繫|联系|詢價|預約|訂位|問い合わせ", re.I)
JOB = re.compile(r"career|jobs?\b|recruit|hiring|徵才|人才|招募|採用", re.I)
LEFTOVER = re.compile(r"lorem ipsum|\b(?:your text here|add your (?:own )?text|sample page|just another wordpress site|copy of [\w-]+|welcome to wordpress\. this is your first post|it all begins with an idea|i['’]m a paragraph\. click here)|pair text with an image to focus on|share information about your brand with your customers|describe a product, make announcements"
                      r"|這是(?:一個)?範例頁面|範例(?:文字|頁面)|請在此輸入|在此輸入(?:文字|內容)|第一個區塊|首頁用資料|我是(?:一個)?段落。|按一下(?:這裡|此處)(?:即可)?(?:新增|編輯)|文字搭配圖片，以便強調特定商品|和顧客分享品牌資訊、描述商品|ここにテキスト|サンプルページ|ダミーテキスト", re.I)
GENERIC = re.compile(r"(?:home ?page|home|index|welcome|untitled(?: page)?|new page|hello world!?|document|page ?\d*|首頁|未命名(?:頁面)?|歡迎(?:光臨)?|無標題文件|トップ(?:ページ)?|ホーム)$", re.I)
# 單獨當標題時，看不出是哪一家、在講什麼的欄位名稱
SECTION = re.compile(r"(?:關於(?:我們|本店)?|(?:公司|品牌)(?:簡介|介紹|故事)|服務(?:項目|介紹|內容)?|(?:產品|商品|作品|房型|課程|團隊|環境)(?:介紹|列表|一覽|集)?|最新消息|常見問題|聯[絡繫](?:我們|資訊)?|交通(?:資訊|方式|位置)?|菜單|價目表|收費(?:標準|方式)?|案例(?:分享)?|"
                     r"about(?: us)?|(?:our )?(?:services?|products?|team|story|work|menu|rooms)|contact(?: us)?|faqs?|news|gallery|portfolio|pricing|location|会社(?:概要|案内)|お問い合わせ|サービス|製品(?:情報|紹介)?|よくある質問|アクセス)$", re.I)

LEGAL = re.compile(r"股份有限公司|有限公司|公司|企業社|商行|工業|企業|實業|国際|國際|株式会社|有限会社|[\s,.]*\b(?:co|ltd|limited|inc|llc|corp|corporation|company|gmbh)\b\.?", re.I)

# 公司自己的年資和成立年份。講的是某個人、某家分店或徵才條件時不算
YEARS = [r"(?<![\d.])(\d{1,3})\+? ?years?(?:['’])?(?: of)?(?: [a-z-]+){0,2} (?:experience|expertise|history)", r"(?<![\d.])(\d{1,3})\s*(?:多|餘|幾)?\s*年(?:以上)?的?[^\s，。、\d]{0,4}(?:經驗|歷史|資歷)", r"(?<![\d.])(\d{1,3})\s*年(?:以上|余り)?の[^\s、。\d]{0,4}(?:経験|実績|歴史)"]
FOUND = "(?:成立|創立|創業|創辦|創始|設立)"
FOUNDED = [r"\b(?:established|founded|est\.?)(?: in)? ((?:18|19|20)\d\d)\b", r"\b(?:in business|(?:owned|run|operat\w+|serving|trusted|making|crafting|manufactur\w+|producing|open)\b[^.\n]{0,40}) since ((?:18|19|20)\d\d)\b", r"^since ((?:18|19|20)\d\d)$",
           FOUND + r"(?:於|于)?\s*(?:西元)?\s*((?:18|19|20)\d\d)", r"((?:18|19|20)\d\d)\s*年" + FOUND, FOUND + r"(?:於|于)?\s*民國\s*(\d{2,3})", r"民國\s*(\d{2,3})\s*年" + FOUND]
PERSON = re.compile(r"醫師|醫生|院長|主任|師傅|老師|講師|教授|教練|律師|會計師|建築師|設計師|顧問|技師|主廚|創辦人|執行長|經理|先生|小姐|需|須|要求|徵|\b(?:Dr|Mr|Ms|Mrs|he|she|his|her|combined|doctor|chef|coach|teacher|instructor|attorney|lawyer|founder|CEO|director|manager|designer|therapist|trainer|required|minimum|candidate|applicants?)\b", re.I)
BRANCH = re.compile(r"分公司|子公司|分店|門市|分部|新廠|[一二三四五六]廠|工廠|廠房|廠區|辦事處|部門|中心|據點|基金會|協會|校區|院區|分校|分院|展示間|支店|工場|年" + FOUND + r"[^，。\s]*[廠店]|\b(?:branch|factory|plant|warehouse|showroom|subsidiary|division|department|second|new) ", re.I)

PHONE = re.compile(r"(?<![\w.-])(?:\+?886[\s()-]{0,3}|\(?0)\d(?:[\s()-]{0,2}\d){7,9}(?![\d-])|(?<![\w.-])\+\d{1,3}[-\s.()]{1,2}\d[\d\s().-]{6,14}\d(?!\d)|\(\d{3}\) ?\d{3}-\d{4}|(?<![\d-])\d{3}-\d{3}-\d{4}(?![\d-])")
ADDRESS = re.compile(r"(?:[\u4e00-\u9fff]{1,3}[市縣])?[\u4e00-\u9fff]{1,3}[區鄉鎮市][\u4e00-\u9fff\d ]{1,16}(?:路|街|道|段|巷|弄|村|里|鄰)[^\n，。;；]{0,16}?\d+(?:[之-]\d+)?\s?號|\b(?!(?:19|20)\d\d )\d{1,5} [A-Z][\w.' -]{2,30} (?:St|Street|Ave|Avenue|Rd|Road|Blvd|Boulevard|Ln|Lane|Dr|Drive|Way|Hwy|Pl|Place|Sq|Square)\b|〒\s?\d{3}-\d{4}")
HOURS = re.compile(r"(?:營業|開放|門診|看診|診療|服務|營運)時[間段]|入住(?:時間)?[^\n]{0,6}\d{1,2}|\bcheck[- ]?in\b[^\n]{0,12}\d|公休|休館|全年無休|24 ?小時(?:營業|開放|服務|看診|急診)|営業時間|定休日|\b(?:opening|business|store|office) hours\b|\bhours:|\b(?:mon|monday|tue|tuesday|daily)\b[^\n]{0,20}\d{1,2}(?::\d{2})? ?(?:am|pm|[-–~])|\d{1,2}[:：]\d{2}\s*(?:am|pm)?\s*[-–—~～至到]\s*\d{1,2}[:：]\d{2}|\d{1,2}(?::\d{2})? ?[ap]\.?m\.?\s*(?:to|until|till|[-–—~])\s*(?:\d{1,2}(?::\d{2})? ?[ap]\.?m|noon|midnight|late)|\bopen 24 hours|\b24/7\b", re.I)

WHO = {"self": ("自己", "You"), "dev": ("網站公司", "Web team"), "both": ("一起", "Together")}
# 規則：優先度、標題、為什麼、怎麼改、誰做、對應課程
RULES = {
    "HTTP": (1, ("頁面打不開", "Page does not open"), ("搜尋引擎和訪客都看不到這頁。", "Neither search engines nor visitors can see this page."),
             ("先用瀏覽器確認，再請網站公司修好，或從 sitemap 移除。", "Check it in a browser, then ask the web team to fix it or remove it from the sitemap."), "dev", 7),
    "NOINDEX": (1, ("頁面設定成不收錄", "Page is set to stay out of search"), ("這頁不會出現在搜尋結果。", "This page will not appear in search results."),
                ("確認是不是故意的。不是的話，在網站後台取消「不要讓搜尋引擎收錄」。", "Check whether this is intended. If not, turn off the setting that hides the page from search engines."), "dev", 7),
    "BOT": (1, ("robots.txt 擋住搜尋型爬蟲", "robots.txt blocks a search crawler"), ("對應的搜尋或 AI 工具可能看不到網站。", "That search engine or AI tool may not see your website."),
            ("請網站公司確認是否故意。", "Ask the web team whether this is intended."), "dev", 8),
    "HTTPS": (1, ("網站沒有全部使用 HTTPS", "Website does not fully use HTTPS"), ("瀏覽器會警告「不安全」，客人不敢填表或付款。", "Browsers warn that the site is not secure, so people avoid forms and payments."),
              ("請網站公司開啟 SSL 憑證，並把 http 網址自動轉到 https。", "Ask the web team to turn on an SSL certificate and send http addresses to https."), "dev", 7),
    "EMPTY": (1, ("頁面幾乎沒有內文", "Page has almost no text"), ("只有標題，沒有內容可以排名或被 AI 引用。", "There is a title, but nothing to rank or for AI to cite."),
              ("照寫作流程補上內文；不需要這頁就移除。", "Write the page, or remove it if nobody needs it."), "self", 3),
    "JS": (1, ("內容要靠程式載入", "Content only loads through scripts"), ("部分搜尋和 AI 爬蟲讀不到程式載入的文字。", "Some search and AI crawlers cannot read text that scripts load."),
           ("先用瀏覽器確認頁面有內容，再請網站公司改成直接輸出文字。", "Check in a browser that the page has content, then ask the web team to put the text in the HTML."), "dev", 8),
    "RISK": (1, ("說法有風險", "Risky wording"), ("可能違反規定、造成客訴，或拿不出證明。", "It may break a rule, cause complaints, or be impossible to prove."),
             ("先找證據，再照公司資料裡的安全寫法修改。", "Find the evidence first, then use the safe wording in your company facts."), "self", 2),
    "MUST": (1, ("看不到法規要求寫的資料", "Information the law requires is missing"), ("主管機關會抽查網站，缺了可能被罰；客人也用它確認你合法。", "Regulators check websites and can fine you. Customers also use it to see that you are licensed."),
             ("照執照上的字抄，寫在頁尾，讓每一頁都看得到。沒有執照就先問主管機關。", "Copy it exactly from your license into the footer so that every page shows it. If you have no license, ask the authority first."), "both", 2),
    "CONFLICT": (1, ("公司數字互相矛盾", "Company figures disagree"), ("客人會起疑，AI 也可能引用錯的版本。", "Customers lose trust, and AI may cite the wrong one."),
                 ("向公司確認後，全站統一。", "Confirm the right figure, then use it on every page."), "self", 2),
    "CONTACT": (1, ("看不到電話、地址或營業時間", "Phone, address or hours are missing"), ("附近的客人最想知道這些；只放在圖片裡，手機不能點、Google 和 AI 也讀不到。", "Nearby customers look for these first. Inside an image, phones can't tap them and Google and AI can't read them."),
                ("用文字寫在頁尾或聯絡頁，和 Google 商家檔案一模一樣。到府服務、沒有店面的，地址改寫服務地區。", "Write them as text in the footer or contact page, exactly as in your Google Business Profile. If you only visit customers, give the service area instead of an address."), "both", 5),
    "VERIFY": (2, ("要證明或改寫的說法", "Wording to prove or rewrite"), ("沒有證據或條件不清楚時，可能被檢舉，客人也會追問。", "Without evidence or clear conditions, it can lead to a complaint or awkward questions."),
               ("照說明做：有證據就補上期間、範圍和來源，沒有就改寫或刪掉。", "Follow the note. With evidence, add the period, scope and source. Without it, rewrite or delete."), "self", 2),
    "LINK": (2, ("站內連結點了打不開", "Links on your site that don't open"), ("訪客會卡住，搜尋引擎也找不到那一頁。", "Visitors get stuck and search engines reach a dead end."),
             ("改成正確的網址，或拿掉連結。", "Point the link to the right address, or remove it."), "both", 7),
    "HEAD": (2, ("重要設定放錯位置", "Important settings are in the wrong place"), ("<head> 裡混進了不該有的標籤，Google 可能不讀後面的描述、標準網址或不收錄設定。", "The <head> contains a tag that doesn't belong there, so Google may ignore the description, canonical or robots settings after it."),
             ("請網站公司把放錯的標籤移到 <body>。", "Ask the web team to move the misplaced tag into <body>."), "dev", 7),
    "MOBILE": (2, ("沒有設定手機版面", "No mobile layout setting"), ("手機上字會很小、要放大才看得到，而 Google 是用手機版來收錄。", "Text looks tiny on phones, and Google indexes the mobile version."),
               ("請網站公司改用支援手機的版型。", "Ask the web team to switch to a design that supports phones."), "dev", 7),
    "LEFTOVER": (2, ("殘留未完成或範例內容", "Unfinished or sample content"), ("訪客會覺得網站沒有人維護。", "Visitors will think nobody looks after the website."),
                 ("補上正式內容，或移除這頁。", "Add the real content or remove the page."), "both", 5),
    "TITLE_NONE": (2, ("沒有標題", "No title"), ("Google 只能自己猜這頁的標題。", "Google has to guess a title for this page."),
                   ("寫一個說明這頁內容的標題。", "Write a title that says what the page is about."), "self", 4),
    "DUP_TITLE": (2, ("多頁使用同一個標題", "Several pages share one title"), ("Google 難以判斷該顯示哪一頁。", "Google cannot easily tell which page to show."),
                  ("每頁寫自己的標題，或合併頁面。", "Give each page its own title, or merge the pages."), "self", 7),
    "TITLE_BARE": (2, ("標題看不出這頁在講什麼", "Title does not say what the page is about"), ("只有品牌、型號或「首頁」，還不認識你的人不會搜尋這些字。", "It only has a brand, a model number or “Home”. People who don't know you yet won't search for that."),
                   ("把產品或服務的類型放在前面；在地生意再加地區。", "Put the type of product or service first. Local businesses should add the area."), "self", 4),
    "DESC_CODE": (2, ("描述露出程式碼", "Code shows in the description"), ("搜尋結果可能出現看不懂的文字。", "Search results may show text nobody can read."),
                  ("手動填寫描述，並請網站公司停止自動擷取。", "Write the description by hand and ask the web team to stop filling it automatically."), "both", 4),
    "DUP_DESC": (2, ("多頁使用同一段描述", "Several pages share one description"), ("每頁看起來都一樣，訪客看不出差別。", "Every page looks the same in search results."),
                 ("先替重要的頁面寫自己的描述。", "Start with the important pages and write one for each."), "self", 4),
    "THIN": (2, ("產品或服務說明太少", "Too little product or service information"), ("訪客得不到做決定的資訊。", "Visitors don't get what they need to decide."),
             ("補上用途、規格、限制、流程和下一步。", "Add uses, specifications, limits, process and the next step."), "self", 5),
    "SCHEMA_BAD": (2, ("結構化資料格式有錯", "Structured data has a format error"), ("搜尋引擎讀不出來，等於沒有加。", "Search engines can't read it, so it does nothing."),
                   ("請網站公司用 Google 的複合式搜尋結果測試檢查並修正。", "Ask the web team to check and fix it with Google's Rich Results Test."), "dev", 8),
    "DESC_NONE": (3, ("沒有描述", "No description"), ("Google 會自己挑一段文字。", "Google will pick some text by itself."),
                  ("先補重要頁面；列表頁不急。", "Do the important pages first. List pages can wait."), "self", 4),
    "REDIRECT": (3, ("清單裡的網址會轉到別頁", "A listed address redirects elsewhere"), ("浪費爬取，也看不出哪個才是正式網址。", "It wastes crawling and hides which address is the real one."),
                 ("請網站公司把 sitemap 和站內連結改成最後的網址。", "Ask the web team to use the final address in the sitemap and links."), "dev", 7),
    "SITEMAP": (3, ("沒有可用的 sitemap", "No usable sitemap"), ("Google 要靠連結慢慢找頁面，新頁面會比較晚被發現。", "Google has to find pages through links, so new pages take longer to be found."),
                ("多數平台會自動產生；沒有的話請網站公司開啟，再到 Search Console 提交。", "Most platforms make one automatically. If yours doesn't, ask the web team to turn it on, then submit it in Search Console."), "dev", 6),
    "HREFLANG": (3, ("各語言頁面沒有互相對應", "Language versions don't match up"), ("Google 可能把錯的語言給訪客。", "Google may send visitors to the wrong language."),
                 ("請網站公司只對應真的存在的頁面。", "Ask the web team to link only pages that exist."), "dev", 7),
    "CANONICAL": (3, ("標準網址指向別頁", "Canonical points to another page"), ("Google 可能只收錄另一頁。", "Google may index only the other page."),
                  ("確認是不是故意的。", "Check whether this is intended."), "dev", 7),
    "ALT": (3, ("圖片沒有替代文字", "Images have no alt text"), ("Google 圖片和視障使用者看不懂圖片。", "Google Images and people who can't see the image don't know what it shows."),
            ("用一句話描述看得到的東西；純裝飾的圖片可以留空。", "Describe what is in the image in one sentence. Leave purely decorative images empty."), "self", 5),
    "H1": (3, ("主標題沒有或有很多個", "No main heading, or several"), ("結構不清楚，但影響通常不大。", "The structure is unclear, though the effect is usually small."),
           ("請網站公司改版型，一次就能修完。", "Ask the web team to change the template, which fixes every page at once."), "dev", 7),
    "SCHEMA": (3, ("缺少合適的結構化資料", "Missing structured data"), ("搜尋引擎較難讀懂產品或店家資訊。", "Search engines find it harder to read product or shop details."),
               ("請網站公司加上，只填頁面上看得到的資料。", "Ask the web team to add it, using only facts shown on the page."), "dev", 8),
}


def rule(code):
    """目前介面語言的（優先度、標題、為什麼、怎麼改、誰做、對應課程）。"""
    pr, name, why, fix, who, lesson = RULES[code]
    return pr, tr(name), tr(why), tr(fix), tr(WHO[who]), lesson


class Blocked(Exception):
    """網站防護拒絕這支工具。不改身分硬闖，改用自己的瀏覽器收集。"""


# ---------- 網址 ----------

def origin(url):
    u = urlsplit(url if "://" in url else "https://" + url)
    return f"{u.scheme}://{u.netloc.lower()}"


def bare(host):
    return host.lower().removeprefix("www.")


def base_of(url, root_ok=True):
    """通常整個網域是一個網站；免費空間（wixsite、github.io）或根目錄打不開時，網站是網域下的一個資料夾。"""
    u = urlsplit(url)
    host, last = u.netloc.lower(), u.path.rsplit("/", 1)[-1]
    parts = [x for x in (u.path[:-len(last)] if "." in last else u.path).split("/") if x]
    shared = re.search(r"(?:^|\.)(?:github\.io|gitlab\.io|wixsite\.com|sites\.google\.com|business\.site)$", host)
    if not parts or root_ok and not shared:
        return origin(url)
    keep = (3 if parts[0] == "a" else 2) if host == "sites.google.com" else 1
    return origin(url) + "/" + "/".join(parts[:keep])


def same_site(a, site):
    """a 是不是屬於 site。site 可以是整個網域，也可以是網域下的一個資料夾。"""
    x, y = urlsplit(a), urlsplit(site)
    folder = y.path.rstrip("/")
    return bare(x.netloc) == bare(y.netloc) and (not folder or x.path.rstrip("/") == folder or x.path.startswith(folder + "/"))


def path_of(url):
    u = urlsplit(url)
    return unquote(u.path or "/") + ("?" + unquote(u.query) if u.query else "")


def same_page(a, b):
    """網址指的是不是同一頁。中文網址有沒有編碼、結尾有沒有斜線都算一樣。"""
    return a.rstrip("/") == b.rstrip("/") or (urlsplit(a).scheme, urlsplit(a).netloc.lower(), path_of(a).rstrip("/")) == (urlsplit(b).scheme, urlsplit(b).netloc.lower(), path_of(b).rstrip("/"))


def mark(url):
    """比對用：不分 http／https、有沒有 www。"""
    return bare(urlsplit(url).netloc) + path_of(url).rstrip("/")


# ---------- 讀網頁 ----------

def collected(sites, files=()):
    """讀取「收集頁面.html」存下來的檔案，傳回可代替 fetch 的函式。沒指定就找下載資料夾裡最新的。"""
    if not files:
        folders = [store.data_dir(), Path.home() / "Downloads"]
        for s in sites:
            hit = [f for d in folders if d.is_dir() for f in d.glob(f"seo-pages-{bare(urlsplit(s).netloc).replace(':', '_')}*.json")]
            files = [*files, *sorted(hit, key=lambda f: f.stat().st_mtime)[-1:]]
    data, got, when = {}, [], []
    for f in files:
        try:
            d = json.loads(store.words_of(f) or "")
        except ValueError:
            d = None
        if not isinstance(d, dict) or d.get("kind") != "seo-pages":
            raise SystemExit(t(f"{f} 不是「收集頁面.html」產生的檔案。", f"{f} was not made by collect-pages.html."))
        data.update(d["files"])
        got.append(d["site"])
        when.append(d["date"])
    if not got:
        return None

    def get(url):
        status, body = data.get(url, (0, ""))
        return status, url, body

    get.sites, get.when, get.pages = got, min(when), {s: [u for u, (_, body) in data.items() if same_site(u, s) and not FILES.search(urlsplit(u).path) and "<urlset" not in body and "<sitemapindex" not in body] for s in got}
    return get


def decode(body, header):
    """台灣和日本仍有 Big5、Shift_JIS 網站，所以先看宣告的編碼。"""
    m = re.search(r"charset=[\"']?([\w-]+)", header or "", re.I) or re.search(rb"charset=[\"']?([\w-]+)", body[:3000], re.I)
    name = (m.group(1) if m else "utf-8")
    name = name.decode() if isinstance(name, bytes) else name
    try:
        return body.decode({"big5": "cp950", "shift_jis": "cp932"}.get(name.lower(), name), "replace")
    except LookupError:
        return body.decode("utf-8", "replace")


@lru_cache(1)
def certificates():
    """從 python.org 裝的 Mac 版 Python 沒有憑證清單，改用系統的那一份。"""
    c = ssl.create_default_context()
    if Path("/etc/ssl/cert.pem").is_file():
        c.load_verify_locations("/etc/ssl/cert.pem")
    return c


def request(url, method="GET"):
    u = urlsplit(url)
    safe = u._replace(netloc=u.netloc.encode("idna").decode() if not u.netloc.isascii() else u.netloc, fragment="").geturl()
    return urllib.request.Request(urllib.request.quote(safe, safe="%/:=&?~#+!$,;'@()*[]"), method=method, headers={"User-Agent": UA, "Accept-Encoding": "gzip", "Accept": "text/html,application/xhtml+xml,*/*;q=0.8"})


def trouble(e):
    """連不上的原因，用狀態碼表示：495 憑證、408 逾時、0 其他。"""
    why = getattr(e, "reason", e)
    return 495 if isinstance(why, ssl.SSLCertVerificationError) else 408 if isinstance(why, (TimeoutError, socket.timeout)) else 0


def fetch(url, tries=2, hop=True):
    """傳回（狀態碼、最後的網址、內容）。防護系統的驗證頁一律當成 403。"""
    status = 0
    for n in range(tries):
        try:
            with urllib.request.urlopen(request(url), timeout=20, context=certificates()) as r:
                body = r.read()
                if body[:2] == b"\x1f\x8b":
                    body = gzip.decompress(body)
                text, final = decode(body, r.headers.get("Content-Type")), r.geturl()
                if r.headers.get("cf-mitigated") or len(text) < 60000 and CHALLENGE.search(text):
                    return 403, url, ""
                if "noindex" in (hidden := (r.headers.get("X-Robots-Tag") or "").lower()):  # 用標頭設定的不收錄，原始碼看不到
                    text = f'<meta name="robots" content="{htmllib.escape(hidden)}">' + text
                to = jump(text, final) if hop else ""
                return fetch(to, tries, False) if to else (r.status, final, text)
        except urllib.error.HTTPError as e:
            if e.headers.get("cf-mitigated") or e.code == 503 and CHALLENGE.search(e.read(60000).decode("utf-8", "replace")):
                return 403, url, ""
            return e.code, url, ""
        except (OSError, ValueError, EOFError) as e:
            status = trouble(e)
            if n + 1 < tries and status != 495:
                time.sleep(2)
            else:
                break
    return status, url, ""


def jump(text, url):
    """有些首頁只有一行自動跳轉，要跟著走才看得到內容。"""
    if len(text) > 6000 or not (m := re.search(r"<meta[^>]+http-equiv=[\"']?refresh[^>]+url=[\"']?([^\"'>\s]+)", text, re.I) or re.search(r"location(?:\.href)?\s*(?:=|\.replace\()\s*[\"']([^\"']+)", text)):
        return ""
    p, to = parse(text), urljoin(url, htmllib.unescape(m.group(1)))
    return to if to.startswith("http") and not same_page(to, url) and len(p.links) < 3 and count_words(p.main_text) < 30 else ""


def alive(url):
    """只看打不打得開，不下載內容。"""
    for method in ("HEAD", "GET"):
        try:
            with urllib.request.urlopen(request(url, method), timeout=15, context=certificates()) as r:
                return r.status
        except urllib.error.HTTPError as e:
            if method == "GET" or e.code == 404:
                return e.code
        except (OSError, ValueError):
            return 0


def offline():
    """這個環境能不能連網。AI App 的沙盒預設會擋，錯誤訊息看起來卻像網站壞掉。"""
    return bool(os.environ.get("CODEX_SANDBOX_NETWORK_DISABLED")) or not any(alive(u) for u in ("https://www.google.com/robots.txt", "https://example.com/"))


def explain(url, status):
    """打不開網站時，說清楚是哪一種原因、下一步做什麼。"""
    if status in SMALL and offline():
        return t("這個環境現在不能連網，網站本身不一定有問題。\n給 AI：用需要使用者核准的方式，要求連網權限後重新執行同一個指令。仍然不行，就用你的網頁功能看頁面，或請使用者用「收集頁面.html」。",
                 "This environment has no internet access right now. The website itself may be fine.\nFor the AI: ask for network permission, then run the same command again. If that fails, open the page with your web tool or ask the user to use collect-pages.html.")
    if status == 495:
        return t(f"{url} 的安全憑證沒有通過檢查。請用瀏覽器打開看有沒有「不安全」警告：有的話，請網站公司更新憑證；沒有的話，通常是憑證鏈不完整，也請網站公司修，並先用「收集頁面.html」收集。",
                 f"The security certificate of {url} did not pass. Open it in a browser. If there is a warning, ask the web team to renew the certificate. If there is none, the certificate chain is probably incomplete: ask the web team to fix it and use collect-pages.html for now.")
    return t(f"打不開 {url}（{reason(status)}）。先確認網址有沒有打錯，再用瀏覽器開開看。", f"Could not open {url} ({reason(status)}). Check the address, then try it in a browser.")


def reason(status):
    return tr(SMALL[status]) if status in SMALL else t(f"狀態碼 {status}", f"status {status}")


# ---------- 找頁面 ----------

def sitemap_urls(base, get, robots="", until=None):
    """傳回（頁面網址、說明）。說明是 "ok"、"none"，或 sitemap 裡寫的別的網域。"""
    listed = [x.strip() for x in re.findall(r"^\s*sitemap:\s*(\S+)", robots or "", re.I | re.M)]
    foreign = ""
    for start in (listed, [b + p for b in dict.fromkeys((base, origin(base))) for p in ("/sitemap.xml", "/sitemap_index.xml", "/wp-sitemap.xml")]):
        seen, pages, queue = set(), [], list(start)
        while queue and len(seen) < 40 and len(pages) < 20000 and not (until and pages and time.monotonic() > until):
            u = queue.pop(0)
            if u in seen:
                continue
            seen.add(u)
            status, _, body = get(u)
            if status != 200:
                continue
            locs = [htmllib.unescape(re.sub(r"^<!\[CDATA\[|\]\]>$", "", x.strip()).strip()) for x in re.findall(r"<loc>(.*?)</loc>", body, re.S)]
            if "<sitemapindex" in body:
                queue += locs
            else:
                mine = [x for x in locs if same_site(x, base) and not FILES.search(urlsplit(x).path)]
                pages += mine
                if locs and not mine:
                    foreign = foreign or urlsplit(locs[0]).netloc
        if pages:
            return list(dict.fromkeys(pages)), "ok"
    return [], foreign or "none"


def spread(urls, limit):
    """網頁太多時，各類網址平均抽樣，首頁一定保留。同一份 sitemap 每次抽到的都一樣。"""
    if len(urls) <= min(limit, 40):
        return list(urls)
    groups = {}
    for u in urls:
        parts = urlsplit(u).path.strip("/").split("/")
        groups.setdefault(parts[0] if len(parts) > 1 else "", []).append(u)
    first = [u for u in urls if urlsplit(u).path in ("", "/")][:1]
    out, limit = dict.fromkeys(first), min(limit, len(set(urls)))
    while len(out) < limit:
        for g in groups.values():
            if g and len(out) < limit:
                out[g.pop(0)] = None
    return list(out)


def follow(p, base, rules):
    """沒有 sitemap 時，從頁面上的連結找下一頁，遵守 robots.txt。傳回（一般頁面、分頁）。"""
    first, later = [], []
    for v in [*p["menu"], *p["links"]]:
        if not same_site(v, base) or FILES.search(urlsplit(v).path) or NOISE.search(urlsplit(v).query):
            continue
        v = origin(base) + v[len(origin(v)):]
        if robots_allows(rules, "seo-geo-coach", path_of(v)):
            (later if PAGED.search(path_of(v)) else first).append(v)
    return first, later


# ---------- 一頁的資料 ----------

def kind_of(path, types, og, cfg, site=""):
    for k, pats in cfg.get("page_types", {}).items():
        if any(fnmatch(path, x) for x in pats):
            return k
    folder = urlsplit(site).path.rstrip("/")
    if folder:
        path = path[len(folder):] or "/"
    types, og = set(types), og.lower()
    if path in ("/", "") or re.fullmatch(r"/[a-z]{2}(?:-[a-z]{2,4})?/?(?:index\.\w+)?|/(?:index|default|home)(?:\.\w+)?/?", path, re.I):
        return "home"
    if re.search(r"/search/label/", path):  # Blogger 的標籤頁
        return "list"
    if UTIL.search(path):
        return "util"
    if re.search(r"/products/[^/?]", path, re.I):  # 商品可能放在分類底下：/collections/x/products/y
        return "product"
    if LIST.search(path) or types & {"CollectionPage", "ItemList", "SearchResultsPage"} and "Product" in types:
        return "list"
    if types & {"Product", "ProductGroup"} or og.startswith("product"):
        return "product"
    if types & {"Article", "BlogPosting", "NewsArticle"} and og != "website":
        return "article"
    return "product" if PRODUCT.search(path) else "article" if ARTICLE.search(path) else "page"


def extract(site, url, status, html, cfg=None, final="", whole=False):
    p = parse(html)
    text, path, schema = p.main_text, path_of(url), p.schema_types
    links, menu, tel = {}, {}, {}  # 用 dict 保留頁面上的順序
    for h, body in p.links:
        if h.lower().startswith("tel:"):
            tel[re.sub(r"[^\d+]", "", unquote(h[4:]))] = 1
        try:
            v = urljoin(final or url, h).split("#")[0]
        except ValueError:
            continue
        if v.startswith("http"):
            (links if body else menu)[v] = 1
    n = count_words(text)
    return {"site": site, "url": url, "path": path, "status": status, "title": p.title, "description": p.description, "lang": language(p.lang, text or p.title),
            "canonical": urljoin(url, p.canonical) if p.canonical else "", "robots": p.robots, "hreflang": {k: urljoin(url, v) for k, v in p.hreflang.items()},
            "h1": p.h1, "outline": [list(x) for x in p.outline[:40]], "schema": schema, "og": p.og.get("type", ""), "name": p.og.get("site_name", "") or p.owner, "words": n, "text": text if whole else text[:12000], "frame": p.frame_text[:3000],
            "kind": kind_of(path, schema, p.og.get("type", ""), cfg or {}, site), "js": p.needs_js or p.scripts > 0 and len(p.links) < 5 and not p.images, "fields": p.fields,
            "final": "" if not final or same_page(final, url) else final, "viewport": p.viewport, "late": sorted(p.late), "platform": platforms.detect(html), "tel": list(tel),
            "no_alt": sum(1 for _, a in p.images if a is None), "images": len(p.images), "links": list(links), "menu": list(menu)}


def settle(pages):
    """清單裡的網址轉到別頁時：記下轉址，內容算在最後的網址，而且只算一次。"""
    seen, out = {mark(p["url"]) for p in pages if not p["final"]}, []
    for p in pages:
        if p["final"]:
            k = mark(p["final"])
            if same_site(p["final"], p["site"]) and (k not in seen or k == mark(p["url"])):
                seen.add(k)
                p = {**p, "from": p["url"], "url": p["final"], "path": path_of(p["final"])}
            else:
                p = {**p, "moved": True}
        out.append(p)
    return out


def own_name(pages):
    """公司名稱：先看網頁設定裡寫的，沒有就找很多頁標題共用的那一段，或首頁標題裡也出現在頁尾、別頁標題的那一段。"""
    def parts(p):
        return [x for x in re.split(r"\s*[|｜–—·•»]\s*|\s+-\s+", p["title"].strip()) if x]

    def fits(x):
        return 1 < len(x) <= 60 and not GENERIC.match(x) and not SECTION.match(x)

    ok = [p for p in pages if p["status"] == 200 and p["title"]]
    home = next((p for p in ok if p["kind"] == "home"), None)
    if home and home["name"]:
        return home["name"]
    ends = Counter(x for p in ok if len(v := parts(p)) > 1 for x in {v[0], v[-1]} if fits(x))
    if ends and (top := ends.most_common(1)[0])[1] >= max(2, len(ok) * 0.4):
        return top[0]
    others = "\n".join([home["frame"], *(p["title"] for p in ok if p is not home)]).lower() if home else ""
    return next((x for x in parts(home) if fits(x) and x.lower() in others), "") if home else ""


def own_words(pages):
    """選單、頁尾、共用說明在半數以上的頁面都出現，不算這一頁自己的內容。"""
    groups, common = {}, {}
    for p in pages:
        if p["status"] == 200 and not p.get("moved"):
            groups.setdefault((p["site"], p["lang"]), []).append(p)
    for (site, _), group in groups.items():
        if len(group) < 6:
            continue
        seen = Counter(x for p in group for x in set(p["text"].split("\n")))
        same = {x for x, n in seen.items() if n > len(group) / 2}
        for p in group:
            strip(p, same)
        common.setdefault(site, []).extend(sorted(same)[:300])
    return common


def strip(p, same):
    lines = p["text"].split("\n")
    kept = [x for x in lines if x not in same]
    p["words"] = max(0, p["words"] - count_words("\n".join(x for x in lines if x in same)))
    p["text"] = "\n".join(kept)
    if p["kind"] == "home":
        p["frame"] = "\n".join(dict.fromkeys([*p["frame"].split("\n"), *(x for x in lines if x in same)]))[:3000]


def slim(p):
    """存檔用：只留首頁的頁首頁尾和選單，每頁內文留前 6000 字。"""
    p = {**p, "text": p["text"][:6000]}
    if p["kind"] != "home":
        p.pop("frame", None)
        p.pop("menu", None)
    return p


# ---------- 檢查 ----------

def is_bare(title, brands):
    """拿掉品牌和「首頁」這類字後什麼都不剩，或只剩型號、欄位名稱、系列編號。"""
    parts = [x.strip() for x in re.split(r"\s*[|｜–—:：·•»]\s*|\s+-\s+", title) if x.strip()]
    core = {LEGAL.sub("", b).strip(" ,.").lower() for b in brands if b} | {b.lower() for b in brands if b}
    rest = [x for x in parts if not GENERIC.match(x) and x.lower() not in core and (LEGAL.sub("", x).strip(" ,.").lower() or x) not in core]
    if not rest:
        return "brand" if len(parts) == 1 or brands else ""
    if len(parts) == 1 and SECTION.match(rest[0]):
        return "section"
    if all(re.fullmatch(r"[\u4e00-\u9fff]{1,6} ?(?:No\.?|#|-)? ?(?:\d{1,4}|[A-Z])", x) for x in rest):  # 晨光 01、經典款 A
        return "series"
    code = r"(?=[^a-z]*\d)[A-Z0-9][A-Z0-9/ ._-]*"
    return "model" if all(re.fullmatch(code, x) for x in rest) else ""


# 台灣網站才檢查台灣法規要求的資料
TAIWAN = re.compile(r"\+?886|NT\$|新[台臺]幣|統一編號|統編|[台臺](?:灣|北|中|南|東)|新北|桃園|高雄|新竹|苗栗|彰化|南投|雲林|嘉義|屏東|宜蘭|花蓮|澎湖|金門|基隆")


def missing(ok, cfg):
    """台灣的法規要求這個行業寫在網站上，但全站都找不到的資料。"""
    text = "\n".join("\n".join((p["title"], p["text"], p.get("frame", ""))) for p in ok)
    if not any(p["lang"] == "zh" for p in ok) or not TAIWAN.search(text):
        return []
    return [n for n in store.needs(cfg) if re.search(n.get("when", ""), text, re.I) and not re.search(n["match"], text, re.I)]


def check(pages, robots, cfg, facts=None):
    """facts 是整個網站的資料：{"https": …, "sitemap": …, "dead": …}。只看一頁時沒有。"""
    found, whole, facts = [], facts is not None, facts or {}

    def add(code, page, zh, en=None):
        found.append({"rule": code, "site": page["site"], "url": page["url"], "detail": both(zh, zh if en is None else en)})

    ok = [p for p in pages if p["status"] == 200]
    known = {mark(p["url"]) for p in ok}
    titles, descs, red = {}, {}, store.rules(cfg)
    names, red = [r for r in red if r.get("only") == "name"], [r for r in red if r.get("only") != "name"]
    frames = {p["site"]: p.get("frame", "") for p in ok if p["kind"] == "home"}
    parsed = {s: parse_robots(x) for s, x in robots.items() if x}
    for p in pages:
        if p["status"] != 200:
            add("HTTP", p, *(SMALL.get(p["status"]) or (f"狀態碼 {p['status']}", f"Status {p['status']}")))
        elif p["final"] and urlsplit(p.get("from", p["url"])).path not in ("", "/"):  # 首頁轉到 /tw/ 這類語言網址很正常
            add("REDIRECT", {**p, "url": p.get("from", p["url"])}, "轉到 " + p["final"], "Goes to " + p["final"])
    ok = [p for p in ok if not p.get("moved")]
    for p in ok:
        title, desc, text, kind = p["title"], p["description"], p["text"], p["kind"]
        minor = kind in ("list", "util", "home")
        elsewhere = p["canonical"] and mark(p["canonical"]) != mark(p["url"])
        if kind != "util" and p["site"] in parsed and not robots_allows(parsed[p["site"]], "Googlebot", p["path"]) and robots_allows(parsed[p["site"]], "Googlebot"):
            add("BOT", p, "Googlebot 不能讀這一頁", "Googlebot may not read this page")
        if "noindex" in p["robots"]:
            if kind != "util":
                add("NOINDEX", p, p["robots"])
            continue
        if not elsewhere and kind != "util" and not PAGED.search(p["path"]):
            titles.setdefault((p["site"], title), []).append(p)
            if desc:
                descs.setdefault((p["site"], desc), []).append(p)
        short = 90 if p["lang"] in ("zh", "ja") else 50
        if p["words"] < 10 and kind not in ("list", "util"):
            if p["js"]:
                add("JS", p, "原始碼裡幾乎沒有文字", "Almost no text in the page source")
            elif p["fields"] < 3:  # 只有表單的聯絡頁、訂位頁不算空白
                add("EMPTY", p, f"標題是「{title}」，自己的內文只有 {p['words']} 字", f"Titled “{title}” with only {p['words']} words of its own")
        elif kind == "product" and p["words"] < short:
            add("THIN", p, f"內容約 {p['words']} 字", f"About {p['words']} words")
        hay = f"{title}\n{desc}\n{text}" + ("\n" + p.get("frame", "") if kind == "home" else "")
        said = {}  # 同一條規則一頁只列一次，把抓到的字放在一起
        for m, r in [*risky(hay, [r for r in red if kind != "article" or r.get("articles", True)], frames.get(p["site"], "")), *(risky("\n".join((title, *p["h1"])), names) if kind == "product" else ())]:
            said.setdefault(r["match"], (r, {}))[1].setdefault(m.group(0).lower(), m.group(0)[:60])
        for r, words in said.values():
            words = list(words.values())[:5]
            add("VERIFY" if r["level"] == "fix" else "RISK", p, "出現" + "".join(f"「{x}」" for x in words) + f"。{r['why']}", "Says " + ", ".join(f"“{x}”" for x in words) + f". {r.get('why_en') or r['why']}")
        m = LEFTOVER.search(hay)
        if m and kind != "article":
            add("LEFTOVER", p, f"出現「{m.group(0)}」", f"Contains “{m.group(0)}”")
        if not title:
            add("TITLE_NONE", p, "沒有填寫", "Not filled in")
        elif is_bare(title, [*cfg["brand"], cfg["company"], p["name"]]) not in ("", "section" if minor and kind != "home" else "", "" if kind == "product" else "series"):
            add("TITLE_BARE", p, f"標題：{title}", f"Title: {title}")
        if not desc:
            if kind != "util":
                add("DESC_NONE", p, *(("列表頁，不急", "List page, can wait") if kind == "list" else ("沒有填寫", "Not filled in")))
        elif re.search(r"[{};]\s*(?:font|text|color|margin|display)|font-family|text-align|h\d\s*\{|&nbsp;|<\w+[ >]|\[/?\w+_\w+[ \]]", desc, re.I):
            add("DESC_CODE", p, desc[:90])
        if p["late"]:
            add("HEAD", p, "太晚出現的設定：" + "、".join(p["late"]), "Settings that come too late: " + ", ".join(p["late"]))
        if not p["viewport"]:
            add("MOBILE", p, "沒有 viewport 設定", "No viewport setting")
        if p["no_alt"]:
            add("ALT", p, f"{p['no_alt']}/{p['images']} 張沒有", f"{p['no_alt']} of {p['images']} images")
        if len(p["h1"]) != 1 and kind != "util":
            add("H1", p, *((f"{len(p['h1'])} 個 H1", f"{len(p['h1'])} H1 headings") if p["h1"] else ("沒有 H1", "No H1")))
        if "INVALID_JSON" in p["schema"]:
            add("SCHEMA_BAD", p, "JSON-LD 讀不出來", "The JSON-LD cannot be read")
        elif kind == "product" and not {"Product", "ProductGroup"} & set(p["schema"]):
            add("SCHEMA", p, "產品頁未找到 Product", "No Product data on this product page")
        if elsewhere and not minor:
            add("CANONICAL", p, p["canonical"])
        gone = [f"{k}→{path_of(v)}" for k, v in p["hreflang"].items() if k != "x-default" and mark(v) not in known and any(same_site(v, s) for s in cfg["sites"])]
        if gone and not cfg.get("_sampled"):
            add("HREFLANG", p, "對應頁不在 sitemap：" + "、".join(gone[:4]), "Matching page not in the sitemap: " + ", ".join(gone[:4]))
    for (_, title), group in titles.items():
        if title and len(group) > 1:
            for p in group:
                add("DUP_TITLE", p, f"「{title}」共 {len(group)} 頁", f"“{title}” on {len(group)} pages")
    for (_, desc), group in descs.items():
        if len(group) > 2:
            for p in group:
                add("DUP_DESC", p, f"「{desc[:40]}…」共 {len(group)} 頁", f"“{desc[:40]}…” on {len(group)} pages")
    if cfg["type"] == "local" and ok:
        front = next((p for p in ok if p["kind"] == "home"), ok[0])
        if not any(re.search(r"Business|Store|Restaurant|Clinic|Dentist|Salon|Hotel|Lodging|Cafe|Bakery", x) for p in ok for x in p["schema"]):
            add("SCHEMA", front, "全站未找到店家（LocalBusiness）資料", "No LocalBusiness data found on the site")
        got = contacts(ok)
        lost = [n for n, k in ((("電話", "phone"), "phone"), (("地址", "address"), "address"), (("營業時間", "opening hours"), "hours")) if not got[k]]
        if lost:
            add("CONTACT", front, "全站的文字裡找不到" + "、".join(x[0] for x in lost), "No text on the site shows the " + " or ".join(x[1] for x in lost))
    for n in missing(ok, cfg) if whole and ok else ():
        add("MUST", next((p for p in ok if p["kind"] == "home"), ok[0]), f"全站找不到{n['what']}（{n['law']}）", f"No page shows the {n['what_en']} ({n['law_en']})")
    conflicts(ok, cfg, add)
    for site, text in robots.items():
        for bot, use in BOTS[:5] if text is not None else ():
            if not robots_allows(parse_robots(text), bot):
                add("BOT", {"site": site, "url": origin(site) + "/robots.txt"}, f"{bot}（{use[0]}）被擋", f"{bot} ({use[1]}) is blocked")
    for site, state in facts.get("https", {}).items():
        if state != "ok":
            add("HTTPS", {"site": site, "url": origin(site) + "/"}, *{"none": ("只有 http，沒有 https", "Only http works, https does not"), "both": ("https 可以用，但 http 網址沒有自動轉過去", "https works, but http addresses do not go there")}[state])
    for site, state in facts.get("sitemap", {}).items():
        if state != "ok":
            add("SITEMAP", {"site": site, "url": origin(site) + "/sitemap.xml"}, *(("找不到", "Not found") if state == "none" else (f"裡面列的是別的網域：{state}", f"It lists another domain: {state}")))
    for x in facts.get("dead", []):
        add("LINK", x, f"連到 {path_of(x['to'])}（{x['status']}），共 {x['count']} 頁有這個連結", f"Links to {path_of(x['to'])} ({x['status']}), found on {x['count']} pages")
    return found


def contacts(ok):
    """網站文字裡的電話、地址、營業時間，附第一個出現的頁面。"""
    out = {"phone": {}, "address": {}, "hours": {}}
    for p in sorted(ok, key=lambda p: (p["kind"] != "home", not FORM.search(p["path"]), len(p["path"]))):
        text = p["text"] + "\n" + p.get("frame", "")
        for number in [*p.get("tel", []), *(m.group(0).strip() for m in PHONE.finditer(text))]:
            key = re.sub(r"^(?:\+?886)?0*", "", re.sub(r"\D", "", number))[-10:]
            if len(key) > 6 and key not in {re.sub(r"^(?:\+?886)?0*", "", re.sub(r"\D", "", x))[-10:] for x in out["phone"]}:
                out["phone"][number] = p["path"]
        for m in ADDRESS.finditer(text):
            out["address"].setdefault(m.group(0).strip(), p["path"])
        for line in text.split("\n"):
            if m := HOURS.search(line):
                bits = re.split(r"(?<=[。！？；])|(?<=[.!?] )(?=[A-Z])", line)  # 整段寫在一起時，只取講時間的那幾句
                hit = [i for i, x in enumerate(bits) if HOURS.search(x)]
                said = "".join(bits[hit[0]:hit[-1] + 1]).strip("。 ") if hit else phrase(line, m)
                if len(said) < 120:
                    out["hours"].setdefault(said, p["path"])
    return out


def phrase(text, m, stops="\n。！？；"):
    """符合的那一句話。"""
    start = max(text.rfind(c, 0, m.start()) for c in stops) + 1
    ends = [i for i in (text.find(c, m.end()) for c in stops) if i >= 0]
    return text[start:min(ends, default=len(text))].strip()


def conflicts(ok, cfg, add):
    """年資、創立年份，加上這家公司自己設定的數字。文章可能在談別家公司，所以不看。"""
    checks = [(("年資", "Years in business"), YEARS, PERSON), (("創立年份", "Founding year"), FOUNDED, BRANCH)] + [((c["label"], c["label"]), [c["match"]], None) for c in cfg["conflicts"]]
    for label, patterns, skip in checks:
        got = {}
        for p in ok:
            if p["kind"] == "article" or skip and JOB.search(p["path"]):
                continue
            here, text = {}, "\n".join((p["description"], p["text"], p.get("frame", "") if p["kind"] == "home" else ""))
            for rx in patterns:
                for m in re.finditer(rx, text, re.I | re.M):
                    said = phrase(text, m)
                    if skip and skip.search(phrase(text, m, "\n。！？；，,") if skip is BRANCH else said):
                        continue
                    value = str(int(m.group(1)) + 1911) if "民國" in m.group(0) else m.group(1)
                    here.setdefault(value, said)
            if skip is BRANCH and len(here) > 2:
                continue  # 公司大事記，本來就有很多年份
            for value, said in here.items():
                got.setdefault(value, (p, said))
        if len(got) > 1:
            values = sorted(got, key=lambda x: (len(x), x))
            for v, (p, said) in got.items():
                add("CONFLICT", p, f"{label[0]}寫 {v}：「{said[:50]}」。全站有 {'、'.join(values)} 幾種寫法", f"{label[1]}: {v}, in “{said[:70]}”. The site uses {', '.join(values)}")


# ---------- 整個網站 ----------

def dead_links(pages, probe, until=None, limit=60):
    """清單以外的站內連結，有哪些打不開。最多查 60 個，常出現的先查。"""
    status = {mark(p["url"]): p["status"] for p in pages} | {mark(p["from"]): 200 for p in pages if p.get("from")}
    where = {}
    for p in sorted(pages, key=lambda p: (len(p["path"]), p["path"])):  # 三頁同時檢查，先後不一定，所以先排好
        for v in {*p["links"], *p.get("menu", [])} if p["status"] == 200 and not p.get("moved") else ():
            if same_site(v, p["site"]) and mark(v) not in status and not NOISE.search(urlsplit(v).query) and not re.search(r"/cdn-cgi/|/wp-(?:admin|json|login)", v):
                where.setdefault(mark(v), (v, []))[1].append(p)
    todo = sorted(where.values(), key=lambda x: -len(x[1]))[:limit]
    out = []
    with ThreadPoolExecutor(4) as ex:
        for (v, group), st in zip(todo, ex.map(lambda x: 0 if until and time.monotonic() > until else probe(x[0]), todo)):
            if st in (404, 410):
                out.append({"site": group[0]["site"], "url": group[0]["url"], "to": v, "status": st, "count": len(group)})
    return out


def https_state(site, get):
    """ok、none（只有 http）、both（http 沒有轉到 https）。"""
    host = urlsplit(site).netloc
    if ":" in host:  # 自己電腦上的測試網站
        return "ok"
    if site.startswith("https"):
        status, final, _ = get(f"http://{host}/")
        return "both" if status == 200 and final.startswith("http://") else "ok"
    return "both" if get(f"https://{host}/")[0] == 200 else "none"


def begin(site, get, limit, log, until):
    """一個網站要檢查哪些頁面。"""
    status, _, body = get(origin(site) + "/robots.txt")
    robots = body if status == 200 and "<html" not in body[:500].lower() else None
    ready = getattr(get, "pages", {}).get(site)
    if ready:
        return {"robots": robots, "todo": spread(ready, limit), "later": [], "seen": [], "follow": False, "total": len(ready), "sitemap": "ok"}
    urls, state = sitemap_urls(site, get, robots, until)
    if urls:
        if not any(mark(u) == mark(site) for u in urls):
            urls.insert(0, site + "/")
        todo = spread(urls, limit)
        log(t(f"{site}：從 sitemap 找到 {len(urls)} 頁", f"{site}: found {len(urls)} pages from the sitemap") + (t(f"，抽樣檢查 {len(todo)} 頁", f", checking a sample of {len(todo)}") if len(todo) < len(urls) else ""))
        return {"robots": robots, "todo": todo, "later": [], "seen": [], "follow": False, "total": len(urls), "sitemap": state}
    home_status = get(site + "/")[0]
    if home_status in REFUSED or status in REFUSED and home_status != 200:
        raise Blocked(f"{site}: {home_status or status}")
    if home_status != 200:
        raise SystemExit(explain(site, home_status))
    log(t(f"{site}：沒有找到 sitemap，改從首頁沿著連結找，會久一點。", f"{site}: no sitemap found. Following links from the home page instead, which takes longer."))
    return {"robots": robots, "todo": [site + "/"], "later": [], "seen": [], "follow": True, "total": 0, "sitemap": state}


def visit(site, state, pages, get, cfg, limit, delay, log, until):
    """照清單逐頁檢查，三頁同時進行。時間到就停，剩下的留在 state 裡，下次接著做。"""
    rules, seen = parse_robots(state["robots"] or ""), set(state["seen"]) or {mark(u) for u in state["todo"]}
    done = sum(p["site"] == site for p in pages)
    refused = 0

    def one(u):
        got = get(u)
        time.sleep(delay)
        return got

    with ThreadPoolExecutor(3) as ex:
        running = {}
        while True:
            while len(running) < 3 and done + len(running) < limit and not (until and time.monotonic() > until):
                if not (queue := state["todo"] or state["later"]):
                    break
                u = queue.pop(0)
                running[ex.submit(one, u)] = u
            if not running:
                break
            for f in wait(running, return_when=FIRST_COMPLETED)[0]:
                u = running.pop(f)
                status, final, html = f.result()
                if status in REFUSED:  # 被防護擋下，不是頁面壞掉
                    refused += 1
                    continue
                p = extract(site, u, status, html, cfg, final)
                if state["follow"] and status == 200:
                    if not same_site(final, site):
                        continue
                    for name, found in zip(("todo", "later"), follow(p, site, rules)):
                        for v in found:
                            if mark(v) not in seen:
                                seen.add(mark(v))
                                state[name].append(v)
                pages.append(p)
                done += 1
                if done % 25 == 0:
                    log(t(f"  已檢查 {done} 頁", f"  Checked {done} pages"))
    state["seen"] = sorted(seen)
    return refused, 0 if done >= limit else len(state["todo"]) + len(state["later"])


def run(cfg, get=fetch, log=print, limit=0, delay=0.15, seconds=0):
    """seconds 是這次最多花多久。時間不夠時先交出已經檢查的部分，下次執行會接著做完。"""
    start = time.monotonic()
    until = start + seconds if seconds else None
    when = getattr(get, "when", None)
    sites = list(getattr(get, "sites", None) or cfg["sites"])
    work = None if when else store.read(UNFINISHED, None)
    if work and (work["sites"] != sites or work["limit"] != limit or datetime.now() - datetime.strptime(work["date"], "%Y-%m-%d %H:%M") > timedelta(hours=3)):
        work = None
    if work:
        log(t(f"接著上次沒做完的檢查，已經有 {len(work['pages'])} 頁。", f"Continuing the last check, which already has {len(work['pages'])} pages."))
    work = work or {"sites": sites, "limit": limit, "date": store.now(), "refused": 0, "pages": [], "state": {}}
    left = 0
    for site in sites:
        if site not in work["state"]:
            work["state"][site] = begin(site, get, limit or MAX_PAGES, log, until)
        refused, more = visit(site, work["state"][site], work["pages"], get, cfg, limit or MAX_PAGES, delay, log, until)
        work["refused"] += refused
        left += more
    if work["refused"] and not work["pages"]:
        raise Blocked("all pages")
    if not when:
        if left:
            store.write(UNFINISHED, work)
        else:
            store.remove(UNFINISHED)
    pages = settle([dict(p) for p in work["pages"]])
    name = cfg["company"] or own_name([p for p in pages if p["site"] == sites[0]])
    if name and not cfg["company"]:  # 還沒問過使用者時，先用標題裡的名稱判斷
        cfg = {**cfg, "company": name}
    common = own_words(pages)
    total = sum(s["total"] or sum(p["site"] == site for p in pages) + len(s["todo"]) + len(s["later"]) for site, s in work["state"].items())
    robots = {site: s["robots"] for site, s in work["state"].items()}
    facts = {} if when else {"sitemap": {site: s["sitemap"] for site, s in work["state"].items()}}
    if not when and not left:
        facts["https"] = {site: https_state(site, get) for site in sites}
        facts["dead"] = dead_links(pages, alive if get is fetch else lambda u: get(u)[0], until + 25 if until else None)
    result = {"date": when or work["date"], "sites": sites, "partial": bool(limit or work["refused"] or left), "refused": work["refused"], "total": max(total, len(pages)), "left": left,
              "platform": platforms.most(p["platform"] for p in pages), "name": name, "rules": list(RULES), "pages": pages, "robots": robots, "facts": facts, "common": common,
              "bots": {s: {b: robots_allows(parse_robots(x), b) for b, _ in BOTS} for s, x in robots.items() if x is not None}}
    finish(result, cfg)
    prev = store.read("latest-audit.json", None)
    if prev and prev["sites"] == sites and not prev.get("partial") and not result["partial"] and prev["date"] != when:
        shared = {p["url"] for p in pages} & {p["url"] for p in prev["pages"]} | {origin(s) + x for s in sites for x in ("/", "/robots.txt", "/sitemap.xml")}
        checked = prev.get("rules") or {i["rule"] for i in prev["issues"]}  # 工具更新後多查的項目，不算網站新增的問題
        old, new = {key(i): i for i in prev["issues"] if i["rule"] in RULES}, {key(i): i for i in result["issues"] if i["rule"] in checked}
        result["compare"] = {"with": prev["date"], "fixed": [v for k, v in old.items() if k not in new and v["url"] in shared], "new": [v for k, v in new.items() if k not in old]}
    store.write("latest-audit.json", result)
    if not limit and not left:
        store.write("history/audit-" + re.sub(r"\D", "", result["date"]) + ".json", {k: v for k, v in result.items() if k != "common"})
    return result


def finish(r, cfg):
    """套用規則。設定改過之後，不用重新讀網站也能再跑一次。"""
    for p in r["pages"]:
        p["kind"] = kind_of(p["path"], p["schema"], p["og"], cfg, p["site"])
    sampled = r["total"] > len(r["pages"])
    r["issues"] = check(r["pages"], r["robots"], {**cfg, "_sampled": sampled}, r["facts"])
    r["pages"] = [slim(p) for p in r["pages"]]


def recheck(cfg):
    """改了行業、類型或紅線後，用上次讀到的內容重新比對。傳回（結果、多出來的）。"""
    r = store.read("latest-audit.json", None)
    if not r or "facts" not in r:
        return None, []
    old = {key(i) for i in r["issues"]}
    finish(r, cfg)
    store.write("latest-audit.json", r)
    return r, [i for i in r["issues"] if key(i) not in old]


def key(i):
    """兩次檢查之間，怎樣算同一個問題。壞連結看它連到哪裡，不看是在哪一頁先發現的；用詞看踩到哪一條規則。"""
    text = i["detail"]["zh-TW"] if isinstance(i["detail"], dict) else i["detail"]
    if i["rule"] == "LINK":
        return "|".join(("LINK", i["site"], text.split("（")[0]))
    if i["rule"] in ("RISK", "VERIFY"):
        text = text.partition("」。")[2]
    return "|".join((i["rule"], i["url"], text[:12] if i["rule"] in ("CONFLICT", "RISK", "VERIFY", "MUST", "BOT") else ""))


# ---------- 報告 ----------

def grouped(issues):
    out = {}
    for i in issues:
        if i["rule"] in RULES:
            out.setdefault(i["rule"], []).append(i)
    return sorted(out.items(), key=lambda kv: (RULES[kv[0]][0], -len(kv[1])))


def for_them(fix):
    """寫給對方看時，「請網站公司做」改成「請做」。"""
    for a, b in (("請網站公司", "請"), ("Ask the web team whether", "Please tell us whether"), ("Ask the web team to", "Please"), ("ask the web team to", "please")):
        fix = fix.replace(a, b)
    return fix


# 請對方做的事。沒有列在這裡的，用 RULES 的改法
TITLES = ("我們會提供新的標題或描述，請改在每一頁的 SEO 設定裡，不要改網址。", "We will send new titles or descriptions. Please change them in each page's SEO settings and keep the addresses.")
WORDS = ("我們會提供文字，收到後請放上去。頁面還沒準備好的話，請先不要放在選單裡。", "We will send the text. Please add it when it arrives. If a page isn't ready, please keep it out of the menu until then.")
ASK = {"EMPTY": WORDS, "THIN": WORDS, "TITLE_NONE": TITLES, "TITLE_BARE": TITLES, "DUP_TITLE": TITLES, "DUP_DESC": TITLES, "DESC_NONE": TITLES,
       "RISK": ("請先把這幾個字拿掉。我們確認過會再提供新的文字。", "Please take these words out now. We will send new wording once it is confirmed."),
       "VERIFY": ("我們會補上證明，或提供新的文字，收到後請更換。", "We will send either the proof or new wording. Please replace it then."),
       "CONFLICT": ("我們會確認哪一個數字正確，收到後請全站改成一樣。", "We will confirm the right figure. Please use it on every page."),
       "MUST": ("我們會提供執照或登記上的資料，請用文字放在頁尾，讓每一頁都看得到。", "We will send the details from our license or registration. Please add them as text in the footer of every page."),
       "CONTACT": ("請用文字放在頁尾或聯絡頁，不要只放在圖片裡。資料由我們提供。", "Please show them as text in the footer or on the contact page, not only in an image. We will send the details."),
       "HTTP": ("請修好這幾頁，或從 sitemap 和站內連結拿掉。", "Please fix these pages, or take them out of the sitemap and internal links."),
       "NOINDEX": ("這幾頁是故意不讓搜尋引擎收錄的嗎？不是的話，請把這個設定關掉。", "Are these hidden from search engines on purpose? If not, please turn that setting off."),
       "JS": ("請把主要文字直接放在網頁原始碼裡，不要只靠程式載入。", "Please put the main text in the page's HTML instead of loading it only with scripts."),
       "LEFTOVER": ("請換成正式內容，或先把頁面移除。需要文字的話請告訴我們。", "Please replace it with real content or remove the page. Tell us if you need text."),
       "DESC_CODE": ("我們會提供描述，請填進 SEO 設定，並關掉自動擷取。", "We will send descriptions. Please enter them in the SEO settings and stop filling them automatically."),
       "SITEMAP": ("請開啟 sitemap，並在 Search Console 提交。", "Please turn on a sitemap and submit it in Search Console."),
       "CANONICAL": ("這是故意的嗎？不是的話，請讓每一頁的標準網址指向自己。", "Is this on purpose? If not, please point each page's canonical address to itself."),
       "ALT": ("我們會提供每張圖片的說明，請填在替代文字的欄位。", "We will send a description of each image. Please add it as alt text.")}


def edits_alone(cfg):
    """自己能改網站的人，標題和文字這類問題不用請對方處理。"""
    who = cfg["editor"].strip()
    return bool(re.match(r"自己|我|本人|老闆|me\b|my ?self|self\b|us\b|we\b|in[- ]?house|(?:the )?owner", who, re.I)) and not re.search(r"[和跟與、]|一起|廠商|網站公司|\band\b|&|agency", who, re.I)


def handoff(r, cfg, limit=6):
    """交給 SEO／網站公司的清單：只列對方要做的前幾類，附範例網址和驗收方式。"""
    every = grouped(r["issues"])
    ours = [g for g in every if RULES[g[0]][4] == "self"] if edits_alone(cfg) else []
    theirs = [g for g in every if g not in ours]
    urgent = [g for g in theirs if RULES[g[0]][0] < 3]
    groups = theirs[:min(limit, max(3, len(urgent)))]  # P3 的事，急的不到三類才放
    name = cfg["company"] or urlsplit(cfg["sites"][0]).netloc
    lines = [t(f"# {name}｜網站問題清單", f"# {name}: website issues"), "",
             t(f"檢查日期：{r['date']}。範圍：公開頁面，共 {len(r['pages'])} 頁。", f"Checked on {r['date']}. Covers {len(r['pages'])} public pages."), "",
             t("這是自動檢查加整理的結果，可能和其他工具的數字不同，以實際頁面為準。想請您協助確認原因、負責方和預計完成日。",
               "This list comes from an automated check. Figures may differ from other tools, so please go by the actual pages. Could you confirm the cause, who will handle each item and the expected date?"), ""]
    for n, (code, items) in enumerate(groups, 1):
        _, title, why, fix, _, _ = rule(code)
        lines += [t(f"## {n}. {title}（{len(items)} 筆）", f"## {n}. {title} ({len(items)})"), "", t("- 影響：", "- Why it matters: ") + why,
                  t("- 希望這樣處理：", "- What we'd like: ") + (tr(ASK[code]) if code in ASK else for_them(fix)), t("- 範例：", "- Examples:")]
        lines += [f"  - {i['url']}" + t("：", ": ") + tr(i["detail"]) for i in items[:3]]
        lines += [t("- 驗收：打開範例頁確認已修改，重新檢查後這一類沒有新增", "- Done when: the example pages show the change and a new check finds no more of these"), t("- 負責方與預計完成日：", "- Owner and expected date:"), ""]
    if not groups:
        lines += [t("這次沒有需要您處理的項目。", "Nothing needs your help this time."), ""]
    if ours:
        lines += [t("我們會自己改：", "We will handle these ourselves: ") + listed(rule(code)[1] for code, _ in ours[:6]) + t("。改哪一頁會先告訴您。", ". We will tell you which page before we change it."), ""]
    return "\n".join(lines)


def markdown(r, cfg):
    n, kinds = len(r["pages"]), grouped(r["issues"])
    lines = [t(f"# {cfg['company'] or '網站'} 全站檢查｜{r['date']}", f"# {cfg['company'] or 'Website'} audit, {r['date']}"), "",
             t(f"檢查 {n} 頁，找到 {len(r['issues'])} 筆，分成 {len(kinds)} 類。", f"Checked {n} pages and found {len(r['issues'])} issues in {len(kinds)} groups."), ""]
    if r.get("platform"):
        lines += [t(f"架站平台：{r['platform']}。去哪裡改，見技能的 `core/platforms.md`。", f"Built with {r['platform']}. See `core/platforms.en.md` in the skill for where to change things."), ""]
    if r.get("left"):
        lines += [t(f"**還有約 {r['left']} 頁沒檢查到。再執行一次 audit 會接著做完。**", f"**About {r['left']} pages are still to be checked. Run audit again to continue.**"), ""]
    elif r.get("total", n) > n + r.get("refused", 0):
        lines += [t(f"網站共有約 {r['total']} 頁，這次每一類平均抽樣。", f"The website has about {r['total']} pages. This check took an even sample of each kind."), ""]
    if r.get("refused"):
        lines += [t(f"**有 {r['refused']} 頁被網站防護擋住，沒有檢查到，這次不和上次比較。**", f"**The website's protection blocked {r['refused']} pages, so they were not checked and there is no comparison this time.**"), ""]
    if r.get("compare"):
        c = r["compare"]
        lines += [t(f"和 {c['with']} 比較：**修好 {len(c['fixed'])} 筆，新增 {len(c['new'])} 筆。**", f"Compared with {c['with']}: **{len(c['fixed'])} fixed, {len(c['new'])} new.**"), ""]
    for code, items in kinds:
        pr, name, why, fix, who, lesson = rule(code)
        lines += [t(f"## P{pr} {name}（{len(items)}）", f"## P{pr} {name} ({len(items)})"), "", t("- 為什麼：", "- Why: ") + why, t("- 怎麼改：", "- How to fix: ") + fix,
                  t(f"- 誰做：{who}｜對應第 {lesson} 課", f"- Who: {who}. See lesson {lesson}"), ""]
        lines += [f"  - {i['url']}" + t(" — ", ": ") + tr(i["detail"]) for i in items[:12]]
        if len(items) > 12:
            lines.append(t(f"  - 另有 {len(items) - 12} 筆，見 latest-audit.json", f"  - {len(items) - 12} more in latest-audit.json"))
        lines.append("")
    return "\n".join(lines)
