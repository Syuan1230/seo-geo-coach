"""從網站內容整理公司資料草稿、每一課適合用的頁面，以及這個網站最常見的空話。"""
import re
from collections import Counter
from urllib.parse import urlsplit

import copy_check
import store
from i18n import listed, t, tr
from site_audit import PAGED, contacts, grouped, is_bare, mark, phrase

ABOUT = re.compile(r"about|company|profile|story|brand|關於|公司|品牌|会社|概要", re.I)
# 不是在賣東西的頁：選主要產品或服務頁時先跳過
SIDE = re.compile(ABOUT.pattern + r"|contact|faq|\bteam|staff|access|traffic|location|shipping|delivery|returns?\b|refund|career|recruit|聯[絡繫]|交通|位置|團隊|常見問題|運送|配送|退換?貨|購物須知|徵才|招募|最新消息|お問い合わせ|アクセス|採用", re.I)
KIND = {"home": ("首頁", "Home page"), "list": ("列表頁", "List page"), "product": ("產品頁", "Product page"), "article": ("文章", "Article"), "page": ("一般頁面", "General page"), "util": ("購物車、隱私權等功能頁", "Cart, privacy and similar pages")}


def pages():
    a = store.read("latest-audit.json", None)
    if not a:
        raise SystemExit(t("還沒檢查過網站。先執行 audit。", "The website has not been checked yet. Run audit first."))
    return a, [p for p in a["pages"] if p["status"] == 200 and not p.get("moved")]


def claims(ok, limit=30):
    """公司介紹類頁面上，寫了數字、認證、年份或承諾的句子；產品頁只看認證和承諾，規格太多了。"""
    order = sorted((p for p in ok if p["kind"] in ("home", "page", "list", "product")), key=lambda p: (p["kind"] == "product", p["kind"] != "home", not ABOUT.search(p["path"] + p["title"]), len(p["path"])))
    out, seen = [], set()
    for p in order[:60]:
        for s in copy_check.sentences(p["description"] + "\n" + p["text"]):
            kinds = [k for k, rx in copy_check.CLAIMS if k != copy_check.COMPARISON and (p["kind"] != "product" or k in copy_check.PROMISES) and re.search(rx, s, re.I)]
            gist = re.sub(r"\W+", "", s.lower())[:60]
            if kinds and gist not in seen and 6 < len(s) < 260:
                seen.add(gist)
                out.append((s, listed(tr(k) for k in kinds), p["path"]))
    return out[:limit]


