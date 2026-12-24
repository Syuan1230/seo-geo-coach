"""改過什麼、什麼時候回來看。改寫前先存舊內容；上線後記下差別，時間到了用一樣長的兩段日期比較。"""
import re
from datetime import date, timedelta

import store
from i18n import t, tr
from site_audit import mark, path_of

LOOK = 30  # Search Console 的資料晚兩天左右，滿 30 天才看得到改完之後完整的 28 天
KEEP = ("title", "description", "words")


def progress():
    return store.read("progress.json", {})


def rows():
    return progress().get("changes", [])


def is_page(where):
    """網址或路徑才去讀網頁；「Google 商家檔案」這種地方只留紀錄。"""
    return where.startswith("/") or "." in where or where[1:2] == ":"


def as_text(p):
    return "\n".join([p["url"], t("標題：", "Title: ") + p["title"], t("描述：", "Description: ") + p["description"], "H1: " + " / ".join(p["h1"]), "", p["text"], ""])


def drafts():
    folder = store.data_dir().parent / tr(store.FILES["drafts"])
    folder.mkdir(exist_ok=True)
    return folder


def keep_old(p):
    """改寫前先存一份舊內容。還沒用 change 記下來之前，一直用第一次存的那份當「改之前」。"""
    folder, data, text = drafts(), progress(), as_text(p)
    kept = data.get("before", {}).get(mark(p["url"]))
    if kept and (folder / kept["file"]).exists() and (folder / kept["file"]).read_text(encoding="utf-8") == text:
        return folder / kept["file"]
    slug = re.sub(r"[^\w.-]+", "-", p["path"].split("?")[0]).strip("-.")[-60:] or t("首頁", "home")
    n, f = 1, None
    while f is None or f.exists() and f.read_text(encoding="utf-8") != text:
        f = folder / f"{slug}-{t('改之前', 'before')}-{date.today()}{f'-{n}' if n > 1 else ''}.txt"
        n += 1
    f.write_text(text, encoding="utf-8")
    if not kept or kept["date"] < str(date.today() - timedelta(60)):
        data.setdefault("before", {})[mark(p["url"])] = {**{k: p[k] for k in KEEP}, "date": str(date.today()), "file": f.name}
        store.write("progress.json", data)
    return f


def kept(where):
    """brief 替這一頁存的舊內容；已經用 change 記下來的，找最近一次。"""
    data = progress()
    names = [b["file"] for url, b in data.get("before", {}).items() if same({"page": True, "where": "https://" + url}, where)]
    names += [x["before"]["file"] for x in reversed(data.get("changes", [])) if x["page"] and same(x, where) and (x["before"] or {}).get("file")]
    return next((drafts() / n for n in names if (drafts() / n).is_file()), None)


def diff(old, new):
    """標題、描述和字數變成什麼。"""
    none = t("沒有", "None")
    names = {"title": t("標題", "Title"), "description": t("描述", "Description"), "words": t("字數", "Words")}
    return [f"- {names[k]}{t('：', ': ')}{(old[k] or none)!s:.120} → {(new[k] or none)!s:.120}" for k in KEEP if old[k] != new[k] and (k != "words" or abs(old[k] - new[k]) > 5)]


def untouched(p, old):
    """線上的內容和改之前一模一樣，多半是還沒上線。"""
    if old and "file" in old:
        f = drafts() / old["file"]
        return f.exists() and f.read_text(encoding="utf-8").split("\n")[4:] == as_text(p).split("\n")[4:] and not diff(old, p)
    return bool(old) and not diff(old, p) and old.get("text") == p["text"][:6000]


def before(p, old):
    """改之前的樣子：先找 brief 存的，沒有就用上次檢查的。"""
    return progress().get("before", {}).get(mark(p["url"])) or old


def record(where, what, why="", look=LOOK, p=None, old=None):
    today, data = date.today(), progress()
    one = {"date": str(today), "where": p["url"] if p else where, "page": bool(p), "what": what, "why": why, "look": str(today + timedelta(look)),
           "before": {k: old.get(k) for k in (*KEEP, "date", "file") if k in old} if old else None, "after": {k: p[k] for k in KEEP} if p else None, "result": "", "closed": ""}
    if p:
        data.get("before", {}).pop(mark(p["url"]), None)
    data.setdefault("changes", []).append(one)
    store.write("progress.json", data)
    return one


def same(x, where):
    if not x["page"]:
        return x["where"].casefold() == where.casefold()
    return mark(x["where"]) == mark(where) if "://" in where else path_of(x["where"]).strip("/") == where.strip("/")


def close(where, result):
    """記下結果。同一個地方改過好幾次時，先結束最早的那一筆。"""
    data = progress()
    one = next((x for x in data.get("changes", []) if not x["closed"] and same(x, where)), None)
    if one:
        one.update(result=result, closed=str(date.today()))
        store.write("progress.json", data)
    return one


def waiting():
    """還沒看結果的，快到期的排前面。"""
    return sorted((x for x in rows() if not x["closed"]), key=lambda x: x["look"])


def is_due(x):
    return not x["closed"] and x["look"] <= str(date.today())


def name(x):
    return path_of(x["where"]) if x["page"] else x["where"]


def windows(x):
    """改完之後和改之前，各取一樣長的整數週，星期幾才對得上。改的那一天不算。"""
    day, look = date.fromisoformat(x["date"]), date.fromisoformat(x["look"])
    n = max(7, ((look - day).days - 2) // 7 * 7)
    return [str(d) for d in (day + timedelta(1), day + timedelta(n), day - timedelta(n), day - timedelta(1))]


def how(x):
    """回來看的時候怎麼比。"""
    if not x["page"]:
        return t("回到那裡看數字，和改之前比。", "Go back there and compare the figures with those from before.")
    a, b, c, d = windows(x)
    return t(f"在 Search Console 的「成效」把日期設成「比較」：{a} 到 {b}，對 {c} 到 {d}，再用「網頁」篩選 {name(x)}。",
             f"In Search Console, open Performance and set the date to Compare: {a} to {b} against {c} to {d}. Then filter by page {name(x)}.")


def one_line(x):
    head = f"{name(x)}{t('（', ' (')}{x['date']}{t('）：', '): ')}{x['what']}"
    if x["closed"]:
        return head + t("。結果：", ". Result: ") + x["result"]
    return head + (t("。該回來看了", ". Time to look again") if is_due(x) else t(f"。{x['look']} 回來看", f". Look again on {x['look']}"))


def overview(last=5):
    """給 status 用：該看的附上怎麼比，其他只列一行。"""
    L = []
    for x in waiting():
        L.append("- " + one_line(x) + (t("。", ". ") + how(x) if is_due(x) else ""))
    done = [x for x in rows() if x["closed"]][-last:]
    return L + ["- " + one_line(x) for x in done]
