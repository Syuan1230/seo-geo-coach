"""資料存放：每個網站一個工作資料夾，資料放在裡面的 seo-data/。更新技能時進度不會消失。"""
import json
import os
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = "seo-data"
EMPTY = {"company": "", "brand": [], "sites": [], "type": "", "goal": "", "editor": "", "vendor": "", "market": "", "main_lang": "",
         "industries": [], "page_types": {}, "rules": [], "conflicts": [], "keywords": [], "questions": [], "ask_terms": []}
TYPES = {"b2b": "製造商或批發（B2B）", "shop": "網路商店", "local": "在地店家", "service": "服務業或專業服務", "content": "內容網站"}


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
        raise NoSite("有好幾個網站，請先切換到其中一個資料夾再執行：\n" + "\n".join(f"  {d}" for d in got))
    raise NoSite("還沒有設定網站。先執行：python tools/seo.py setup <網址>")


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


def rules(s):
    """這個網站的紅線：自己加的，加上所屬行業的。"""
    packs = core("claims.json")
    return list(s["rules"]) + [r for i in s["industries"] for r in packs.get(i, {}).get("rules", [])]


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M")