def draft(cfg):
    """第一次設定時寫出公司資料草稿；已經有就不覆蓋。還沒有網站時，留下要問的項目。"""
    f = store.doc("company")
    if f.exists():
        return f, False
    web = bool(store.read("latest-audit.json", None))
    a, ok = pages() if web else (None, [])
    name = cfg["company"] or (urlsplit(cfg["sites"][0]).netloc if cfg["sites"] else t("我的公司", "My company"))
    L = [t(f"# {name}｜公司資料", f"# {name}: company facts"), "",
         t(f"來源是 {a['date']} 的官網。這是「網站上的說法」，**不等於已確認**。確認過的值用 `fact` 指令記下來，以那邊為準。",
           f"Taken from the website on {a['date']}. This is what the website says, **not what has been confirmed**. Save confirmed values with `fact`. Those come first.") if web else
         t("還沒有網站，所以由 AI 一次問一題，把答案寫在這裡。確認過的值用 `fact` 指令記下來，以那邊為準。",
           "There is no website yet, so AI asks one question at a time and writes the answers here. Save confirmed values with `fact`. Those come first."), "",
         t("## 公司是做什麼的", "## What the company does"), "", t("（由 AI 讀完首頁、公司介紹和主要產品後填寫，請使用者確認）", "(AI fills this in after reading the home page, company page and main products, then asks the user to confirm)") if web else "", "",
         t("- 賣什麼、賣給誰：", "- What it sells and to whom:"), t("- 客人怎麼成交（詢價、下單、預約、來店）：", "- How customers buy (quote, order, booking, visit):"),
         t("- 和同業最不一樣、別人抄不走的一到三件事：", "- One to three things competitors can't copy:"), t("- 每筆生意大概要多久決定：", "- How long customers take to decide:"), "",
         t("## 聯絡資料", "## Contact details"), "", t("名稱、地址、電話和營業時間，在網站、Google 商家檔案、社群都要寫得一模一樣。", "Name, address, phone and hours should read exactly the same on the website, Google Business Profile and social media."), ""]
    got = contacts(ok)
    for zh, en, k in (("電話", "Phone", "phone"), ("地址", "Address", "address"), ("營業時間", "Opening hours", "hours")):
        L.append(t(f"- {zh}：", f"- {en}: ") + (listed(f"{v} (`{p}`)" for v, p in list(got[k].items())[:6]) or (t("網站文字裡沒有找到", "not found in the website text") if web else "")))
    if web:
        kinds = Counter(p["kind"] for p in ok)
        L += ["", t("## 網站現況", "## The website now"), "", listed(f"{tr(KIND[k])} {n}" for k, n in kinds.most_common()) + (t(f"。架站平台：{a['platform']}", f". Built with {a['platform']}") if a.get("platform") else ""), "",
              t("## 網站上寫過、使用前要確認的說法", "## Claims on the website to confirm before use"), "", t("| 說法 | 類型 | 出現在 |", "| Claim | Kind | Where |"), "|---|---|---|"]
        L += [f"| {s.replace('|', '／')} | {k} | `{p}` |" for s, k, p in claims(ok)] or [t("| 沒有找到帶數字或認證的句子 | | |", "| No sentences with figures or certificates found | | |")]
        L += ["", t("## 網站自己互相矛盾的地方", "## Where the website contradicts itself"), ""]
        L += [f"- {tr(i['detail'])} (`{urlsplit(i['url']).path}`)" for i in a["issues"] if i["rule"] == "CONFLICT"] or [t("- 工具沒有找到。AI 讀頁面時看到再補上。", "- The tool found none. AI adds any it notices while reading.")]
    L += ["", t("## 不能寫錯的事", "## Things we must not get wrong"), "", t("（由 AI 整理兩到五條，請使用者確認，再用 `rule` 指令加進檢查。寫法參考技能的 `core/claims.md`）", "(AI lists two to five, asks the user to confirm, then adds them with `rule`. See `core/claims.en.md` in the skill)"), "",
          t("## 說話的方式", "## How the company talks"), "", t("（由 AI 依 `modules/humanize/guide.md` 的「這家公司的聲音」整理）", "(AI fills this in from “The company's voice” in `modules/humanize/guide.en.md`)"), ""]
    f.write_text("\n".join(L), encoding="utf-8")
    return f, True


def links(cfg, url):
    """這一頁有誰連過來、哪些頁面提到它卻還沒連。第 7 課規劃站內連結用。"""
    a, ok = pages()
    want = mark(url)
    me = next((p for p in ok if mark(p["url"]) == want), None)
    if not me:
        raise SystemExit(t("上次檢查沒有這一頁。先執行 audit。", "This page was not in the last check. Run audit first."))
    others = [p for p in ok if p is not me and p["kind"] != "util" and not PAGED.search(p["path"])]
    inbound = [p for p in others if want in {mark(u) for u in p["links"]}]
    menu = any(want in {mark(u) for u in p.get("menu", [])} for p in ok)
    terms = [w for k in cfg["keywords"] if k["page"].rstrip("/") == me["path"].rstrip("/") for w in k["terms"]]
    names = [x for x in re.split(r"\s*[|｜–—:：]\s*|\s+-\s+", me["title"]) if x and not is_bare(x, [*cfg["brand"], cfg["company"], me["name"]])][:1]
    ideas = []
    for p in others:
        if p in inbound:
            continue
        for w in dict.fromkeys([*terms, *me["h1"][:1], *names]):
            m = re.search(r"\W{0,3}".join(re.escape(x) for x in w.split()), p["text"], re.I) if len(w) > 1 else None
            if m:
                ideas.append((p, phrase(p["text"], m)[:90]))
                break
    L = [f"# {me['url']}", "", t(f"- 內文連過來的頁面：{len(inbound)} 頁", f"- Pages whose text links here: {len(inbound)}") + (t("。選單裡有這一頁", ". It is in the menu") if menu else t("。選單裡沒有這一頁", ". It is not in the menu"))]
    L += [f"  - {p['url']}" for p in inbound[:8]]
    L += ["", t("## 提到這個主題，但還沒連過來", "## Pages that mention the topic but don't link here"), ""]
    L += [f"- {p['url']}" + t(f"：「{said}」", f": “{said}”") for p, said in ideas[:12]] or [t("- 沒有找到。先用 keyword 記下這一頁負責的字，再試一次；或從最相關的產品頁、文章加一句再連。", "- None found. Save the terms for this page with keyword and try again, or add a sentence with a link on the closest product page or article.")]
    L += ["", t("選真的對讀的人有幫助的兩三頁就好。連結文字寫出會看到什麼，不要只寫「點這裡」。", "Choose two or three pages where the link really helps the reader. Say what they will see, not “click here”.")]
    return "\n".join(L)


