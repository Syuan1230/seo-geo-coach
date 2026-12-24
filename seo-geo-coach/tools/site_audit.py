"""全站檢查：找出公開頁面，逐頁檢查，並和上次結果比較。適用任何網站，不綁平台與語言。"""
import gzip
import json
import re
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from fnmatch import fnmatch
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

import store
from textkit import count_words, language, parse, parse_robots, robots_allows

UA = "seo-geo-coach/1.0 (site owner audit)"
MAX_PAGES = 300
BOTS = [("Googlebot", "Google 搜尋與 AI 回答"), ("Bingbot", "Bing 與 Copilot"), ("OAI-SearchBot", "ChatGPT 搜尋"),
        ("PerplexityBot", "Perplexity 搜尋"), ("Claude-SearchBot", "Claude 搜尋"),
        ("GPTBot", "OpenAI 模型訓練"), ("ClaudeBot", "Anthropic 模型訓練"), ("Google-Extended", "Gemini 訓練與引用控制")]
FILES = re.compile(r"\.(?:pdf|jpe?g|png|gif|webp|svg|zip|docx?|xlsx?|pptx?|mp4|mp3|css|js|json|xml|gz|txt)$", re.I)
NOISE = re.compile(r"(?:^|&)(?:sort|order|filter|utm_\w+|s|sid|session\w*|page|lang|return\w*|add-to-cart|replytocom)=|(?:&.*){3}", re.I)
KINDS = [
    ("util", r"/(?:cart|checkout|login|signin|register|account|member|search|privacy|terms|policy|policies|sitemap|wp-login|feed)(?:[/._-]|$)"),
    ("list", r"/(?:category|categories|collections?|tags?|archives?|author)(?:/|$)|/page/\d+|/(?:products?|items?|goods|shop|store|blog|news|posts?|articles?|videos?|download|faq|contact(?:-?us)?|inquiry)/?(?:index\.\w+)?$"),
    ("product", r"/(?:products?|items?|goods|shop|sale[-_]?page|product[-_]\w+)/[^/]+|/product\w*\.\w+\?."),
    ("article", r"/(?:blogs?|news|posts?|articles?|columns?|journal|stories|insights?|knowledge)/[^/]+|/\d{4}/\d{1,2}/"),
]
LEFTOVER = re.compile(r"lorem ipsum|\b(?:your text here|sample page|just another wordpress site|copy of [\w-]+)|這是(?:一個)?範例頁面|範例(?:文字|頁面)|請在此輸入|在此輸入(?:文字|內容)|第一個區塊|首頁用資料|ここにテキスト|サンプルページ|ダミーテキスト", re.I)
YEARS = [r"(?<![\d.])(\d{1,3})\+? ?years?(?:['’])?(?: of)?(?: [a-z-]+){0,2} (?:experience|expertise|history)", r"(?<![\d.])(\d{1,3})\s*(?:多|餘|幾)?\s*年(?:以上)?的?[^\s，。、\d]{0,4}(?:經驗|歷史|資歷)", r"(?<![\d.])(\d{1,3})\s*年(?:以上|余り)?の[^\s、。\d]{0,4}(?:経験|実績|歴史)"]
FOUNDED = [r"\b(?:established|founded|since)(?: in)? ((?:18|19|20)\d\d)\b", r"(?:成立|創立|創業|創辦|設立)(?:於|于)?\s*(?:西元)?\s*((?:18|19|20)\d\d)", r"((?:18|19|20)\d\d)\s*年(?:成立|創立|創業|創辦|設立)"]

