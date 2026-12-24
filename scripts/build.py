"""改過 seo-geo-coach/ 之後執行：更新收集頁面的書籤、打包 ZIP，並把檔案大小寫進網頁。

python scripts/build.py
"""
import html
import re
import urllib.parse
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "seo-geo-coach"
ZIP = ROOT / "docs/download/seo-geo-coach.zip"
FIRST = ["AI請先讀這裡.md", "AI-START-HERE.md", "AGENTS.md", "SKILL.md", "install.py"]
SITE_PAGES = [ROOT / "docs/index.html", ROOT / "docs/en-us/index.html"]


def write(path, text):
    path.write_text(text, encoding="utf-8", newline="\n")


def bookmark():
    """把 tools/collector.js 包成兩種語言的書籤，寫進 collect-pages.html。"""
    js = re.sub(r"/\*[\s\S]*?\*/", "", (PACK / "tools/collector.js").read_text(encoding="utf-8"), count=1).strip()
    js = "\n".join(x.strip() for x in js.splitlines())
    page = PACK / "work-folder/site/collect-pages.html"
    text = page.read_text(encoding="utf-8")
    for lang in ("zh-TW", "en-US"):
        link = html.escape("javascript:" + urllib.parse.quote(js.replace("__UI__", lang), safe="~()*!.'"), quote=True)
        text, n = re.subn(rf'(<a class="b" data-ui="{lang}" href=")[^"]*', lambda m: m[1] + link, text)
        assert n == 1, lang
    write(page, text)


def pack():
    rest = sorted(f for f in PACK.rglob("*") if f.is_file() and "__pycache__" not in f.parts and f.name != ".DS_Store" and f.relative_to(PACK).as_posix() not in FIRST)
    names = [PACK / f for f in FIRST] + rest
    assert sum(f.name == "SKILL.md" for f in names) == 1, "一個技能包只能有一個 SKILL.md"
    ZIP.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in names:
            info = zipfile.ZipInfo(f.relative_to(ROOT).as_posix(), (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o755 if f.suffix in (".command", ".py") else 0o644) << 16
            z.writestr(info, f.read_bytes())
    return len(names), ZIP.stat().st_size


if __name__ == "__main__":
    bookmark()
    count, size = pack()
    label = f"{round(size / 1024)} KB"
    for page in SITE_PAGES:
        write(page, re.sub(r"(ZIP[，,] ?)(?:@@SIZE@@|\d+ KB)", lambda m: m[1] + label, page.read_text(encoding="utf-8")))
    print(f"{count} 個檔案，{label}：{ZIP.relative_to(ROOT)}")
