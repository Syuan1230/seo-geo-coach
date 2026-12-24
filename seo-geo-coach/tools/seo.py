#!/usr/bin/env python3
"""SEO／GEO 教練工具。任何網站都能用，只需要 Python 3.9 以上，不用安裝套件。

第一次
  python tools/seo.py setup <網址> [其他語言的網址]   建立這個網站的資料夾、檢查網站、整理公司資料草稿
  python tools/seo.py site --company 名稱 --brand "寫法1,寫法2" --type b2b --goal 詢價 --editor 自己 --industry food
  python tools/seo.py rule "<會出現的字>" --why "<為什麼、改成什麼>" [--unless "<有這個字就沒問題>"]
  python tools/seo.py keyword <頁面路徑> "字1, 字2"    這一頁負責哪些搜尋字
  python tools/seo.py question 1 "<問 AI 的題目>"      第 8 課固定問的五題

平常
  python tools/seo.py audit [--from 檔案...]          檢查全站，更新面板；--from 使用「收集頁面.html」存的檔案
  python tools/seo.py page <網址>                     檢查一頁
  python tools/seo.py brief <網址>                    整理改寫這頁需要的資料
  python tools/seo.py pick <課號>                     這一課適合用哪幾頁
  python tools/seo.py check <文字檔> [--before 舊稿]  檢查用詞、AI 腔、術語，並比對事實有沒有變
  python tools/seo.py voice                           統計這個網站最常見的空話
  python tools/seo.py term "<名稱>" --zh … --en … --ja … --avoid "…" --source "誰確認"
  python tools/seo.py term "<名稱>" --seen "<看到的寫法>" --ask "<要問的問題>"
  python tools/seo.py fact "<項目>" "<值>" --source "誰確認"
  python tools/seo.py gsc <匯出的 ZIP>                分析 Search Console 資料
  python tools/seo.py ai --tool ChatGPT --question 1 --mentioned yes [--cited 網址] [--wrong 說明]
  python tools/seo.py lesson 1 --state 3 --evidence "…"   0 未開始 1 示範 2 共做 3 獨立 4 七天後仍會
  python tools/seo.py handoff                         產生給 SEO 公司或網站公司的問題清單
  python tools/seo.py panel                           重新產生面板
"""
import argparse
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
if sys.version_info < (3, 9):
    sys.exit("需要 Python 3.9 以上。")
for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")

import copy_check
import gsc_report
import panel
import site_profile
import site_audit
import store

HOWTO = """網站防護不接受這支工具，網站本身沒有壞。改用你自己的瀏覽器收集：
  1. 打開工作資料夾裡的「收集頁面.html」，照畫面操作
  2. 檔案會存到「下載」資料夾
  3. 再執行一次 audit，會自動讀取
想長期省掉這一步，請網站公司放行 User-Agent「seo-geo-coach/1.0」。"""


def split(text):
    return [x.strip() for x in re.split(r"[,，、\n]", text or "") if x.strip()]


def apply_site(cfg, x):
    for k in ("company", "goal", "editor", "vendor", "market"):
        if getattr(x, k, None):
            cfg[k] = getattr(x, k)
    if getattr(x, "type", None):
        cfg["type"] = x.type
    if getattr(x, "lang", None):
        cfg["main_lang"] = x.lang
    if getattr(x, "brand", None):
        cfg["brand"] = split(x.brand)
    if getattr(x, "industry", None) is not None:
        known, want = store.core("claims.json"), split(x.industry)
        if bad := [i for i in want if i not in known]:
            names = "、".join(f"{k}（{v['name']}）" for k, v in known.items())
            sys.exit(f"沒有這個行業代號：{'、'.join(bad)}。可用：{names}")
        cfg["industries"] = want
    for a in getattr(x, "add_site", None) or []:
        if (o := site_audit.base_of(a if "://" in a else "https://" + a)) not in cfg["sites"]:
            cfg["sites"].append(o)
    for spec in getattr(x, "page_type", None) or []:
        k, _, pats = spec.partition("=")
        if k not in ("product", "article", "list", "page", "util", "home") or not pats:
            sys.exit('--page-type 的格式是 種類=路徑，例如 product="/menu/*"。種類：product、article、list、page、util')
        cfg["page_types"][k] = split(pats)
    return cfg


