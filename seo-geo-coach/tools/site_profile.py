"""從網站內容整理公司資料草稿、每一課適合用的頁面，以及這個網站最常見的空話。"""
import re
from collections import Counter
from urllib.parse import urlsplit

import copy_check
import store
from site_audit import grouped

ABOUT = re.compile(r"about|company|profile|story|brand|關於|公司|品牌|会社|概要", re.I)
KIND = {"home": "首頁", "list": "列表頁", "product": "產品頁", "article": "文章", "page": "一般頁面", "util": "購物車、隱私權等功能頁"}


def pages():
    a = store.read("latest-audit.json", None)
    if not a:
        raise SystemExit("還沒檢查過網站。先執行 audit。")
    return a, [p for p in a["pages"] if p["status"] == 200]


def claims(ok, limit=30):
    """公司介紹類頁面上，寫了數字、認證、年份或承諾的句子。"""
    order = sorted((p for p in ok if p["kind"] in ("home", "page", "list")), key=lambda p: (p["kind"] != "home", not ABOUT.search(p["path"] + p["title"]), len(p["path"])))
    out, seen = [], set()
    for p in order[:40]:
        for s in copy_check.sentences(p["description"] + "\n" + p["text"]):
            kinds = [k for k, rx in copy_check.CLAIMS if k != "比較" and re.search(rx, s, re.I)]
            mark = re.sub(r"\W+", "", s.lower())[:60]
            if kinds and mark not in seen and 6 < len(s) < 260:
                seen.add(mark)
                out.append((s, "、".join(kinds), p["path"]))
    return out[:limit]


def draft(cfg):
    """第一次設定時寫出公司資料草稿；已經有就不覆蓋。"""
    f = store.data_dir() / "公司資料.md"
    if f.exists():
        return f, False
    a, ok = pages()
    kinds = Counter(p["kind"] for p in ok)
    clash = [i for i in a["issues"] if i["rule"] == "CONFLICT"]
    L = [f"# {cfg['company'] or urlsplit(cfg['sites'][0]).netloc}｜公司資料", "",
         f"來源是 {a['date']} 的官網。這是「網站上的說法」，**不等於已確認**。確認過的值用 `fact` 指令記下來，以那邊為準。", "",
         "## 公司是做什麼的", "", "（由 AI 讀完首頁、公司介紹和主要產品後填寫，請使用者確認）", "",
         "- 賣什麼、賣給誰：", "- 客人怎麼成交（詢價、下單、預約、來店）：", "- 和同業最不一樣、別人抄不走的一到三件事：", "- 每筆生意大概要多久決定：", "",
         "## 網站現況", "", "、".join(f"{KIND[k]} {n}" for k, n in kinds.most_common()), "",
         "## 網站上寫過、使用前要確認的說法", "", "| 說法 | 類型 | 出現在 |", "|---|---|---|"]
    L += [f"| {s.replace('|', '／')} | {k} | `{p}` |" for s, k, p in claims(ok)] or ["| 沒有找到帶數字或認證的句子 | | |"]
    L += ["", "## 網站自己互相矛盾的地方", ""] + ([f"- {i['detail']}（`{urlsplit(i['url']).path}`）" for i in clash] or ["- 工具沒有找到。AI 讀頁面時看到再補上。"])
    L += ["", "## 不能寫錯的事", "", "（由 AI 整理兩到五條，請使用者確認，再用 `rule` 指令加進檢查。寫法參考技能的 `core/claims.md`）", "", "## 說話的方式", "", "（由 AI 依 `modules/humanize/guide.md` 的「這家公司的聲音」整理）", ""]
    f.write_text("\n".join(L), encoding="utf-8")
    return f, True


def pick(number):
    """第幾課適合用這個網站的哪幾頁，附理由。"""
    a, ok = pages()
    by = {p["url"]: p for p in ok}
    rules = {r: [i for i in items if i["url"] in by] for r, items in grouped(a["issues"])}

    def hit(*names, kinds=None):
        for n in names:
            for i in rules.get(n, []):
                if not kinds or by[i["url"]]["kind"] in kinds:
                    yield i["url"], i["detail"]

    def kind(*ks, rich=True):
        for p in sorted((p for p in ok if p["kind"] in ks and p["words"] > 0), key=lambda p: -p["words"] if rich else p["words"]):
            yield p["url"], f"{KIND[p['kind']]}，內文約 {p['words']} 字"

    dense = sorted(((len({m for k, rx in copy_check.CLAIMS for m in re.findall(rx, p["text"], re.I) if isinstance(m, str)}), p) for p in ok if p["kind"] != "util"), key=lambda x: -x[0])
    inbound = Counter(u.rstrip("/") for p in ok for u in p["links"] if u.rstrip("/") != p["url"].rstrip("/"))
    plan = {
        1: [("空白或太薄、但標題對應重要主題的頁", hit("EMPTY", "THIN")), ("主要產品或服務頁", kind("product", "page"))],
        2: [("說法有風險或互相矛盾", hit("RISK", "CONFLICT")), ("寫了最多數字和宣稱的頁", ((p["url"], f"約 {n} 處要證明") for n, p in dense if n))],
        3: [("有標題但沒內容", hit("EMPTY")), ("內容最少的一般頁面，可能要重寫", kind("page", rich=False))],
        4: [("標題太空、重複，或描述有問題", hit("TITLE_NONE", "TITLE_BARE", "DESC_CODE", "DUP_DESC", "DUP_TITLE")), ("重要但沒有描述", hit("DESC_NONE", kinds=("home", "product", "page")))],
        5: [("說明太少的產品頁", hit("THIN")), ("產品頁", kind("product")), ("服務或一般頁面", kind("page"))],
        7: [("標題相同的頁", hit("DUP_TITLE")), ("站內很少連過去的產品頁或文章", ((p["url"], f"只有 {inbound[p['url'].rstrip('/')]} 頁連過來") for p in sorted((p for p in ok if p["kind"] in ("product", "article", "page")), key=lambda p: inbound[p["url"].rstrip("/")])))],
        8: [("AI 介紹公司時最可能引用", ((p["url"], KIND[p["kind"]]) for p in ok if p["kind"] == "home" or ABOUT.search(p["path"] + p["title"])))],
        9: [("現有文章", kind("article"))],
    }
    if number not in plan:
        return "這一課不用挑頁面。第 6 課看 Search Console，第 10 課看面板。"
    L, used = [f"# 第 {number} 課可以用的頁面", ""], set()
    for why, items in plan[number]:
        rows = []
        for u, d in items:
            if u not in used and len(rows) < 5:
                used.add(u)
                rows.append(f"- {u} — {d}")
        if rows:
            L += [f"**{why}**", *rows, ""]
    return "\n".join(L + ["這是程式依規則挑的。先打開看過，再選和生意最有關的一頁。"]) if used else "找不到適合的頁面。請使用者選一個最重要的產品或服務。"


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
    f = store.data_dir() / "常見空話.md"
    L = ["# 這個網站最常見的空話", "", f"統計 {len(ok)} 頁。次數只代表常見，不代表一定要改；有事實支持的可以保留。", "", "| 語言 | 常見的字 | 次數 | 頁數 | 怎麼改 |", "|---|---|---:|---:|---|"]
    L += [f"| {l} | {'、'.join(f'`{w}`' for w, _ in example[(l, why)].most_common(4))} | {n} | {len(where[(l, why)])} | {why} |" for (l, why), n in count.most_common(15)] or ["| | 沒有明顯的空話 | | | |"]
    f.write_text("\n".join(L) + "\n", encoding="utf-8")
    return f
