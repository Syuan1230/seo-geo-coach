"""分析 Search Console 匯出的 ZIP、Excel 或 CSV。不用 API，也不用登入。"""
import csv
import io
import re
import zipfile
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

import changes
import store
from i18n import listed, t
from site_audit import mark

HEAD = {"clicks": r"click|點擊|点击|クリック", "impressions": r"impression|曝光|展示|表示回数", "position": r"position|排名|順位|掲載"}
WHOLE = r"^(?:date|日期|日付|期間|period)|search type|搜尋類型|搜索类型|検索タイプ"  # 篩選器裡不影響範圍的兩項
KINDS = [("page", r"page|網頁|网页|ページ"), ("query", r"quer|查詢|查询|クエリ"), ("date", r"^(?:date|日期|日付)")]


def number(s):
    s = (s or "").replace(",", "").replace("%", "").strip()
    try:
        return float(s)
    except ValueError:
        return 0.0


def day(s):
    """2026-12-01、2026/12/1，或 Excel 存成數字的日期。"""
    if m := re.match(r"\s*(\d{4})[-/.](\d{1,2})[-/.](\d{1,2})", s):
        return date(*map(int, m.groups()))
    return date(1899, 12, 30) + timedelta(int(float(s))) if re.fullmatch(r"\d{5}(?:\.0)?", s.strip()) else None


def excel(z):
    """只用內建套件讀 xlsx 的每一張表。"""
    def xml(name):
        return ElementTree.fromstring(z.read(name))

    def text(node):
        return "".join(x.text or "" for x in node.iter() if x.tag.endswith("}t"))

    shared = [text(x) for x in xml("xl/sharedStrings.xml")] if "xl/sharedStrings.xml" in z.namelist() else []
    for name in sorted(n for n in z.namelist() if re.match(r"xl/worksheets/sheet\d+\.xml$", n)):
        rows = []
        for r in (x for x in xml(name).iter() if x.tag.endswith("}row")):
            row = {}
            for c in r:
                col = 0
                for ch in re.match(r"[A-Z]*", c.get("r", "")).group(0):
                    col = col * 26 + ord(ch) - 64
                v = next((x.text or "" for x in c if x.tag.endswith("}v")), "")
                row[col - 1 if col else len(row)] = shared[int(v)] if c.get("t") == "s" and v else text(c) if c.get("t") == "inlineStr" else v
            rows.append([row.get(i, "") for i in range(max(row, default=-1) + 1)])
        yield name, rows


def tables(path):
    path = Path(path)
    if path.is_dir():  # 已經解壓縮的匯出檔
        for f in sorted(path.glob("*.csv")):
            yield from tables(f)
    elif path.is_file() and path.suffix.lower() in (".zip", ".xlsx"):
        try:
            with zipfile.ZipFile(path) as z:
                if "xl/workbook.xml" in z.namelist():
                    yield from excel(z)
                for n in z.namelist():
                    if n.lower().endswith(".csv"):
                        yield n, list(csv.reader(io.StringIO(z.read(n).decode("utf-8-sig", "replace"))))
        except (zipfile.BadZipFile, ElementTree.ParseError):
            raise SystemExit(t(f"「{path.name}」打不開，可能沒有下載完整。請重新匯出一次。", f"“{path.name}” can't be opened. The download may be incomplete, so export it again."))
    else:
        yield path.name, list(csv.reader(io.StringIO(store.words_of(path) or "")))