# 規則：優先度、標題、為什麼、怎麼改、誰做、對應課程
RULES = {
    "HTTP": (1, "頁面打不開", "搜尋引擎和訪客都看不到這頁。", "請網站公司確認，或從 sitemap 移除。", "網站公司", 7),
    "NOINDEX": (1, "頁面設定成不收錄", "這頁不會出現在搜尋結果。", "確認是不是故意的。", "網站公司", 7),
    "BOT": (1, "robots.txt 擋住搜尋型爬蟲", "對應的搜尋或 AI 工具可能看不到網站。", "請網站公司確認是否故意。", "網站公司", 8),
    "EMPTY": (1, "頁面幾乎沒有內文", "只有標題，沒有內容可以排名或被 AI 引用。", "照寫作流程補上內文；不需要這頁就移除。", "自己", 3),
    "JS": (1, "內容要靠程式載入", "部分搜尋和 AI 爬蟲讀不到程式載入的文字。", "先用瀏覽器確認頁面有內容，再請網站公司改成直接輸出文字。", "網站公司", 8),
    "RISK": (1, "說法有風險", "可能違反規定、造成客訴，或拿不出證明。", "先找證據，再照公司資料裡的安全寫法修改。", "自己", 2),
    "CONFLICT": (1, "公司數字互相矛盾", "客人會起疑，AI 也可能引用錯的版本。", "向公司確認後，全站統一。", "自己", 2),
    "LEFTOVER": (2, "殘留未完成或範例內容", "訪客會覺得網站沒有人維護。", "補上正式內容，或移除這頁。", "一起", 5),
    "TITLE_NONE": (2, "沒有標題", "Google 只能自己猜這頁的標題。", "寫一個說明這頁內容的標題。", "自己", 4),
    "DUP_TITLE": (2, "多頁使用同一個標題", "Google 難以判斷該顯示哪一頁。", "每頁寫自己的標題，或合併頁面。", "自己", 7),
    "TITLE_BARE": (2, "標題只有品牌或型號", "還不認識你的人不會搜尋這些字。", "把產品或服務的類型放在前面。", "自己", 4),
    "DESC_CODE": (2, "描述露出程式碼", "搜尋結果可能出現看不懂的文字。", "手動填寫描述，並請網站公司停止自動擷取。", "一起", 4),
    "DUP_DESC": (2, "多頁使用同一段描述", "每頁看起來都一樣，訪客看不出差別。", "先替重要的頁面寫自己的描述。", "自己", 4),
    "THIN": (2, "產品或服務說明太少", "訪客得不到做決定的資訊。", "補上用途、規格、限制、流程和下一步。", "自己", 5),
    "DESC_NONE": (3, "沒有描述", "Google 會自己挑一段文字。", "先補重要頁面；列表頁不急。", "自己", 4),
    "REDIRECT": (3, "清單裡的網址會轉到別頁", "浪費爬取，也看不出哪個才是正式網址。", "請網站公司把 sitemap 和站內連結改成最後的網址。", "網站公司", 7),
    "HREFLANG": (3, "各語言頁面沒有互相對應", "Google 可能把錯的語言給訪客。", "請網站公司只對應真的存在的頁面。", "網站公司", 7),
    "CANONICAL": (3, "標準網址指向別頁", "Google 可能只收錄另一頁。", "確認是不是故意的。", "網站公司", 7),
    "ALT": (3, "圖片沒有替代文字", "Google 圖片和視障使用者看不懂圖片。", "用一句話描述看得到的東西；純裝飾的圖片可以留空。", "自己", 5),
    "H1": (3, "主標題沒有或有很多個", "結構不清楚，但影響通常不大。", "請網站公司改版型，一次就能修完。", "網站公司", 7),
    "SCHEMA": (3, "缺少合適的結構化資料", "搜尋引擎較難讀懂產品或店家資訊。", "請網站公司加上，只填頁面上看得到的資料。", "網站公司", 8),
}


class Blocked(Exception):
    """網站防護拒絕這支工具。不改身分硬闖，改用自己的瀏覽器收集。"""


def origin(url):
    u = urlsplit(url if "://" in url else "https://" + url)
    return f"{u.scheme}://{u.netloc.lower()}"


def bare(host):
    return host.lower().removeprefix("www.")