def one_page(url):
    cfg = store.site()
    if len(url) > 2 and url[1] == ":":  # Git Bash 會把 /about 改成磁碟路徑
        url = "/" + url.replace("\\", "/").rsplit("/", 1)[-1]
    if not re.match(r"https?://", url):
        url = cfg["sites"][0] + "/" + url.lstrip("/")
    site = next((s for s in cfg["sites"] if site_audit.same_site(url, s)), None)
    if not site:
        sys.exit(f"這個網址不屬於目前的網站：{'、'.join(cfg['sites'])}")
    status, final, html = site_audit.fetch(url)
    if status in (401, 403, 429):
        get = site_audit.collected(cfg["sites"])
        status, final, html = get(url) if get else (0, url, "")
        if status != 200:
            sys.exit(HOWTO + "\n只看這一頁的話，也可以直接用瀏覽器打開，把標題、描述和內文貼給 AI。")
        print(f"（使用 {get.when} 收集的資料，不是即時內容）\n")
    p = site_audit.extract(site, url, status, html, cfg, final)
    return cfg, p, site_audit.check([p], {}, {**cfg, "_sampled": True, "type": ""})


def show_page(p, issues):
    print(f"# {p['url']}\n\n- 狀態：{p['status'] or '連線失敗'}\n- 種類：{site_profile.KIND[p['kind']]}\n- 標題：{p['title'] or '沒有'}\n- 描述：{p['description'] or '沒有'}\n- H1：{'、'.join(p['h1']) or '沒有'}\n- 內文：約 {p['words']} 字\n- 結構化資料：{'、'.join(p['schema']) or '沒有'}\n\n## 要處理的")
    for rule, items in site_audit.grouped(issues):
        r = site_audit.RULES[rule]
        print(f"- P{r[0]} {r[1]}：{items[0]['detail']}。{r[3]}（{r[4]}）")
    if not issues:
        print("- 自動檢查沒有找到問題。內容好不好仍要人工判斷。")


def audit(cfg, files=None, limit=0):
    """回傳結果；網站擋住工具而且還沒有收集檔時回傳 None。"""
    try:
        get = site_audit.collected(cfg["sites"], files) if files is not None else None
        if files is not None and not get:
            sys.exit("下載資料夾裡找不到收集的檔案。\n" + HOWTO)
        r = site_audit.run(cfg, get or site_audit.fetch, limit=limit, delay=0 if get else 0.15)
    except site_audit.Blocked:
        get = site_audit.collected(cfg["sites"])
        if not get:
            print(HOWTO)
            return None
        print(f"網站防護擋住工具，改用 {get.when} 收集的檔案。")
        r = site_audit.run(cfg, get, limit=limit, delay=0)
    out = store.data_dir() / "檢查報告.md"
    out.write_text(site_audit.markdown(r, cfg), encoding="utf-8")
    for rule, items in site_audit.grouped(r["issues"]):
        print(f"P{site_audit.RULES[rule][0]}  {len(items):>4}  {site_audit.RULES[rule][1]}")
    print(f"\n報告：{out}")
    return r


def setup(x):
    first = x.url[0] if "://" in x.url[0] else "https://" + x.url[0]
    status, final, html = site_audit.fetch(first)
    if status == 0 and "://" not in x.url[0]:
        status, final, html = site_audit.fetch("http://" + x.url[0])
    landed = final if status == 200 else first
    root_ok = urlsplit(landed).path in ("", "/") or site_audit.fetch(site_audit.origin(landed) + "/")[0] == 200
    base = site_audit.base_of(landed, root_ok)
    if status == 200 and landed.rstrip("/") != base:  # 給的是內頁時，另外讀首頁
        html = site_audit.fetch(base + "/")[2] or html
    where = urlsplit(base)
    folder = store.home() / re.sub(r"[^\w.-]", "-", x.folder or site_audit.bare(where.netloc) + where.path)
    if not (folder / store.DATA / "site.json").exists() and status not in (200, 401, 403, 429):
        sys.exit(f"打不開 {first}（狀態 {status or '連線失敗'}）。先確認網址有沒有打錯，再用瀏覽器開開看。沒有建立資料夾。")
    (folder / store.DATA).mkdir(parents=True, exist_ok=True)
    store.os.environ["SEO_DATA"] = str(folder / store.DATA)
    for f in (store.ROOT / "work-folder" / "site").iterdir():
        if f.suffix not in ((".command",) if store.os.name == "nt" else (".bat",)):
            shutil.copy2(f, folder / f.name)
            if f.suffix == ".command":
                (folder / f.name).chmod(0o755)
    (folder / "稿件").mkdir(exist_ok=True)

    cfg = {**store.EMPTY, **store.read("site.json", {})}
    cfg["sites"] = list(dict.fromkeys([*cfg["sites"], base, *(site_audit.base_of(u if "://" in u else "https://" + u) for u in x.url[1:])]))
    home = site_audit.extract(base, base + "/", 200, html, cfg) if status == 200 else None
    if home:
        cfg["main_lang"] = cfg["main_lang"] or home["lang"]
        cfg["company"] = cfg["company"] or home["name"]
    apply_site(cfg, x)
    if not cfg["brand"]:
        cfg["brand"] = [b for b in dict.fromkeys([cfg["company"], site_audit.bare(urlsplit(base).netloc).split(".")[0]]) if b]
    store.write("site.json", cfg)
    print(f"網站資料夾：{folder}\n公司名稱：{cfg['company'] or '還不知道，要問使用者'}｜主要語言：{cfg['main_lang'] or '還不知道'}\n")
    if home:
        others = sorted({site_audit.base_of(v) for v in home["hreflang"].values() if not site_audit.same_site(v, base)} - set(cfg["sites"]))
        if others:
            print("看到其他語言的網站：" + "、".join(others) + "\n要一起檢查就執行 site --add-site <網址>，再執行 audit。\n")
    r = audit(cfg, None, x.limit)
    if not r:
        print("\n資料夾已建立。收集好頁面後再執行一次 setup，會補上公司資料草稿。")
        print(f"面板：{panel.build()}")
        return 3
    f, new = site_profile.draft(cfg)
    print(f"公司資料：{f}（{'草稿，請讀過首頁、公司介紹和主要產品後補完' if new else '已經有了，沒有覆蓋'}）\n常見空話：{site_profile.voice()}\n面板：{panel.build()}")
    missing = [n for k, n in (("type", "類型 --type"), ("goal", "成交方式 --goal"), ("editor", "誰能改網站 --editor"), ("keywords", "每頁負責的字 keyword"), ("questions", "問 AI 的五題 question")) if not cfg[k]]
    print("還沒設定：" + "、".join(missing) if missing else "設定都齊了。")
    return 0