def load(path):
    out = {"query": [], "page": [], "date": [], "filters": {}, "ranked": False}
    for name, rows in tables(path):
        if len(rows) < 2 or len(rows[0]) < 2:
            continue
        head = rows[0]
        if re.match(r"filter|篩選|筛选|フィルタ", head[0], re.I):
            out["filters"] = {r[0]: r[1] for r in rows[1:] if len(r) > 1}
            continue
        # 點閱率的欄名在部分語言也含「點」，所以先排除
        cols = {k: [i for i, h in enumerate(head) if i and re.search(rx, h, re.I) and not re.search(r"CTR|點閱|点击率|クリック率|rate", h, re.I)] for k, rx in HEAD.items()}
        if not cols["impressions"]:
            continue
        out["ranked"] |= bool(cols["position"])
        kind = "page" if rows[1][0].startswith("http") else next((k for k, rx in KINDS if re.search(rx, head[0], re.I)), None)
        for r in rows[1:] if kind else ():
            if len(r) < len(head):
                continue
            one = {"name": r[0], "clicks": number(r[cols["clicks"][0]]) if cols["clicks"] else 0, "impressions": number(r[cols["impressions"][0]]), "position": number(r[cols["position"][0]]) if cols["position"] else 0,
                   "prev": {"clicks": number(r[cols["clicks"][1]]), "impressions": number(r[cols["impressions"][1]]), "position": number(r[cols["position"][1]]) if len(cols["position"]) > 1 else 0} if len(cols["clicks"]) > 1 and len(cols["impressions"]) > 1 else None}
            if kind != "date":
                out[kind].append(one)
            elif d := day(r[0]):
                out["date"].append({**one, "day": d})
    return out


def brand_pattern():
    """公司名和品牌的各種寫法。沒設定就用網域名稱。"""
    s = store.site(False)
    names = [*s["brand"], s["company"], *(urlsplit(x).netloc.removeprefix("www.").split(".")[0] for x in s["sites"])]
    return re.compile("|".join(re.escape(n).replace(r"\ ", r"\s*") for n in names if n) or r"(?!)", re.I)


def owner(query):
    q = query.lower()
    best = None
    for item in store.site(False)["keywords"]:
        for term in item["terms"]:
            words = term.lower().split()
            hit = sum((w.rstrip("s") or w) in q for w in words)
            if hit == len(words) and (best is None or hit > best[0]):
                best = (hit, item["page"])
    return best[1] if best else ""


def trend(days):
    """最近 28 天和前 28 天、去年同期比，並找出掉最多的那一週。"""
    days = sorted(days, key=lambda x: x["day"])
    if len(days) < 56:
        return None
    by, last = {x["day"]: x for x in days}, days[-1]["day"]

    def total(end, n, k="clicks"):
        got = [by[d][k] for d in (end - timedelta(i) for i in range(n)) if d in by]
        return sum(got) if len(got) > n * 0.8 else None

    weeks = [(end, total(end - timedelta(7), 7), total(end, 7)) for end in (last - timedelta(i) for i in range(len(days) - 14))]
    falls = [(b / a - 1, end) for end, a, b in weeks if a and b is not None and a >= 20 and b < a * 0.7]
    worst = min(falls, default=None)
    return {"to": str(last), "now": total(last, 28), "before": total(last - timedelta(28), 28), "year": total(last - timedelta(364), 28), "now_seen": total(last, 28, "impressions"), "before_seen": total(last - timedelta(28), 28, "impressions"),
            "fall": {"from": str(worst[1] - timedelta(6)), "to": str(worst[1]), "change": worst[0]} if worst else None}


def part_of(filters):
    """匯出時有篩選網頁、查詢、國家或裝置，就只代表網站的一部分。"""
    return listed(f"{k} {v}" for k, v in filters.items() if not re.search(WHOLE, k, re.I) or re.search(r"image|video|news|圖片|影片|新聞|图片|视频|新闻|画像|動画|ニュース", v, re.I))


def follow(pages):
    """改過、還沒看結果的頁面。到期而且匯出檔是兩段日期的比較時，把數字存進紀錄。"""
    data, out = changes.progress(), []
    by = {mark(x["name"]): x for x in pages}
    for x in data.get("changes", []):
        if x["page"] and not x["closed"]:
            now = by.get(mark(x["where"]))
            if now and now["prev"] and changes.is_due(x):
                x["seen"] = {k: [now["prev"][k], now[k]] for k in ("clicks", "impressions", "position")}
            out.append({**x, "now": now})
    if any(x.get("seen") for x in out):
        store.write("progress.json", data)
    return sorted(out, key=lambda x: x["look"])