def base_of(url, root_ok=True):
    """通常整個網域是一個網站；免費空間（wixsite、github.io）或根目錄打不開時，網站是網域下的一個資料夾。"""
    u = urlsplit(url)
    folder = u.path if u.path.endswith("/") else u.path.rsplit("/", 1)[0] if "." in u.path.rsplit("/", 1)[-1] else u.path
    folder = folder.rstrip("/")
    shared = re.search(r"(?:^|\.)(?:github\.io|gitlab\.io|wixsite\.com|sites\.google\.com|weebly\.com|business\.site)$", u.netloc.lower())
    if not folder or root_ok and not shared:
        return origin(url)
    keep = 3 if u.netloc.lower() == "sites.google.com" else 1
    return origin(url) + "/" + "/".join(folder.strip("/").split("/")[:keep])


def same_site(a, site):
    """a 是不是屬於 site。site 可以是整個網域，也可以是網域下的一個資料夾。"""
    x, y = urlsplit(a), urlsplit(site)
    folder = y.path.rstrip("/")
    return bare(x.netloc) == bare(y.netloc) and (not folder or x.path.rstrip("/") == folder or x.path.startswith(folder + "/"))


def path_of(url):
    u = urlsplit(url)
    return unquote(u.path or "/") + ("?" + u.query if u.query else "")


def collected(sites, files=()):
    """讀取「收集頁面.html」存下來的檔案，傳回可代替 fetch 的函式。沒指定就找下載資料夾裡最新的。"""
    if not files:
        folders = [store.data_dir(), Path.home() / "Downloads"]
        for s in sites:
            hit = [f for d in folders if d.is_dir() for f in d.glob(f"seo-pages-{bare(urlsplit(s).netloc).replace(':', '_')}*.json")]
            files = [*files, *sorted(hit, key=lambda f: f.stat().st_mtime)[-1:]]
    data, got, when = {}, [], []
    for f in files:
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        if d.get("kind") != "seo-pages":
            raise SystemExit(f"{f} 不是「收集頁面.html」產生的檔案。")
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


def fetch(url, tries=2):
    u = urlsplit(url)
    safe = u._replace(netloc=u.netloc.encode("idna").decode() if not u.netloc.isascii() else u.netloc).geturl()
    req = urllib.request.Request(urllib.request.quote(safe, safe="%/:=&?~#+!$,;'@()*[]"), headers={"User-Agent": UA, "Accept-Encoding": "gzip"})
    for n in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                body = r.read()
                if body[:2] == b"\x1f\x8b":
                    body = gzip.decompress(body)
                return r.status, r.geturl(), decode(body, r.headers.get("Content-Type"))
        except urllib.error.HTTPError as e:
            return e.code, url, ""
        except (urllib.error.URLError, TimeoutError, OSError):
            if n + 1 == tries:
                return 0, url, ""
            time.sleep(2)


def sitemap_urls(base, get, robots=""):
    listed = [x.strip() for x in re.findall(r"^\s*sitemap:\s*(\S+)", robots or "", re.I | re.M)]
    for start in (listed, [b + p for b in dict.fromkeys((base, origin(base))) for p in ("/sitemap.xml", "/sitemap_index.xml", "/wp-sitemap.xml")]):
        seen, pages, queue = set(), [], list(start)
        while queue and len(seen) < 40:
            u = queue.pop(0)
            if u in seen:
                continue
            seen.add(u)
            status, _, body = get(u)
            if status != 200:
                continue
            locs = [re.sub(r"^<!\[CDATA\[|\]\]>$", "", x.strip()).strip().replace("&amp;", "&") for x in re.findall(r"<loc>(.*?)</loc>", body, re.S)]
            if "<sitemapindex" in body:
                queue += locs
            else:
                pages += [x for x in locs if same_site(x, base) and not FILES.search(urlsplit(x).path)]
        if pages:
            return list(dict.fromkeys(pages))
    return []


def remember(get):
    """找頁面時已經讀過的，檢查時不再讀一次。"""
    seen = {}

    def inner(url):
        if url not in seen:
            seen[url] = get(url)
        return seen[url]

    inner.__dict__.update(getattr(get, "__dict__", {}))
    return inner