def pick(number):
    """第幾課適合用這個網站的哪幾頁，附理由。"""
    a, ok = pages()
    by = {p["url"]: p for p in ok}
    rules = {r: [i for i in items if i["url"] in by] for r, items in grouped(a["issues"])}

    def hit(*names, kinds=None):
        for n in names:
            for i in rules.get(n, []):
                if not kinds or by[i["url"]]["kind"] in kinds:
                    yield i["url"], tr(i["detail"])

    def kind(*ks, rich=True, selling=False):
        for p in sorted((p for p in ok if p["kind"] in ks and p["words"] > 0 and not (selling and p["kind"] == "page" and SIDE.search(p["path"] + p["title"]))), key=lambda p: -p["words"] if rich else p["words"]):
            yield p["url"], tr(KIND[p["kind"]]) + t(f"，內文約 {p['words']} 字", f", about {p['words']} words")

    dense = sorted(((len({m for k, rx in copy_check.CLAIMS for m in re.findall(rx, p["text"], re.I) if isinstance(m, str)}), p) for p in ok if p["kind"] != "util"), key=lambda x: -x[0])
    inbound = Counter(u.rstrip("/") for p in ok for u in p["links"] if u.rstrip("/") != p["url"].rstrip("/"))
    plan = {
        1: [(t("空白或太薄、但標題對應重要主題的頁", "Empty or thin pages whose title covers an important topic"), hit("EMPTY", "THIN")), (t("主要產品或服務頁", "Main product or service pages"), kind("product", "page", selling=True))],
        2: [(t("說法有風險、互相矛盾，或少了法規要求的資料", "Risky or contradictory claims, or missing legal information"), hit("RISK", "MUST", "CONFLICT")), (t("要證明或改寫的說法", "Wording to prove or rewrite"), hit("VERIFY")),
            (t("寫了最多數字和宣稱的頁", "Pages with the most figures and claims"), ((p["url"], t(f"約 {n} 處要證明", f"about {n} things to prove")) for n, p in dense if n))],
        3: [(t("有標題但沒內容", "Title but no content"), hit("EMPTY")), (t("內容最少的一般頁面，可能要重寫", "General pages with the least text, which may need rewriting"), kind("page", rich=False))],
        4: [(t("標題太空、重複，或描述有問題", "Vague or repeated titles, or problem descriptions"), hit("TITLE_NONE", "TITLE_BARE", "DESC_CODE", "DUP_DESC", "DUP_TITLE")), (t("重要但沒有描述", "Important pages with no description"), hit("DESC_NONE", kinds=("home", "product", "page")))],
        5: [(t("看不到聯絡資料或營業時間", "Contact details or hours are missing"), hit("CONTACT")), (t("說明太少的產品頁", "Product pages that say too little"), hit("THIN")), (t("產品頁", "Product pages"), kind("product")), (t("服務或一般頁面", "Service or general pages"), kind("page", selling=True))],
        7: [(t("標題相同的頁", "Pages with the same title"), hit("DUP_TITLE")), (t("連到打不開的頁面", "Links to pages that don't open"), hit("LINK")), (t("站內很少連過去的產品頁或文章", "Product pages or articles with few links to them"), ((p["url"], t(f"選單以外，有 {n} 頁連過來", f"linked from {n} pages besides the menu") if (n := inbound[p["url"].rstrip("/")]) else t("選單以外，沒有別的頁面連過來", "no other page links here, apart from the menu")) for p in sorted((p for p in ok if p["kind"] in ("product", "article", "page")), key=lambda p: inbound[p["url"].rstrip("/")])))],
        8: [(t("AI 介紹公司時最可能引用", "Pages AI is most likely to use when describing the company"), ((p["url"], tr(KIND[p["kind"]])) for p in ok if p["kind"] == "home" or ABOUT.search(p["path"] + p["title"])))],
        9: [(t("現有文章", "Existing articles"), kind("article"))],
    }
    if number not in plan:
        return t("這一課不用挑頁面。第 6 課看 Search Console，第 10 課看面板。", "This lesson needs no page. Lesson 6 uses Search Console and lesson 10 uses the dashboard.")
    L, used = [t(f"# 第 {number} 課可以用的頁面", f"# Pages for lesson {number}"), ""], set()
    if len(ok) == 1:
        heads = [x for h, x in ok[0]["outline"] if h == "h2"]
        L += [t("工具只找到這一頁，就從裡面挑一段來做。", "The tool found only this page, so choose one part of it. ") + (t("段落有：", "Its parts: ") + listed(heads[:12]) + t("。", ". ") if heads else "") + t("什麼時候該拆成幾頁，看 `core/situations.md` 的「網站只有一頁」。", "For when to split it, see “A one-page website” in `core/situations.en.md`."), "", f"- {ok[0]['url']}", ""]
    for why, items in plan[number]:
        rows = {}
        for u, d in items:
            if u in rows:
                rows[u] += [d] if len(rows[u]) < 3 else []
            elif u not in used and len(rows) < 5:
                rows[u] = [d]
        used |= set(rows)
        if rows:
            L += [f"**{why}**", *(f"- {u}" + t(" — ", ": ") + d[0] if len(d) == 1 else "\n  - ".join([f"- {u}", *d]) for u, d in rows.items()), ""]
    return "\n".join(L + [t("這是程式依規則挑的。先打開看過，再選和生意最有關的一頁。", "The tool picked these by rule. Open them first, then choose the one closest to the business.")]) if used or len(ok) == 1 else t("找不到適合的頁面。請使用者選一個最重要的產品或服務。", "No suitable page found. Ask the user for their most important product or service.")


