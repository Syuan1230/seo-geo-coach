"""改版、換平台或搬家之後，逐一檢查舊網址現在到哪裡：照常打開、轉對了、全部轉到首頁，還是打不開。"""
import csv
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import urlsplit

import gsc_report
import store
from i18n import t
from site_audit import FILES, REFUSED, explain, fetch, mark, path_of, reason
from textkit import parse

LIMIT = 300
ROOT = re.compile(r"/?(?:[a-z]{2}(?:-[a-z]{2,4})?/?)?(?:(?:index|home|default)(?:\.\w+)?)?/?$", re.I)


def old_pages(files=()):
    """舊網址和當時的標題。沒有指定檔案，就用每次全站檢查留下的紀錄。"""
    folder, seen, given = store.data_dir(), {}, {}
    for f in [*sorted((folder / "history").glob("audit-*.json")), *folder.glob("latest-audit.json")]:
        for p in json.loads(f.read_text(encoding="utf-8"))["pages"]:
            if p["status"] == 200 and p["kind"] != "util":
                seen[mark(p["url"])] = (p["url"], p["title"])
    for f in map(Path, files):
        table = f.suffix.lower() in (".csv", ".zip", ".xlsx")
        found = [x["name"] for x in gsc_report.load(f)["page"]] if table else []
        if not found and f.suffix.lower() not in (".zip", ".xlsx"):
            found = re.findall(r"https?://[^\s\"'<>,，]+", f.read_text(encoding="utf-8-sig", errors="replace"))
        for u in found:
            if not FILES.search(urlsplit(u).path):
                given[mark(u)] = seen.get(mark(u), (u, ""))
    return list((given if files else seen).values())


def words(title, brand):
    """比對標題用：拿掉品牌和符號。"""
    for b in brand:
        title = re.sub(re.escape(b), "", title, flags=re.I) if b else title
    return re.sub(r"[\W_]+", "", title.lower())


def closest(title, pages, brand):
    """新網站上標題最像的一頁。差太多就不建議。"""
    want = words(title, brand)
    best = max(((SequenceMatcher(None, want, words(p["title"], brand)).ratio(), p) for p in pages), key=lambda x: x[0], default=(0, None)) if want else (0, None)
    return best[1] if best[0] >= 0.6 else None


def check(cfg, files=(), get=fetch, seconds=90):
    until = time.monotonic() + seconds if seconds else None
    todo = old_pages(files)
    if not todo:
        raise SystemExit(t("沒有舊網址可以檢查。改版前要先執行過 audit，或用 --from 給一份舊網址清單（文字檔、CSV 或 Search Console 匯出檔）。",
                           "There are no old addresses to check. Run audit before the redesign, or use --from with a list of old addresses (text, CSV or a Search Console export)."))
    brand = [*cfg["brand"], cfg["company"]]
    latest = store.read("latest-audit.json", None) or {"pages": []}
    new = [p for p in latest["pages"] if p["status"] == 200 and p["title"]]

    def one(item):
        if until and time.monotonic() > until:
            return None
        url, title = item
        status, final, html = get(url)
        now = parse(html).title if status == 200 else ""
        same = mark(final) == mark(url)
        state = "blocked" if status in REFUSED else "gone" if status != 200 else "same" if same else "home" if ROOT.fullmatch(urlsplit(final).path) and not ROOT.fullmatch(urlsplit(url).path) else "moved"
        return {"url": url, "title": title, "status": status, "state": state, "final": "" if same else final, "now": now}

    with ThreadPoolExecutor(3) as ex:
        rows = list(ex.map(one, todo[:LIMIT]))
    left = len(todo) - sum(r is not None for r in rows)
    rows = [r for r in rows if r]
    if rows and not any(r["status"] for r in rows):
        raise SystemExit(explain(rows[0]["url"], 0))
    dead = {mark(r["url"]) for r in rows if r["state"] in ("gone", "home")}
    pages = [p for p in new if mark(p["url"]) not in dead]
    for r in rows:
        if r["state"] in ("gone", "home") and (p := closest(r["title"], pages, brand)):
            r["to"], r["to_title"] = p["url"], p["title"]
    return rows, left


NAMES = {"gone": ("打不開", "Does not open"), "home": ("被轉到首頁", "Sent to the home page"), "moved": ("轉到別的頁面", "Sent to another page"), "blocked": ("防護擋住，沒檢查到", "Blocked, not checked"), "same": ("照常打開", "Still opens")}


def save(rows):
    """給網站公司的清單，Excel 可以直接打開。"""
    f = store.doc("moved")
    with open(f, "w", encoding="utf-8-sig", newline="") as out:
        w = csv.writer(out)
        w.writerow([t("狀況", "Result"), t("舊網址", "Old address"), t("舊標題", "Old title"), t("現在到", "Now goes to"), t("狀態碼", "Status"), t("建議轉到（請確認）", "Suggested target (please confirm)")])
        for r in sorted(rows, key=lambda r: list(NAMES).index(r["state"])):
            w.writerow([t(*NAMES[r["state"]]), r["url"], r["title"], r["final"], r["status"] or "", r.get("to", "")])
    return f


def markdown(rows, left, file):
    group = {k: [r for r in rows if r["state"] == k] for k in NAMES}
    L = [t("# 舊網址檢查", "# Old addresses"), "", t(f"檢查 {len(rows)} 個：", f"Checked {len(rows)}: ") + t("、", ", ").join(f"{t(*NAMES[k])} {len(v)}" for k, v in group.items() if v)]
    if left:
        L += ["", t(f"還有 {left} 個沒檢查。舊網址很多時，用 --from 給 Search Console 匯出的「網頁」，先查有流量的。", f"{left} were not checked. With many old addresses, use --from with the Pages export from Search Console to check the ones with traffic first.")]
    for k, title in (("gone", t("打不開，要設 301 轉址", "These don't open and need a 301 redirect")), ("home", t("被轉到首頁，改成內容最接近的頁面", "These go to the home page. Send them to the closest page instead"))):
        if group[k]:
            L += ["", f"## {title}", ""]
            for r in group[k][:20]:
                why = f"（{reason(r['status'])}）" if k == "gone" else ""
                hint = t(f" → 建議：{path_of(r['to'])}「{r['to_title']}」", f" → suggested: {path_of(r['to'])} “{r['to_title']}”") if r.get("to") else ""
                L.append(f"- {path_of(r['url'])}{t(why, why.replace('（', ' (').replace('）', ')'))}{hint}")
            if len(group[k]) > 20:
                L.append(t(f"- 另有 {len(group[k]) - 20} 個，見清單", f"- {len(group[k]) - 20} more in the list"))
    if group["moved"]:
        L += ["", t("## 已經轉到新頁，看看內容是不是同一件事", "## Already redirected. Check that the topic is the same"), ""]
        L += [f"- {path_of(r['url'])} → {path_of(r['final'])}" + (t(f"：「{r['title']}」→「{r['now']}」", f": “{r['title']}” → “{r['now']}”") if r["title"] else "") for r in group["moved"][:15]]
    if not group["gone"] and not group["home"]:
        L += ["", t("沒有打不開或被丟到首頁的舊網址。", "No old address is broken or dumped on the home page.")]
    return "\n".join(L + ["", t("完整清單，可以直接給網站公司：", "Full list, ready for the web team: ") + str(file)])