def crawl(base, get, robots="", limit=MAX_PAGES):
    """沒有 sitemap 時，從首頁沿著站內連結找，遵守 robots.txt。"""
    rules, queue, seen, out = parse_robots(robots or ""), [base + "/"], set(), []
    while queue and len(out) < limit:
        u = queue.pop(0)
        if u in seen or not robots_allows(rules, "seo-geo-coach", urlsplit(u).path or "/"):
            continue
        seen.add(u)
        status, final, html = get(u)
        if status != 200 or not same_site(final, base):
            continue
        out.append(u)
        for h, _ in parse(html).links:
            try:
                v = urljoin(final, h).split("#")[0]
            except ValueError:
                continue
            if v.startswith("http") and same_site(v, base) and not NOISE.search(urlsplit(v).query) and not FILES.search(urlsplit(v).path) and v not in seen:
                queue.append(v)
        time.sleep(0 if hasattr(get, "when") else 0.15)
    return out


def spread(urls, limit):
    """網頁太多時，各類網址平均抽樣，首頁一定保留。同一份 sitemap 每次抽到的都一樣。"""
    if len(urls) <= limit:
        return urls
    groups = {}
    for u in urls:
        parts = urlsplit(u).path.strip("/").split("/")
        groups.setdefault(parts[0] if len(parts) > 1 else "", []).append(u)
    out = [u for u in urls if urlsplit(u).path in ("", "/")][:1]
    while len(out) < limit:
        for g in groups.values():
            if g and len(out) < limit:
                u = g.pop(0)
                if u not in out:
                    out.append(u)
    return out


def kind_of(path, p, cfg, site=""):
    for k, pats in cfg.get("page_types", {}).items():
        if any(fnmatch(path, x) for x in pats):
            return k
    folder = urlsplit(site).path.rstrip("/")
    if folder:
        path = path[len(folder):] or "/"
    types, og = set(p.schema_types), p.og.get("type", "").lower()
    if path in ("/", "") or re.fullmatch(r"/[a-z]{2}(?:-[a-z]{2,4})?/?(?:index\.\w+)?|/index\.\w+", path, re.I):
        return "home"
    for k, rx in KINDS[:2]:
        if re.search(rx, path, re.I):
            return k
    if types & {"CollectionPage", "ItemList", "SearchResultsPage"} and "Product" in types:
        return "list"
    if types & {"Product", "ProductGroup"} or og.startswith("product"):
        return "product"
    if types & {"Article", "BlogPosting", "NewsArticle"} and og != "website":
        return "article"
    return next((k for k, rx in KINDS[2:] if re.search(rx, path, re.I)), "page")


def extract(site, url, status, html, cfg=None, final=""):
    p = parse(html)
    text, path = p.main_text, path_of(url)
    links = set()
    for h, body in p.links:
        try:
            v = urljoin(url, h).split("#")[0]
        except ValueError:
            continue
        if body and v.startswith("http"):
            links.add(v)
    return {"site": site, "url": url, "path": path, "status": status, "title": p.title, "description": p.description, "lang": language(p.lang, text or p.title),
            "canonical": urljoin(url, p.canonical) if p.canonical else "", "robots": p.robots, "hreflang": {k: urljoin(url, v) for k, v in p.hreflang.items()},
            "h1": p.h1, "schema": p.schema_types, "name": p.og.get("site_name", ""), "words": count_words(text), "text": text[:6000],
            "kind": kind_of(path, p, cfg or {}, site), "scripts": p.scripts, "final": final if final and final.rstrip("/") != url.rstrip("/") else "",
            "no_alt": sum(1 for _, a in p.images if a is None), "images": len(p.images), "links": sorted(links)}


def is_bare(title, brands):
    """拿掉品牌後什麼都不剩，或只剩型號。"""
    parts = [x.strip() for x in re.split(r"\s*[|｜–—:：]\s*|\s+-\s+", title) if x.strip()]
    rest = [x for x in parts if not any(b and b.lower() == x.lower() for b in brands)]
    if not rest:
        return "只有品牌" if len(parts) == 1 or brands else ""
    code = r"(?=[^a-z]*\d)[A-Z0-9][A-Z0-9/ ._-]*"
    return "只有型號" if all(re.fullmatch(code, x) for x in rest) else ""