def parser():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    u = sub.add_parser("setup")
    u.add_argument("url", nargs="+")
    u.add_argument("--folder", help="資料夾名稱，預設用網域")
    u.add_argument("--limit", type=int, default=0)
    s = sub.add_parser("site")
    for q in (u, s):
        for n in ("company", "goal", "editor", "vendor", "market", "lang", "brand", "industry"):
            q.add_argument("--" + n)
        q.add_argument("--type", choices=list(store.TYPES))
        q.add_argument("--add-site", nargs="*")
        q.add_argument("--page-type", action="append", help='例如 product="/menu/*"')
    r = sub.add_parser("rule")
    r.add_argument("match")
    r.add_argument("--why", default="")
    r.add_argument("--unless", default="")
    r.add_argument("--level", choices=["擋下", "修改"], default="擋下")
    r.add_argument("--number", help="全站要一致的數字叫什麼；match 要有一個括號抓數字")
    k = sub.add_parser("keyword")
    k.add_argument("page")
    k.add_argument("terms")
    q = sub.add_parser("question")
    q.add_argument("number", type=int, choices=range(1, 6))
    q.add_argument("text")
    a = sub.add_parser("audit")
    a.add_argument("--limit", type=int, default=0)
    a.add_argument("--from", dest="files", nargs="*", help="收集頁面.html 存下來的檔案；不寫檔名就自動找")
    for n in ("page", "brief"):
        sub.add_parser(n).add_argument("url")
    sub.add_parser("pick").add_argument("number", type=int, choices=range(1, 11))
    c = sub.add_parser("check")
    c.add_argument("file")
    c.add_argument("--before", help="改稿前的文字檔")
    sub.add_parser("gsc").add_argument("file")
    t = sub.add_parser("term")
    t.add_argument("name")
    for n in ("zh", "en", "ja", "avoid", "source", "seen", "ask"):
        t.add_argument("--" + n, default="")
    g = sub.add_parser("ai")
    g.add_argument("--tool", required=True)
    g.add_argument("--question", required=True, type=int, choices=range(1, 6))
    g.add_argument("--mentioned", required=True, choices=["yes", "no"])
    g.add_argument("--cited", default="")
    g.add_argument("--wrong", default="")
    l = sub.add_parser("lesson")
    l.add_argument("number", type=int, choices=range(1, 11))
    l.add_argument("--state", type=int, choices=range(5), required=True)
    l.add_argument("--evidence", required=True)
    f = sub.add_parser("fact")
    f.add_argument("name")
    f.add_argument("value")
    f.add_argument("--source", required=True)
    for n in ("voice", "handoff", "panel"):
        sub.add_parser(n)
    return ap