def analyze(path, save=True):
    d = path if isinstance(path, dict) else load(path)
    part = part_of(d.get("filters", {}))
    if not d["query"] and not d["page"]:
        raise SystemExit(t("檔案裡找不到查詢或網頁資料。請在 Search Console「成效」頁按「匯出」，選 Excel 或 CSV，再把整個檔案給我。",
                           "The file has no queries or pages. In Search Console, open Performance, choose Export and pick Excel or CSV, then give me the whole file."))
    if not d["query"] and not d["ranked"]:
        return ai_search(d, save)
    q, own = d["query"], brand_pattern()
    brand = [x for x in q if own.search(x["name"])]
    other = [x for x in q if not own.search(x["name"])]
    total = sum(x["impressions"] for x in q)

    def ctr(x):
        return x["clicks"] / x["impressions"] if x["impressions"] else 0

    near = sorted([x for x in other if 5 <= x["position"] <= 20 and x["impressions"] >= 10], key=lambda x: -x["impressions"])[:15]
    low = sorted([x for x in other + d["page"] if 0 < x["position"] <= 10 and x["impressions"] >= 50 and ctr(x) < 0.01], key=lambda x: -x["impressions"])[:15]
    moved = sorted([x for x in d["page"] if x["prev"] and abs(x["clicks"] - x["prev"]["clicks"]) >= 3], key=lambda x: x["clicks"] - x["prev"]["clicks"])[:10]
    shift = sorted([x for x in q if x["prev"] and (x["clicks"] != x["prev"]["clicks"] or x["impressions"] != x["prev"]["impressions"])],
                   key=lambda x: (-abs(x["clicks"] - x["prev"]["clicks"]), -abs(x["impressions"] - x["prev"]["impressions"])))[:10]
    r = {"date": store.now(), "queries": len(q), "impressions": total, "clicks": sum(x["clicks"] for x in q),
         "brand_clicks": sum(x["clicks"] for x in brand), "nonbrand_clicks": sum(x["clicks"] for x in other),
         "small": total < 300, "near": [{**x, "owner": owner(x["name"])} for x in near], "low_ctr": low, "moved": moved,
         "pages": sorted(d["page"], key=lambda x: -x["impressions"])[:20], "shift": shift, "changed": follow(d["page"]) if save else [], "trend": trend(d["date"]),
         "part": part, "period": next((v for k, v in d.get("filters", {}).items() if re.match(r"date|日期|日付|期間", k, re.I)), "")}
    if save and not part:  # 只有一部分的資料不能蓋掉整個網站的
        store.write("latest-gsc.json", r)
    return r


def ai_search(d, save=True):
    """「生成式 AI 成效報表」的匯出檔：只有網頁、國家、日期、裝置，沒有查詢字和排名。"""
    whole = d["date"] or d["page"]
    r = {"date": store.now(), "ai": True, "impressions": sum(x["impressions"] for x in whole), "clicks": sum(x["clicks"] for x in whole),
         "from": str(min(x["day"] for x in d["date"])) if d["date"] else "", "to": str(max(x["day"] for x in d["date"])) if d["date"] else "",
         "pages": sorted(d["page"], key=lambda x: -x["impressions"])[:20], "trend": trend(d["date"]), "part": part_of(d.get("filters", {}))}
    if save and not r["part"]:
        store.write("latest-ai-search.json", r)
    return r


def change(now, before):
    if now is None or not before:
        return ""
    return t(f"（{now / before - 1:+.0%}）", f" ({now / before - 1:+.0%})")