def check(pages, robots, cfg):
    found = []

    def add(rule, page, detail):
        found.append({"rule": rule, "site": page["site"], "url": page["url"], "detail": detail})

    ok = [p for p in pages if p["status"] == 200]
    known = {p["url"].rstrip("/") for p in ok}
    titles, descs, red = {}, {}, store.rules(cfg)
    for p in pages:
        if p["status"] != 200:
            add("HTTP", p, f"狀態碼 {p['status'] or '連線失敗'}")
    for p in ok:
        title, desc, text, kind = p["title"], p["description"], p["text"], p["kind"]
        minor = kind in ("list", "util", "home")
        elsewhere = p["canonical"] and p["canonical"].rstrip("/") != p["url"].rstrip("/")
        if p["final"]:
            add("REDIRECT", p, "轉到 " + p["final"])
            continue
        if "noindex" in p["robots"]:
            if kind != "util":
                add("NOINDEX", p, p["robots"])
            continue
        if not elsewhere and kind != "util" and not re.search(r"/page/\d+|[?&]page=", p["path"]):
            titles.setdefault((p["site"], title), []).append(p)
            if desc:
                descs.setdefault((p["site"], desc), []).append(p)
        short = 90 if p["lang"] in ("zh", "ja") else 50
        if p["words"] < 10 and kind not in ("list", "util"):
            if p["scripts"] >= 3 and not p["h1"] and p["images"] == 0:
                add("JS", p, "原始碼裡幾乎沒有文字")
            else:
                add("EMPTY", p, f"標題是「{title}」，內文只有 {p['words']} 字")
        elif kind == "product" and p["words"] < short:
            add("THIN", p, f"內容約 {p['words']} 字")
        hay = f"{title}\n{desc}\n{text}"
        for r in red:
            m = re.search(r["match"], hay, re.I)
            if m and not (r.get("unless") and re.search(r["unless"], hay, re.I)):
                add("RISK", p, f"出現「{m.group(0)[:60]}」。{r['why']}")
        m = LEFTOVER.search(f"{title}\n{text}")
        if m and kind != "article":
            add("LEFTOVER", p, f"出現「{m.group(0)}」")
        if not title:
            add("TITLE_NONE", p, "沒有填寫")
        elif kind != "home" and is_bare(title, [*cfg["brand"], cfg["company"], p["name"]]):
            add("TITLE_BARE", p, f"標題：{title}")
        if not desc:
            if kind != "util":
                add("DESC_NONE", p, "列表頁，不急" if kind == "list" else "沒有填寫")
        elif re.search(r"[{};]\s*(?:font|text|color|margin|display)|font-family|text-align|h\d\s*\{|&nbsp;|<\w+[ >]", desc, re.I):
            add("DESC_CODE", p, desc[:90])
        if p["no_alt"]:
            add("ALT", p, f"{p['no_alt']}/{p['images']} 張沒有")
        if len(p["h1"]) != 1 and kind != "util":
            add("H1", p, f"{len(p['h1'])} 個 H1" if p["h1"] else "沒有 H1")
        if kind == "product" and not {"Product", "ProductGroup"} & set(p["schema"]):
            add("SCHEMA", p, "產品頁未找到 Product")
        if elsewhere and not minor:
            add("CANONICAL", p, p["canonical"])
        gone = [f"{k}→{path_of(v)}" for k, v in p["hreflang"].items() if k != "x-default" and v.rstrip("/") not in known and any(same_site(v, s) for s in cfg["sites"])]
        if gone and not cfg.get("_sampled"):
            add("HREFLANG", p, "對應頁不在 sitemap：" + "、".join(gone[:4]))
    for (_, title), group in titles.items():
        if title and len(group) > 1:
            for p in group:
                add("DUP_TITLE", p, f"「{title}」共 {len(group)} 頁")
    for (_, desc), group in descs.items():
        if len(group) > 2:
            for p in group:
                add("DUP_DESC", p, f"「{desc[:40]}…」共 {len(group)} 頁")
    if cfg["type"] == "local" and ok and not any(re.search(r"Business|Store|Restaurant|Clinic|Dentist|Salon|Hotel|Lodging|Cafe|Bakery", t) for p in ok for t in p["schema"]):
        add("SCHEMA", next((p for p in ok if p["kind"] == "home"), ok[0]), "全站未找到店家（LocalBusiness）資料")
    conflicts(ok, cfg, add)
    for site, text in robots.items():
        for bot, use in BOTS[:5] if text is not None else ():
            if not robots_allows(parse_robots(text), bot):
                add("BOT", {"site": site, "url": origin(site) + "/robots.txt"}, f"{bot}（{use}）被擋")
    return found