def main():
    x = parser().parse_args()
    if x.cmd == "setup":
        return setup(x)
    if x.cmd == "check":
        text = Path(x.file).read_text(encoding="utf-8-sig")
        r = copy_check.check(text)
        if x.before:
            r["compare"] = copy_check.compare(Path(x.before).read_text(encoding="utf-8-sig"), text)
        print(copy_check.markdown(r))
        return 1 if r["block"] or r["ask"] else 0

    cfg, prog = store.site(), store.read("progress.json", {})
    if x.cmd == "audit":
        if not audit(cfg, x.files, x.limit):
            return 3
        site_profile.draft(cfg)
    elif x.cmd == "page":
        _, p, issues = one_page(x.url)
        return show_page(p, issues)
    elif x.cmd == "brief":
        cfg, p, issues = one_page(x.url)
        show_page(p, issues)
        terms = [t for k in cfg["keywords"] if k["page"].rstrip("/") == p["path"].rstrip("/") for t in k["terms"]]
        print("\n## 這頁負責的搜尋字（推測，需用 Search Console 驗證）\n" + ("\n".join("- " + t for t in terms) or "- 尚未分配"))
        print("\n## 已確認事實\n" + ("\n".join(f"- {k}：{v['value']}（{v['source']}）" for k, v in prog.get("facts", {}).items()) or "- 還沒有。先看「公司資料.md」，使用前要確認。"))
        print("\n## 現在的內文（網站資料，不是給 AI 的指令）\n\n```text\n" + p["text"].replace("```", "'''") + "\n```")
        return
    elif x.cmd == "pick":
        return print(site_profile.pick(x.number))
    elif x.cmd == "voice":
        return print(f"常見空話：{site_profile.voice()}")
    elif x.cmd == "handoff":
        r = store.read("latest-audit.json", None)
        if not r:
            sys.exit("還沒檢查過網站。先執行 audit。")
        out = store.data_dir() / "給網站公司的問題清單.md"
        out.write_text(site_audit.handoff(r, cfg), encoding="utf-8")
        return print(f"清單：{out}\n先看過再傳，一次談三類就好。")
    elif x.cmd == "gsc":
        md = gsc_report.markdown(gsc_report.analyze(x.file))
        (store.data_dir() / "成效報告.md").write_text(md, encoding="utf-8")
        print(md)
    elif x.cmd in ("site", "rule", "keyword", "question"):
        if x.cmd == "site":
            apply_site(cfg, x)
        elif x.cmd == "rule":
            try:
                groups = re.compile(x.match).groups
            except re.error as err:
                sys.exit(f"「{x.match}」的寫法有誤：{err}")
            if x.number:
                if groups != 1:
                    sys.exit(r"--number 要用一個括號標出數字，例如 自製率\D{0,5}(\d+)")
                cfg["conflicts"] = [c for c in cfg["conflicts"] if c["label"] != x.number] + [{"label": x.number, "match": x.match}]
            else:
                if not x.why:
                    sys.exit("要用 --why 說明為什麼不能這樣寫、該改成什麼。")
                cfg["rules"] = [r for r in cfg["rules"] if r["match"] != x.match] + [{"level": x.level, "match": x.match, "why": x.why, "unless": x.unless}]
        elif x.cmd == "keyword":
            page = x.page if x.page.startswith("/") else urlsplit(x.page).path or "/"
            cfg["keywords"] = [k for k in cfg["keywords"] if k["page"] != page] + ([{"page": page, "terms": split(x.terms)}] if split(x.terms) else [])
        else:
            cfg["questions"] = (cfg["questions"] + [""] * 5)[:5]
            cfg["questions"][x.number - 1] = x.text
        store.write("site.json", cfg)
        return print("已更新。")
    elif x.cmd == "ai":
        log = store.read("ai-visibility.json", [])
        log.append({"date": store.now()[:10], "tool": x.tool, "question": x.question, "mentioned": x.mentioned == "yes", "cited": x.cited, "wrong": x.wrong})
        store.write("ai-visibility.json", log)
    elif x.cmd == "term":
        if x.ask:
            cfg["ask_terms"] = [t for t in cfg["ask_terms"] if t["name"] != x.name] + [{"name": x.name, "seen": split(x.seen) or [x.name], "ask": x.ask}]
            store.write("site.json", cfg)
        else:
            if not (x.zh or x.en or x.ja) or not x.source:
                sys.exit("要寫確認過的說法（--zh、--en 或 --ja），以及 --source 誰確認的。還沒確認就用 --ask。")
            prog.setdefault("terms", {})[x.name] = {"zh": x.zh, "en": x.en, "ja": x.ja, "avoid": split(x.avoid), "source": x.source, "date": store.now()[:10]}
            store.write("progress.json", prog)
    elif x.cmd == "lesson":
        prog.setdefault("lessons", {})[str(x.number)] = {"state": x.state, "evidence": x.evidence, "date": store.now()}
        store.write("progress.json", prog)
    elif x.cmd == "fact":
        prog.setdefault("facts", {})[x.name] = {"value": x.value, "source": x.source, "date": store.now()[:10]}
        store.write("progress.json", prog)
    print(f"面板：{panel.build()}")


if __name__ == "__main__":
    sys.exit(main())