def trend_lines(x, clicks=True):
    """和前 28 天、去年同期比，以及掉最多的一週。"""
    if not x:
        return []
    L = [t("## 走勢", "## Trend"), ""]
    if x["now"] is not None and x["before"] is not None:
        L += [t(f"- 到 {x['to']} 的 28 天：{x['now']:.0f} 次點擊，前 28 天 {x['before']:.0f} 次", f"- 28 days to {x['to']}: {x['now']:.0f} clicks, {x['before']:.0f} in the 28 days before") + change(x["now"], x["before"])] if clicks else []
        L.append(t(f"- 到 {x['to']} 的 28 天曝光：{x['now_seen']:.0f}，前 28 天 {x['before_seen']:.0f}", f"- Impressions in the 28 days to {x['to']}: {x['now_seen']:.0f}, {x['before_seen']:.0f} before") + change(x["now_seen"], x["before_seen"]))
    if x["year"] and x["now"] is not None:
        L.append(t(f"- 去年同期：{x['year']:.0f} 次點擊", f"- Same time last year: {x['year']:.0f} clicks") + change(x["now"], x["year"]))
    if f := x["fall"]:
        L.append(t(f"- 掉最多的一週：{f['from']} 到 {f['to']}，比前一週少 {-f['change']:.0%}。先想那幾天網站改了什麼。", f"- Biggest weekly fall: {f['from']} to {f['to']}, down {-f['change']:.0%} on the week before. First ask what changed on the website around then."))
    return L + [""]


def ai_markdown(r):
    when = t(f"{r['from']} 到 {r['to']}，", f"From {r['from']} to {r['to']}: ") if r["from"] else ""
    L = [t(f"# Google 的 AI 回答帶來多少人｜{r['date']}", f"# Visitors from Google's AI answers, {r['date']}"), "",
         when + t(f"{r['impressions']:.0f} 次曝光、{r['clicks']:.0f} 次點擊。", f"{r['impressions']:.0f} impressions and {r['clicks']:.0f} clicks."), "",
         t("這是「生成式 AI 成效報表」：只算 Google 的 AI 摘要和 AI 模式，不含 Gemini App 和 ChatGPT。點擊從 2026-12-01 才開始記錄，更早的 0 不代表沒有人點。",
           "This is the Generative AI performance report. It covers AI Overviews and AI Mode in Google Search, not the Gemini app or ChatGPT. Clicks are only recorded from December 1, 2026, so earlier zeros don't mean nobody clicked."), ""]
    L += part_line(r)
    # 點擊從 2026-12-01 才有，兩段都有紀錄才比
    L += trend_lines(r["trend"], bool(r["to"]) and date.fromisoformat(r["to"]) - timedelta(55) >= date(2026, 12, 1))
    L += [t("## AI 回答裡最常出現的頁面", "## Pages shown most in AI answers"), "", t("| 網頁 | 曝光 | 點擊 |", "| Page | Impressions | Clicks |"), "|---|---:|---:|"]
    L += [f"| {urlsplit(x['name']).path or x['name']} | {x['impressions']:.0f} | {x['clicks']:.0f} |" for x in r["pages"][:10]] or ["| | | |"]
    L += ["", t("## 怎麼用", "## What to do with it"), "", t("- 先打開前三頁，確認數字、條件和聯絡方式都是對的。AI 會照著講。", "- Open the first three pages and check the figures, conditions and contact details. AI repeats them."),
          t("- 重要頁面沒有出現時，看它有沒有直接回答客人的問題。", "- If an important page is missing, check whether it answers the customer's question directly."),
          t("- 報表沒有查詢字，想知道是哪些問題，用第 8 課的五題記錄。", "- The report has no queries. Use the five questions from lesson 8 to see which questions bring you up.")]
    return "\n".join(L)


