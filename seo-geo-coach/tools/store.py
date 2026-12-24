"""資料存放：每個網站一個工作資料夾，資料放在裡面的 seo-data/。更新技能時進度不會消失。"""
import json
import os
import shutil
from datetime import datetime
from pathlib import Path

import i18n
from i18n import t, tr

ROOT = Path(__file__).resolve().parent.parent
DATA = "seo-data"
EMPTY = {"company": "", "brand": [], "sites": [], "type": "", "goal": "", "editor": "", "vendor": "", "market": "", "main_lang": "", "ui": "",
         "industries": [], "page_types": {}, "rules": [], "conflicts": [], "keywords": [], "questions": [], "ask_terms": []}
TYPES = ("b2b", "shop", "local", "service", "content")
# 給人看的檔案，檔名跟著介面語言；程式用左邊的代號找
DOCS = {"company": ("公司資料.md", "company-facts.md"), "audit": ("檢查報告.md", "audit-report.md"), "phrases": ("常見空話.md", "stock-phrases.md"),
        "panel": ("面板.html", "dashboard.html"), "issues": ("給網站公司的問題清單.md", "issues-for-web-team.md"), "search": ("成效報告.md", "search-report.md"),
        "handoff": ("交接.md", "handoff.md"), "vendor": ("SEO公司紀錄.md", "agency-log.md")}
FILES = {"drafts": ("稿件", "drafts"), "collect-pages.html": ("收集頁面.html", "collect-pages.html"),
         "check-website.bat": ("1-檢查網站.bat", "1-check-website.bat"), "update-dashboard.bat": ("2-更新面板.bat", "2-update-dashboard.bat"),
         "check-website.command": ("1-檢查網站.command", "1-check-website.command"), "update-dashboard.command": ("2-更新面板.command", "2-update-dashboard.command")}


class NoSite(SystemExit):
    pass


def home():
    """放所有網站的資料夾。安裝時記在 work-folder.txt；沒有安裝時用目前的資料夾。"""
    note = ROOT / "work-folder.txt"
    return Path(note.read_text(encoding="utf-8").strip()) if note.exists() else Path.cwd()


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


def data_dir():
    d = find()
    d.mkdir(parents=True, exist_ok=True)
    return d


def read(name, default):
    f = data_dir() / name
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else default


def write(name, obj):
    f = data_dir() / name
    f.parent.mkdir(parents=True, exist_ok=True)
    tmp = f.with_suffix(f.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(f)
    return f


def doc(name):
    """給人看的檔案，用目前介面語言的檔名。"""
    return data_dir() / tr(DOCS[name])


def saved_ui():
    """介面語言：環境變數 → 這個網站的設定 → 安裝時的選擇。"""
    note = ROOT / "ui-language.txt"
    return i18n.normal(os.environ.get("SEO_UI") or site(False)["ui"] or (note.read_text(encoding="utf-8") if note.exists() else "")) or "zh-TW"


def place_files(folder):
    """把雙擊用的檔案放進網站資料夾；換過語言時，舊檔名改成新檔名，內容不變。"""
    for base, names in ((folder / DATA, DOCS), (folder, FILES)):
        for pair in names.values():
            for old in pair:
                if old != tr(pair) and (base / old).exists() and not (base / tr(pair)).exists():
                    (base / old).rename(base / tr(pair))
    (folder / tr(FILES["drafts"])).mkdir(parents=True, exist_ok=True)
    for f in (ROOT / "work-folder" / "site").iterdir():
        if f.suffix == (".command" if os.name == "nt" else ".bat"):
            continue
        target = folder / tr(FILES[f.name])
        if f.suffix == ".html":
            target.write_text(f.read_text(encoding="utf-8").replace('<html lang="zh-TW">', f'<html lang="{i18n.ui()}">', 1), encoding="utf-8")
        else:
            shutil.copy2(f, target)
        if f.suffix == ".command":
            target.chmod(0o755)


def place_home(work):
    """工作資料夾最外層的說明。"""
    for f in (ROOT / "work-folder" / ("home-en" if i18n.ui() == "en-US" else "home")).iterdir():
        shutil.copy2(f, work / f.name)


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
    """這個網站的紅線：自己加的，加上所屬行業的。"""
    packs = core("claims.json")
    return list(s["rules"]) + [r for i in s["industries"] for r in packs.get(i, {}).get("rules", [])]


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M")