def conflicts(ok, cfg, add):
    """年資、創立年份，加上這家公司自己設定的數字。文章可能在談別家公司，所以不看。"""
    checks = [("年資", YEARS), ("創立年份", FOUNDED)] + [(c["label"], [c["match"]]) for c in cfg["conflicts"]]
    for label, patterns in checks:
        got = {}
        for p in ok:
            if p["kind"] == "article":
                continue
            for rx in patterns:
                for m in re.finditer(rx, p["description"] + "\n" + p["text"], re.I):
                    got.setdefault(m.group(1), p)
        if len(got) > 1:
            for v, p in got.items():
                add("CONFLICT", p, f"{label}寫 {v}；全站共有 {'、'.join(sorted(got, key=lambda x: (len(x), x)))} 幾種寫法")


def key(i):
    extra = i["detail"][:12] if i["rule"] in ("CONFLICT", "RISK", "BOT") else ""
    return "|".join((i["rule"], i["url"], extra))


def run(cfg, get=fetch, log=print, limit=0, delay=0.15):
    pages, robots, refused, total, sampled = [], {}, 0, 0, False
    sites = list(getattr(get, "sites", None) or cfg["sites"])
    for site in sites:
        status, _, body = get(origin(site) + "/robots.txt")
        robots[site] = body if status == 200 and "<html" not in body[:500].lower() else None
        ready = getattr(get, "pages", {}).get(site)
        urls, how = (ready, "收集的檔案") if ready else (sitemap_urls(site, get, robots[site]), "sitemap")
        if not urls:
            home_status = get(site + "/")[0]
            if home_status in (401, 403, 429) or status in (401, 403, 429) and home_status != 200:
                raise Blocked(f"{site} 回應 {home_status or status}")
            if home_status != 200:
                raise SystemExit(f"讀不到 {site}（狀態 {home_status or '連線失敗'}）。先確認網址和網路，再用瀏覽器打開看看。")
            log(f"{site}：沒有找到 sitemap，改從首頁沿著連結找，會久一點。")
            get = remember(get)
            urls, how = crawl(site, get, robots[site], limit or MAX_PAGES), "站內連結"
        total += len(urls)
        picked = spread(urls, limit or MAX_PAGES)
        sampled = sampled or len(picked) < len(urls)
        log(f"{site}：從{how}找到 {len(urls)} 頁" + (f"，抽樣檢查 {len(picked)} 頁" if len(picked) < len(urls) else ""))

        def one(u, site=site):
            st, final, html = get(u)
            time.sleep(delay)
            return extract(site, u, st, html, cfg, final)

        with ThreadPoolExecutor(3) as ex:
            for n, p in enumerate(ex.map(one, picked), 1):
                if p["status"] in (401, 403, 429):  # 被防護擋下，不是頁面壞掉
                    refused += 1
                else:
                    pages.append(p)
                if n % 25 == 0:
                    log(f"  已檢查 {n}/{len(picked)}")
    if refused and not pages:
        raise Blocked("每一頁都被擋下")
    issues = check(pages, robots, {**cfg, "_sampled": sampled})
    prev = store.read("latest-audit.json", None)
    result = {"date": getattr(get, "when", None) or store.now(), "sites": sites, "partial": bool(limit or refused), "refused": refused, "total": total,
              "pages": pages, "issues": issues,
              "bots": {s: {b: robots_allows(parse_robots(t), b) for b, _ in BOTS} for s, t in robots.items() if t is not None}}
    if prev and prev["sites"] == sites and not prev.get("partial") and not result["partial"] and prev["date"] != getattr(get, "when", None):
        both = {p["url"] for p in pages} & {p["url"] for p in prev["pages"]} | {origin(s) + "/robots.txt" for s in sites}
        old, new = {key(i): i for i in prev["issues"]}, {key(i): i for i in issues}
        result["compare"] = {"with": prev["date"], "fixed": [v for k, v in old.items() if k not in new and v["url"] in both], "new": [v for k, v in new.items() if k not in old]}
    store.write("latest-audit.json", result)
    if not limit:
        store.write("history/audit-" + re.sub(r"\D", "", result["date"]) + ".json", result)
    return result