def numbers(old, now):
    """點擊、曝光、點閱率和平均排名；有兩段時寫成改之前 → 改之後。"""
    ctr = lambda x: x["clicks"] / x["impressions"] if x["impressions"] else 0
    show = lambda f: f"{f(old)} → {f(now)}" if old else f(now)
    few = t("。點擊還很少，先看曝光和排名", ". Clicks are still few, so look at impressions and position") if max(now["clicks"], old["clicks"] if old else 0) < 10 else ""
    parts = [(t("點擊 ", "clicks "), lambda x: f"{x['clicks']:.0f}"), (t("曝光 ", "impressions "), lambda x: f"{x['impressions']:.0f}"), (t("點閱率 ", "CTR "), lambda x: f"{ctr(x):.1%}"), (t("平均排名 ", "position "), lambda x: f"{x['position']:.1f}")]
    return t("，", ", ").join(name + show(f) for name, f in parts) + few


def seen(x):
    """存在紀錄裡的數字，面板用。"""
    text = numbers(*({k: v[i] for k, v in x["seen"].items()} for i in (0, 1)))
    return text[0].upper() + text[1:]


def changed_lines(r):
    """改過的頁面有沒有變化。資料對不上時，說明要怎麼匯出才比得出來。"""
    if not r.get("changed"):
        return []
    L = [t("## 改過的頁面", "## Pages you changed"), ""]
    for x in r["changed"]:
        now, due = x["now"], changes.is_due(x)
        head = f"- {changes.name(x)}{t('（', ' (')}{x['date']}{t('）', ') ')}{x['what']}{t('：', ': ')}"
        if not due:
            L.append(head + t(f"{x['look']} 再看，現在還太早", f"look again on {x['look']}, it is too early now"))
        elif not now:
            L.append(head + t("這份資料裡沒有這一頁。", "this page is not in the data. ") + changes.how(x))
        elif not now["prev"]:
            L.append(head + numbers(None, now) + t("。只有一段期間，看不出差別。", ". There is only one period, so you can't see a difference. ") + changes.how(x))
        else:
            a, b, c, e = changes.windows(x)
            L.append(head + numbers(now["prev"], now))
            L.append("  - " + t(f"要看這次修改，兩段日期應該是 {a} 到 {b}，對 {c} 到 {e}", f"To judge this change, the two periods should be {a} to {b} against {c} to {e}") + (t(f"。這份檔案寫的是「{r['period']}」", f". This file says “{r['period']}”") if r["period"] else ""))
    return L + [""]


def part_line(r):
    return [t(f"> 這份資料有篩選：{r['part']}。只代表這一部分，不會蓋掉整個網站的紀錄。", f"> This export is filtered: {r['part']}. It covers only that part and does not replace the record for the whole site."), ""] if r.get("part") else []


def shift_lines(rows):
    if not rows:
        return []
    L = [t("## 變化最大的查詢", "## Queries that changed most"), "", t("| 查詢 | 點擊 | 曝光 | 平均排名 |", "| Query | Clicks | Impressions | Position |"), "|---|---|---|---|"]
    return L + [f"| {x['name']} | " + " | ".join(f"{x['prev'][k]:.{n}f} → {x[k]:.{n}f}" for k, n in (("clicks", 0), ("impressions", 0), ("position", 1))) + " |" for x in rows] + [""]