def voice():
    """統計這個網站實際最常出現的空話，讓去 AI 腔可以針對這家公司。"""
    _, ok = pages()
    count, where, example = Counter(), {}, {}
    for p in ok:
        for m, why in copy_check.style_hits(p["description"] + "\n" + p["text"], p["lang"] if p["lang"] in copy_check.STYLE else None):
            k = (p["lang"], why)
            count[k] += 1
            where.setdefault(k, set()).add(p["path"])
            example.setdefault(k, Counter())[m[:30].lower()] += 1
    f = store.doc("phrases")
    L = [t("# 這個網站最常見的空話", "# Stock phrases this website uses most"), "", t(f"統計 {len(ok)} 頁。次數只代表常見，不代表一定要改；有事實支持的可以保留。", f"Counted over {len(ok)} pages. A high count means common, not wrong. Keep anything a fact supports."), "",
         t("| 語言 | 常見的字 | 次數 | 頁數 | 怎麼改 |", "| Language | Common wording | Count | Pages | How to change it |"), "|---|---|---:|---:|---|"]
    L += [f"| {l} | {listed(f'`{w}`' for w, _ in example[(l, why)].most_common(4))} | {n} | {len(where[(l, why)])} | {why} |" for (l, why), n in count.most_common(15)] or [t("| | 沒有明顯的空話 | | | |", "| | No obvious stock phrases | | | |")]
    f.write_text("\n".join(L) + "\n", encoding="utf-8")
    return f
