#!/usr/bin/env python3
"""安裝 SEO／GEO 教練技能。只複製檔案，不連網、不安裝軟體。

  python install.py            裝給 ChatGPT 桌面版（Codex）、Google Antigravity、Gemini CLI
  python install.py --claude   同時裝給 Claude
  python install.py --lang en-US   使用英文介面（English interface）

Installs the SEO and GEO coach skill. It only copies files.
"""
import argparse
import os
import platform
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

NAME = "seo-geo-coach"
SRC = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC / "tools"))
sys.dont_write_bytecode = True
import i18n
import store
from i18n import t

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")


def documents(home):
    """Windows 的「文件」可能被移到 OneDrive，所以問系統。"""
    if os.name == "nt":
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders") as k:
                p = Path(os.path.expandvars(winreg.QueryValueEx(k, "Personal")[0]))
                if p.is_dir():
                    return p
        except OSError:
            pass
    return home / "Documents"


def is_temporary():
    """網頁版 AI 的暫存空間都是 Linux；一般使用者的電腦是 Windows 或 Mac。WSL 屬於自己的電腦。"""
    return sys.platform.startswith("linux") and "microsoft" not in platform.release().lower()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--claude", action="store_true", help="同時裝到 ~/.claude/skills")
    ap.add_argument("--lang", choices=list(i18n.LANGS), help="介面語言 / interface language")
    ap.add_argument("--home", type=Path, default=Path.home(), help=argparse.SUPPRESS)
    ap.add_argument("--work", type=Path, help="工作資料夾，預設是 文件/SEO-GEO")
    ap.add_argument("--force", action="store_true", help="在自己的 Linux 電腦上安裝")
    a = ap.parse_args()
    roots = [a.home / ".agents" / "skills"] + ([a.home / ".claude" / "skills"] if a.claude else [])
    before = next((f.read_text(encoding="utf-8") for r in roots for f in [r / NAME / "ui-language.txt"] if f.is_file()), "")
    i18n.use(a.lang or before)
    if is_temporary() and not a.force:
        print(t("這裡是 AI 的暫存環境，裝了也不會留在使用者的電腦。沒有安裝。\n請改走 AI-START-HERE.md 的 B：直接讀 SKILL.md 開始使用。\n確定是自己的 Linux 電腦時，才加上 --force。",
                "This is an AI's temporary space, so nothing installed here would stay on the user's computer. Not installed.\nFollow route B in AI-START-HERE.en.md and start from SKILL.en.md.\nAdd --force only if this is your own Linux computer."))
        return 2
    if not (SRC / "SKILL.md").is_file():
        print(t("找不到 SKILL.md，壓縮包可能沒有完整解開。沒有安裝。", "SKILL.md is missing. The ZIP may not be fully extracted. Not installed."))
        return 1

    work = a.work or (documents(a.home) if a.home == Path.home() else a.home / "Documents") / "SEO-GEO"
    work.mkdir(parents=True, exist_ok=True)
    for root in roots:
        target = root / NAME
        if target.resolve() == SRC:
            continue
        root.mkdir(parents=True, exist_ok=True)
        fresh = root / f".{NAME}-installing"
        if fresh.exists():
            shutil.rmtree(fresh)
        shutil.copytree(SRC, fresh, ignore=shutil.ignore_patterns("__pycache__", "seo-data", ".git", ".github", "docs", "tests"))
        (fresh / "work-folder.txt").write_text(str(work), encoding="utf-8")
        (fresh / "ui-language.txt").write_text(i18n.ui(), encoding="utf-8")
        if target.exists():
            old = work / t("舊版備份", "old-versions") / f"{root.parent.name.strip('.')}-{datetime.now():%Y%m%d-%H%M%S}"
            old.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(target), str(old))
            print(t("舊版已移到：", "Old version moved to: ") + str(old))
        fresh.rename(target)
        print(t("技能已安裝：", "Skill installed: ") + str(target))

    # 用裝好的工具寫出使用說明，並更新原有網站資料夾裡的檔案；同時確認工具能執行
    skill = roots[0] / NAME
    r = subprocess.run([sys.executable, str(skill / "tools" / "seo.py"), "ui", i18n.ui()], cwd=work, capture_output=True, text=True, encoding="utf-8",
                       env={**{k: v for k, v in os.environ.items() if k not in ("SEO_DATA", "SEO_UI")}, "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"})
    if r.returncode:
        print(t("技能檔案已放好，但工具不能執行：", "The skill files are in place, but the tool does not run:") + "\n" + (r.stderr or r.stdout)[-800:])
        return 1
    count = sum(1 for f in skill.rglob("*") if f.is_file())
    print(t(f"工作資料夾：{work}\n檔案數：{count}，{store.VERSION} 版\n", f"Work folder: {work}\nFiles: {count}, version {store.VERSION}\n"))
    if sites := [d.name for d in sorted(work.iterdir()) if (d / store.DATA / "site.json").is_file()]:
        print(t(f"更新完成。原有的網站：{i18n.listed(sites)}。公司資料、進度和稿件都沒有動。\n接著讀 {skill / 'SKILL.md'} 的「接續上次」，不要重新設定，也不要再問網址。",
                f"Updated. Existing websites: {i18n.listed(sites)}. Company facts, progress and drafts are untouched.\nNow read “Picking up where you left off” in {skill / 'SKILL.en.md'}. Don't set up again or ask for the address."))
    else:
        print(t(f"安裝完成。接著讀 {skill / 'SKILL.md'}，照「第一次使用」開始，先問使用者的網站網址。",
                f"Installed. Now read {skill / 'SKILL.en.md'} and begin with “First time”: ask for the user's website address."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