def markdown(r):
    if r.get("ai"):
        return ai_markdown(r)
    none = t("沒有符合的項目", "Nothing matches")
    L = [t(f"# Search Console 分析｜{r['date']}", f"# Search Console report, {r['date']}"), "",
         t(f"查詢表共 {r['queries']} 個查詢、{r['impressions']:.0f} 次曝光、{r['clicks']:.0f} 次點擊。", f"The query table has {r['queries']} queries, {r['impressions']:.0f} impressions and {r['clicks']:.0f} clicks."),
         t(f"品牌點擊 {r['brand_clicks']:.0f}，**非品牌點擊 {r['nonbrand_clicks']:.0f}**。非品牌比較接近新客。", f"Brand clicks: {r['brand_clicks']:.0f}. **Non-brand clicks: {r['nonbrand_clicks']:.0f}.** Non-brand searches are closer to new customers."), "",
         t("Google 會隱藏部分查詢，所以這裡的總和可能比整站數字小。", "Google hides some queries, so these totals can be smaller than the figures for the whole site."), ""]
    L += part_line(r)
    if r["small"]:
        L += [t("> 資料量很小，先當線索，不要下結論。", "> There is very little data. Treat it as a hint, not a conclusion."), ""]
    L += trend_lines(r.get("trend")) + changed_lines(r) + shift_lines(r.get("shift"))
    L += [t("## 快到第一頁的查詢（平均排名 5–20）", "## Queries close to page one (average position 5–20)"), "",
          t("| 查詢 | 曝光 | 點擊 | 平均排名 | 應該由哪頁負責 |", "| Query | Impressions | Clicks | Position | Page in charge |"), "|---|---:|---:|---:|---|"]
    L += [f"| {x['name']} | {x['impressions']:.0f} | {x['clicks']:.0f} | {x['position']:.1f} | {x['owner'] or t('尚未分配', 'Not assigned')} |" for x in r["near"]] or [f"| {none} | | | | |"]
    L += ["", t("## 看得到但很少人點", "## Seen but rarely clicked"), "", t("| 查詢或網頁 | 曝光 | 點擊 | 平均排名 |", "| Query or page | Impressions | Clicks | Position |"), "|---|---:|---:|---:|"]
    L += [f"| {x['name']} | {x['impressions']:.0f} | {x['clicks']:.0f} | {x['position']:.1f} |" for x in r["low_ctr"]] or [f"| {none} | | | |"]
    if r["moved"]:
        L += ["", t("## 點擊變化最大的頁面", "## Pages whose clicks changed most"), ""] + [f"- {urlsplit(x['name']).path or x['name']}{t('：', ': ')}{x['prev']['clicks']:.0f} → {x['clicks']:.0f}" for x in r["moved"]]
    L += ["", t("這些是要人工查看的候選，不是一定要改。先選一個，打開頁面和實際搜尋結果再決定。", "These are candidates to look at, not a to-do list. Pick one, open the page and the real search results, then decide.")]
    return "\n".join(L)


def demo():
    """還沒有權限時的練習資料：一家虛構的麵包店。"""
    rows = t([("小麥日常", 62, 88, 1.2), ("小麥日常 菜單", 18, 41, 1.4), ("台南 鮮奶吐司", 6, 420, 8.3), ("台南 麵包店 推薦", 1, 960, 14.6), ("鮮奶吐司 保存", 2, 610, 7.9), ("貝果 怎麼加熱", 9, 1240, 6.2), ("中西區 早餐", 0, 310, 18.7), ("吐司 冷凍 多久", 0, 540, 9.1), ("無奶油 吐司", 3, 95, 5.4), ("生日蛋糕 台南", 0, 130, 32.0)],
             [("good day bread", 62, 88, 1.2), ("good day bread menu", 18, 41, 1.4), ("sourdough bakery near me", 6, 420, 8.3), ("best bakery springfield", 1, 960, 14.6), ("how to store sourdough", 2, 610, 7.9), ("how to reheat bagels", 9, 1240, 6.2), ("breakfast downtown", 0, 310, 18.7), ("can you freeze bread", 0, 540, 9.1), ("dairy free loaf", 3, 95, 5.4), ("birthday cake springfield", 0, 130, 32.0)])
    own = re.compile(t("小麥日常", "good day bread"))
    q = [{"name": n, "clicks": c, "impressions": i, "position": p, "prev": None} for n, c, i, p in rows]
    today = date.today()
    days = [{"name": "", "day": today - timedelta(i), "clicks": 6 if i < 20 else 11, "impressions": 150 if i < 20 else 160, "position": 9, "prev": None} for i in range(90)]
    r = analyze({"query": q, "page": [], "date": days}, save=False)
    brand = sum(x["clicks"] for x in q if own.search(x["name"]))
    return {**r, "brand_clicks": brand, "nonbrand_clicks": r["clicks"] - brand, "near": [x for x in r["near"] if not own.search(x["name"])]}
