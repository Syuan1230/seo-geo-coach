"""資料存放：每個網站一個工作資料夾，資料放在裡面的 seo-data/。更新技能時進度不會消失。"""
import json
import os
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

import i18n
import launchers
from i18n import t, tr

ROOT = Path(__file__).resolve().parent.parent
VERSION = "2026-12-24"  # 打包時由 scripts/build.py 更新
DATA = "seo-data"
EMPTY = {"company": "", "brand": [], "sites": [], "type": "", "goal": "", "editor": "", "vendor": "", "market": "", "platform": "", "main_lang": "", "ui": "",
         "industries": [], "page_types": {}, "rules": [], "conflicts": [], "keywords": [], "questions": [], "ask_terms": []}
TYPES = {"b2b": ("製造或批發", "manufacturer or wholesaler"), "shop": ("網路商店", "online shop"), "local": ("在地店家", "local business"), "service": ("專業服務", "professional service"), "content": ("內容網站", "content site")}
# 給人看的檔案，檔名跟著介面語言；程式用左邊的代號找
DOCS = {"company": ("公司資料.md", "company-facts.md"), "audit": ("檢查報告.md", "audit-report.md"), "phrases": ("常見空話.md", "stock-phrases.md"),
        "panel": ("面板.html", "dashboard.html"), "issues": ("給網站公司的問題清單.md", "issues-for-web-team.md"), "search": ("成效報告.md", "search-report.md"), "ai": ("AI搜尋報告.md", "ai-search-report.md"),
        "handoff": ("交接.md", "handoff.md"), "vendor": ("SEO公司紀錄.md", "agency-log.md"), "moved": ("舊網址檢查.csv", "old-addresses.csv")}
FILES = {"drafts": ("稿件", "drafts"), "collect": ("收集頁面.html", "collect-pages.html"), "guide": ("使用說明.md", "how-to-use.md")}
LAUNCHERS = {"check": ("1-檢查網站", "1-check-website"), "panel": ("2-更新面板", "2-update-dashboard")}


class NoSite(SystemExit):
    pass


def home():
    """放所有網站的資料夾。安裝時記在 work-folder.txt；沒有安裝時用目前的資料夾，人在某個網站的資料夾裡就用上一層。"""
    note = ROOT / "work-folder.txt"
    if note.exists():
        return Path(note.read_text(encoding="utf-8").strip())
    here = Path.cwd()
    return next((d.parent for d in (here, *list(here.parents)[:3]) if (d / DATA / "site.json").is_file()), here)


def site_folders():
    h = home()
    return sorted(d for d in h.iterdir() if (d / DATA / "site.json").is_file()) if h.is_dir() else []


def find():
    if os.environ.get("SEO_DATA"):
        return Path(os.environ["SEO_DATA"])
    here = Path.cwd()
    for d in (here, *list(here.parents)[:3]):
        if (d / DATA / "site.json").is_file():
            return d / DATA
    got = site_folders()
    if len(got) == 1:
        return got[0] / DATA
    if got:
        raise NoSite(t("有好幾個網站，請先切換到其中一個資料夾再執行：", "There are several websites. Switch to one of these folders first:") + "\n" + "\n".join(f"  {d}" for d in got))
    raise NoSite(t("還沒有設定網站。先執行：python tools/seo.py setup <網址>", "No website is set up yet. Run: python tools/seo.py setup <address>"))


def choose(name):
    """用網域或資料夾名稱指定網站。"""
    got = [d for d in site_folders() if name.lower() in d.name.lower()] or ([Path(name)] if (Path(name) / DATA / "site.json").is_file() else [])
    exact = [d for d in got if d.name.lower() == name.lower().removeprefix("www.")]
    if len(exact or got) != 1:
        raise NoSite(t("找不到，或不只一個符合：", "Not found, or more than one match: ") + name + "\n" + "\n".join(f"  {d.name}" for d in site_folders()))
    os.environ["SEO_DATA"] = str((exact or got)[0].resolve() / DATA)


def data_dir():
    d = find()
    d.mkdir(parents=True, exist_ok=True)
    return d


def words_of(f):
    """讀使用者給的文字檔。Windows 記事本和 Excel 存成 ANSI 或 Unicode 的也讀得到；圖片、PDF 這類傳回 None。"""
    f = Path(f)
    if not f.is_file():
        sys.exit(t(f"找不到檔案：{f}", f"File not found: {f}"))
    raw = f.read_bytes()
    if raw[:4] in (b"%PDF", b"{\\rt", b"PK\x03\x04"):
        return None
    for code in ("utf-16",) if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else ("utf-8-sig", "cp950", "cp932") if b"\0" not in raw else ():
        try:
            return raw.decode(code)
        except UnicodeDecodeError:
            pass
    return None


