#!/usr/bin/env python3
"""安裝 SEO／GEO 教練技能。只複製檔案，不連網、不安裝軟體。

  python install.py            裝給 ChatGPT 桌面版（Codex）、Gemini CLI、Antigravity
  python install.py --claude   同時裝給 Claude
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
    ap.add_argument("--home", type=Path, default=Path.home(), help=argparse.SUPPRESS)
    ap.add_argument("--work", type=Path, help="工作資料夾，預設是 文件/SEO-GEO")
    ap.add_argument("--force", action="store_true", help="在自己的 Linux 電腦上安裝")
    a = ap.parse_args()
    if is_temporary() and not a.force:
        print("這裡是 AI 的暫存環境，裝了也不會留在使用者的電腦。沒有安裝。\n請改走「AI請先讀這裡.md」的 B：直接讀 SKILL.md 開始使用。\n確定是自己的 Linux 電腦時，才加上 --force。")
        return 2
    if not (SRC / "SKILL.md").is_file():
        print("找不到 SKILL.md，壓縮包可能沒有完整解開。沒有安裝。")
        return 1

    work = a.work or (documents(a.home) if a.home == Path.home() else a.home / "Documents") / "SEO-GEO"
    work.mkdir(parents=True, exist_ok=True)
    roots = [a.home / ".agents" / "skills"] + ([a.home / ".claude" / "skills"] if a.claude else [])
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
        if target.exists():
            old = work / "舊版備份" / f"{root.parent.name.strip('.')}-{datetime.now():%Y%m%d-%H%M%S}"
            old.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(target), str(old))
            print(f"舊版已移到：{old}")
        fresh.rename(target)
        print(f"技能已安裝：{target}")

    skill = roots[0] / NAME
    for f in (SRC / "work-folder" / "home").iterdir():
        shutil.copy2(f, work / f.name)
    r = subprocess.run([sys.executable, str(skill / "tools" / "seo.py"), "--help"], cwd=work, capture_output=True, text=True, encoding="utf-8",
                       env={**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"})
    if r.returncode:
        print("技能檔案已放好，但工具不能執行：\n" + (r.stderr or r.stdout)[-800:])
        return 1
    count = sum(1 for f in skill.rglob("*") if f.is_file())
    print(f"工作資料夾：{work}\n檔案數：{count}\n\n安裝完成。接著讀 {skill / 'SKILL.md'}，照「第一次使用」開始，先問使用者的網站網址。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