def grouped(issues):
    out = {}
    for i in issues:
        out.setdefault(i["rule"], []).append(i)
    return sorted(out.items(), key=lambda kv: (RULES[kv[0]][0], -len(kv[1])))


def handoff(r, cfg, limit=6):
    """交給 SEO／網站公司的清單：只列前幾類，附範例網址和驗收方式。"""
    groups = [g for g in grouped(r["issues"]) if RULES[g[0]][0] < 3][:limit]
    name = cfg["company"] or urlsplit(cfg["sites"][0]).netloc
    lines = [f"# {name}｜網站問題清單", "", f"檢查日期：{r['date']}。範圍：公開頁面，共 {len(r['pages'])} 頁。",
             "", "這是自動檢查加整理的結果，可能和其他工具的數字不同，以實際頁面為準。想請您協助確認原因、負責方和預計完成日。", ""]
    for n, (rule, items) in enumerate(groups, 1):
        _, title, why, fix, who, _ = RULES[rule]
        lines += [f"## {n}. {title}（{len(items)} 筆）", "", f"- 影響：{why}", f"- 希望改成：{fix.replace('請網站公司', '')}",
                  "- 需要我們提供：" + ("公司資料或文字確認" if who != "網站公司" else "通常不用"), "- 範例："]
        lines += [f"  - {i['url']}（{i['detail']}）" for i in items[:3]]
        lines += ["- 驗收：打開範例頁確認已修改，重新檢查後這一類沒有新增", "- 負責方與預計完成日：", ""]
    if not groups:
        lines.append("這次沒有需要優先處理的項目。")
    return "\n".join(lines)


def markdown(r, cfg):
    n = len(r["pages"])
    lines = [f"# {cfg['company'] or '網站'} 全站檢查｜{r['date']}", "", f"檢查 {n} 頁，找到 {len(r['issues'])} 筆，分成 {len(grouped(r['issues']))} 類。", ""]
    if r.get("total", n) > n + r.get("refused", 0):
        lines += [f"網站共有約 {r['total']} 頁，這次每一類平均抽樣。", ""]
    if r.get("refused"):
        lines += [f"**有 {r['refused']} 頁被網站防護擋住，沒有檢查到，這次不和上次比較。**", ""]
    if r.get("compare"):
        c = r["compare"]
        lines += [f"和 {c['with']} 比較：**修好 {len(c['fixed'])} 筆，新增 {len(c['new'])} 筆。**", ""]
    for rule, items in grouped(r["issues"]):
        pr, name, why, fix, who, lesson = RULES[rule]
        lines += [f"## P{pr} {name}（{len(items)}）", "", f"- 為什麼：{why}", f"- 怎麼改：{fix}", f"- 誰做：{who}｜對應第 {lesson} 課", ""]
        lines += [f"  - {i['url']} — {i['detail']}" for i in items[:12]]
        if len(items) > 12:
            lines.append(f"  - 另有 {len(items) - 12} 筆，見 latest-audit.json")
        lines.append("")
    return "\n".join(lines)


