"""改過 seo-geo-coach/ 之後執行：更新收集頁面的書籤、版本日期，打包 ZIP，並把檔案大小和日期寫進網頁。

python scripts/build.py
"""
import html
import re
import urllib.parse
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "seo-geo-coach"
DOWNLOAD = ROOT / "docs/download"
FIRST = ["AI-START-HERE.md", "AI-START-HERE.en.md", "AGENTS.md", "SKILL.md", "SKILL.en.md", "install.py"]
# 檔名、ZIP 裡的資料夾、最多幾個檔案。Claude 要一個和技能同名的資料夾，上限 200 個檔案；Gemini 要 SKILL.md 在最外層，上限 100 個
ZIPS = [("seo-geo-coach.zip", "seo-geo-coach/", 200), ("seo-geo-coach-gemini.zip", "", 100)]
# 上傳技能時各家會拒收的類型，加上信箱會擋的執行檔，所以只放這幾種
ALLOWED = {".md", ".txt", ".json", ".py", ".html", ".yaml"}
SITE_PAGES = [ROOT / "docs/index.html", ROOT / "docs/en-us/index.html"]
SITEMAP = ROOT / "docs/sitemap.xml"
MONTHS = "January February March April May June July August September October November December".split()


def write(path, text):
    path.write_text(text, encoding="utf-8", newline="\n")


def bookmark():
    """把 collector.js 包成兩種語言的書籤，寫進 collect-pages.html。"""
    js = re.sub(r"/\*[\s\S]*?\*/", "", (ROOT / "scripts/collector.js").read_text(encoding="utf-8"), count=1).strip()
    js = "\n".join(x.strip() for x in js.splitlines())
    page = PACK / "work-folder/collect-pages.html"
    text = page.read_text(encoding="utf-8")
    for lang in ("zh-TW", "en-US"):
        link = html.escape("javascript:" + urllib.parse.quote(js.replace("__UI__", lang), safe="~()*!.'"), quote=True)
        text, n = re.subn(rf'(<a class="b" data-ui="{lang}" href=")[^"]*', lambda m: m[1] + link, text)
        assert n == 1, lang
    write(page, text)


def files():
    """要打包的檔案，AI 該先讀的放前面。名稱和類型不合規定就停下來。"""
    names = sorted(f.relative_to(PACK).as_posix() for f in PACK.rglob("*") if f.is_file() and "__pycache__" not in f.parts and f.name != ".DS_Store")
    names = FIRST + [n for n in names if n not in FIRST]
    for n in names:
        assert re.fullmatch(r"[A-Za-z0-9._/-]+", n), f"檔名只能用英文、數字和 . _ -：{n}"
        assert Path(n).suffix in ALLOWED, f"這種檔案上傳時可能被拒收：{n}"
    assert [n for n in names if n.rsplit("/", 1)[-1] == "SKILL.md"] == ["SKILL.md"], "一個技能包只能有一個 SKILL.md"
    return names


def stamp(names):
    """內容和上次打包的不同時，把今天（台灣時間）寫成新的版本日期。"""
    plain = lambda data: re.sub(rb'VERSION = "[\d-]+"', b"", data)
    name, folder, _ = ZIPS[0]
    if (DOWNLOAD / name).exists():
        with zipfile.ZipFile(DOWNLOAD / name) as z:
            if {n: plain(z.read(n)) for n in z.namelist()} == {folder + n: plain((PACK / n).read_bytes()) for n in names}:
                return
    now = datetime.now(timezone(timedelta(hours=8)))
    store = PACK / "tools/store.py"
    write(store, re.sub(r'VERSION = "[\d-]+"', f'VERSION = "{now:%Y-%m-%d}"', store.read_text(encoding="utf-8")))
    for page, text in zip(SITE_PAGES, (f"{now.year} 年 {now.month} 月 {now.day} 日", f"{MONTHS[now.month - 1]} {now.day}, {now.year}")):
        write(page, re.sub(r'<time datetime="[\d-]+">[^<]*</time>', f'<time datetime="{now:%Y-%m-%d}">{text}</time>', page.read_text(encoding="utf-8")))
    write(SITEMAP, re.sub(r"<lastmod>[^<]*</lastmod>", f"<lastmod>{now:%Y-%m-%d}</lastmod>", SITEMAP.read_text(encoding="utf-8")))


def pack(target, folder, names):
    target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for n in names:
            info = zipfile.ZipInfo(folder + n, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o755 if n.endswith(".py") else 0o644) << 16
            z.writestr(info, (PACK / n).read_bytes())
    return f"{round(target.stat().st_size / 1024)} KB"


if __name__ == "__main__":
    bookmark()
    names = files()
    stamp(names)
    for name, folder, most in ZIPS:
        assert len(names) <= most, f"{name} 有 {len(names)} 個檔案，超過 {most}"
        size = pack(DOWNLOAD / name, folder, names)
        for page in SITE_PAGES:
            write(page, re.sub(rf'(href="[^"]*{re.escape(name)}"[^>]*>[^<]*?ZIP[，,] ?)(?:@@SIZE@@|\d+ KB)', lambda m: m[1] + size, page.read_text(encoding="utf-8")))
        print(f"{len(names)} 個檔案，{size}：docs/download/{name}")