def parsed(f, default):
    """讀一個 JSON。雲端硬碟同步到一半或被改壞時，先用備份；沒有備份就把壞檔改名留著，當作沒有這個檔案。"""
    if not f.exists():
        return default
    for x in (f, f.with_name(f.name + ".bak")):
        try:
            got = json.loads(x.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if x != f:
            f.write_bytes(x.read_bytes())
            print(t(f"（{f.name} 讀不出來，已經用備份還原。）", f"({f.name} could not be read, so it was restored from the backup.)"), file=sys.stderr)
        return got
    f.replace(f.with_name(f.name + ".broken"))
    todo = {"site.json": t(f"重新執行 setup <網址> --folder {f.parent.parent.name}，公司資料、進度和稿件都還在。", f"Run setup <address> --folder {f.parent.parent.name} again. Company facts, progress and drafts are still there."),
            "progress.json": t("課程進度照「交接」和使用者記得的重新記錄。", "Record the lesson progress again from the handoff notes and what the user remembers.")}
    print(t(f"（{f.name} 讀不出來，已改名為 {f.name}.broken。", f"({f.name} could not be read and is now {f.name}.broken. ") + todo.get(f.name, t("重新檢查一次就會補上。", "Run the same check again to rebuild it.")) + t("）", ")"), file=sys.stderr)
    return default


def read(name, default):
    return parsed(data_dir() / name, default)


def write(name, obj):
    f = data_dir() / name
    f.parent.mkdir(parents=True, exist_ok=True)
    tmp = f.with_suffix(f.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(f)
    if name in ("site.json", "progress.json"):
        shutil.copyfile(f, f.with_name(name + ".bak"))
    return f


def remove(name):
    f = data_dir() / name
    if f.exists():
        f.unlink()


def doc(name):
    """給人看的檔案，用目前介面語言的檔名。"""
    return data_dir() / tr(DOCS[name])


def saved_ui():
    """介面語言：環境變數 → 這個網站的設定 → 安裝時的選擇。"""
    note = ROOT / "ui-language.txt"
    return i18n.normal(os.environ.get("SEO_UI") or site(False)["ui"] or (note.read_text(encoding="utf-8") if note.exists() else "")) or "zh-TW"


def rename(base, pairs):
    """換過語言時，舊檔名改成新檔名，內容不變。"""
    for pair in pairs:
        for old in pair:
            if old != tr(pair) and (base / old).exists() and not (base / tr(pair)).exists():
                (base / old).rename(base / tr(pair))


def place_files(folder, website=True):
    """把稿件資料夾和雙擊用的檔案放進網站資料夾。還沒有網站時，不放檢查網站的工具。"""
    rename(folder / DATA, DOCS.values())
    rename(folder, [*FILES.values(), *(tuple(n + end for n in pair) for pair in LAUNCHERS.values() for end in (".bat", ".command"))])
    (folder / tr(FILES["drafts"])).mkdir(parents=True, exist_ok=True)
    launchers.write(folder, ROOT / "tools" / "seo.py", [(tr(LAUNCHERS[k]), k if k == "panel" else "audit --wait") for k in LAUNCHERS if website or k == "panel"])
    if website:
        page = (ROOT / "work-folder" / "collect-pages.html").read_text(encoding="utf-8")
        (folder / tr(FILES["collect"])).write_text(page.replace('<html lang="zh-TW">', f'<html lang="{i18n.ui()}">', 1), encoding="utf-8")


def place_home(work):
    """工作資料夾最外層的說明。"""
    rename(work, [FILES["guide"]])
    for f in (ROOT / "work-folder" / t("zh", "en")).iterdir():
        shutil.copy2(f, work / (tr(FILES["guide"]) if f.name == "how-to-use.md" else f.name))


def load(folder):
    """某個資料夾裡的網站設定。"""
    return {**EMPTY, **parsed(folder / DATA / "site.json", {})}


def site(required=True):
    """這個網站的設定。還沒設定時，檢查稿子這類工作仍可使用空白設定。"""
    try:
        return {**EMPTY, **read("site.json", {})}
    except NoSite:
        if required:
            raise
        return dict(EMPTY)


def progress():
    try:
        return read("progress.json", {})
    except NoSite:
        return {}


def core(name):
    return json.loads((ROOT / "core" / name).read_text(encoding="utf-8"))


def lessons():
    """目前介面語言的十堂課。"""
    return [{**x, **x["en"]} if i18n.ui() == "en-US" else x for x in core("lessons.json")]


def rules(s):
    """這個網站的紅線：自己加的，加上所有公司都要注意的，再加上所屬行業的。"""
    packs = core("claims.json")
    own = [{**r, "level": "fix" if r.get("level") in ("fix", "修改") else "block"} for r in s["rules"]]
    return own + [r for i in ("common", *s["industries"]) for r in packs.get(i, {}).get("rules", [])]


def needs(s):
    """台灣的法規要求寫在網站上的資料：看行業，也看是不是網路商店。只做國外市場的網站不用看。"""
    if s["market"] and not re.search(r"[台臺]灣|Taiwan|\bTW\b", s["market"], re.I):
        return []
    packs = core("claims.json")
    return [n for i in ("common", *s["industries"]) for n in packs.get(i, {}).get("needs", []) if n.get("type", s["type"]) == s["type"]]


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M")
