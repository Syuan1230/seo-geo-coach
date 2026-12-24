"""分析 Search Console 匯出的 ZIP 或 CSV。不用 API，也不用登入。"""
import csv
import io
import re
import zipfile
from pathlib import Path
from urllib.parse import urlsplit

import store
from i18n import t

HEAD = {"clicks": r"click|點擊|点击|クリック", "impressions": r"impression|曝光|展示|表示回数", "position": r"position|排名|順位|掲載"}


def number(s):
    s = (s or "").replace(",", "").replace("%", "").strip()
    try:
        return float(s)
    except ValueError:
        return 0.0


def tables(path):
    path = Path(path)
    if path.suffix.lower() == ".zip":
        with zipfile.ZipFile(path) as z:
            for n in z.namelist():
                if n.lower().endswith(".csv"):
                    yield n, z.read(n)
    else:
        yield path.name, path.read_bytes()


def load(path):
    out = {"query": [], "page": [], "previous": {}}
    for name, raw in tables(path):
        rows = list(csv.reader(io.StringIO(raw.decode("utf-8-sig", "replace"))))
        if len(rows) < 2 or len(rows[0]) < 4:
            continue
        head = rows[0]
        # 點閱率的欄名在部分語言也含「點」，所以先排除
        cols = {k: [i for i, h in enumerate(head) if i and re.search(rx, h, re.I) and not re.search(r"CTR|點閱|点击率|クリック率|rate", h, re.I)] for k, rx in HEAD.items()}
        if not cols["clicks"] or not cols["impressions"]:
            continue
        first = head[0]
        kind = "page" if re.search(r"page|網頁|网页|ページ", first, re.I) or rows[1][0].startswith("http") else "query" if re.search(r"quer|查詢|查询|クエリ", first, re.I) else None
        if not kind:
            continue
        for r in rows[1:]:
            if len(r) < len(head):
                continue
            out[kind].append({"name": r[0], "clicks": number(r[cols["clicks"][0]]), "impressions": number(r[cols["impressions"][0]]),
                              "position": number(r[cols["position"][0]]) if cols["position"] else 0,
                              "prev": {"clicks": number(r[cols["clicks"][1]]), "impressions": number(r[cols["impressions"][1]])} if len(cols["clicks"]) > 1 and len(cols["impressions"]) > 1 else None})
    return out


def brand_pattern():
    """公司名和品牌的各種寫法。沒設定就用網域名稱。"""
    s = store.site()
    names = [*s["brand"], s["company"], *(urlsplit(x).netloc.removeprefix("www.").split(".")[0] for x in s["sites"])]
    return re.compile("|".join(re.escape(n).replace(r"\ ", r"\s*") for n in names if n) or r"(?!)", re.I)


def owner(query):
    q = query.lower()
    best = None
    for item in store.site()["keywords"]:
        for term in item["terms"]:
            words = term.lower().split()
            hit = sum((w.rstrip("s") or w) in q for w in words)
            if hit == len(words) and (best is None or hit > best[0]):
                best = (hit, item["page"])
    return best[1] if best else ""


def analyze(path):
    d = load(path)
    if not d["query"] and not d["page"]:
        raise SystemExit(t("檔案裡找不到查詢或網頁資料。請在 Search Console「成效」頁按「匯出」，選 CSV，再把整個 ZIP 給我。",
                           "The file has no queries or pages. In Search Console, open Performance, choose Export and CSV, then give me the whole ZIP."))
    q, own = d["query"], brand_pattern()
    brand = [x for x in q if own.search(x["name"])]
    other = [x for x in q if not own.search(x["name"])]
    total = sum(x["impressions"] for x in q)

    def ctr(x):
        return x["clicks"] / x["impressions"] if x["impressions"] else 0

    near = sorted([x for x in other if 5 <= x["position"] <= 20 and x["impressions"] >= 10], key=lambda x: -x["impressions"])[:15]
    low = sorted([x for x in other + d["page"] if 0 < x["position"] <= 10 and x["impressions"] >= 50 and ctr(x) < 0.01], key=lambda x: -x["impressions"])[:15]
    moved = sorted([x for x in d["page"] if x["prev"] and abs(x["clicks"] - x["prev"]["clicks"]) >= 3], key=lambda x: x["clicks"] - x["prev"]["clicks"])[:10]
    r = {"date": store.now(), "queries": len(q), "impressions": total, "clicks": sum(x["clicks"] for x in q),
         "brand_clicks": sum(x["clicks"] for x in brand), "nonbrand_clicks": sum(x["clicks"] for x in other),
         "small": total < 300, "near": [{**x, "owner": owner(x["name"])} for x in near], "low_ctr": low, "moved": moved,
         "pages": sorted(d["page"], key=lambda x: -x["impressions"])[:20]}
    store.write("latest-gsc.json", r)
    return r


def markdown(r):
    none = t("沒有符合的項目", "Nothing matches")
    L = [t(f"# Search Console 分析｜{r['date']}", f"# Search Console report, {r['date']}"), "",
         t(f"查詢表共 {r['queries']} 個查詢、{r['impressions']:.0f} 次曝光、{r['clicks']:.0f} 次點擊。", f"The query table has {r['queries']} queries, {r['impressions']:.0f} impressions and {r['clicks']:.0f} clicks."),
         t(f"品牌點擊 {r['brand_clicks']:.0f}，**非品牌點擊 {r['nonbrand_clicks']:.0f}**。非品牌比較接近新客。", f"Brand clicks: {r['brand_clicks']:.0f}. **Non-brand clicks: {r['nonbrand_clicks']:.0f}.** Non-brand searches are closer to new customers."), "",
         t("Google 會隱藏部分查詢，所以這裡的總和可能比整站數字小。", "Google hides some queries, so these totals can be smaller than the figures for the whole site."), ""]
    if r["small"]:
        L += [t("> 資料量很小，先當線索，不要下結論。", "> There is very little data. Treat it as a hint, not a conclusion."), ""]
    L += [t("## 快到第一頁的查詢（平均排名 5–20）", "## Queries close to page one (average position 5–20)"), "",
          t("| 查詢 | 曝光 | 點擊 | 平均排名 | 應該由哪頁負責 |", "| Query | Impressions | Clicks | Position | Page in charge |"), "|---|---:|---:|---:|---|"]
    L += [f"| {x['name']} | {x['impressions']:.0f} | {x['clicks']:.0f} | {x['position']:.1f} | {x['owner'] or t('尚未分配', 'Not assigned')} |" for x in r["near"]] or [f"| {none} | | | | |"]
    L += ["", t("## 看得到但很少人點", "## Seen but rarely clicked"), "", t("| 查詢或網頁 | 曝光 | 點擊 | 平均排名 |", "| Query or page | Impressions | Clicks | Position |"), "|---|---:|---:|---:|"]
    L += [f"| {x['name']} | {x['impressions']:.0f} | {x['clicks']:.0f} | {x['position']:.1f} |" for x in r["low_ctr"]] or [f"| {none} | | | |"]
    if r["moved"]:
        L += ["", t("## 點擊變化最大的頁面", "## Pages whose clicks changed most"), ""] + [f"- {urlsplit(x['name']).path or x['name']}{t('：', ': ')}{x['prev']['clicks']:.0f} → {x['clicks']:.0f}" for x in r["moved"]]
    L += ["", t("這些是要人工查看的候選，不是一定要改。先選一個，打開頁面和實際搜尋結果再決定。", "These are candidates to look at, not a to-do list. Pick one, open the page and the real search results, then decide.")]
    return "\n".join(L)
