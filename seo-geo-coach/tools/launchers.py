"""雙擊就能用的小程式。設定網站時才寫出來：放在壓縮包裡的話，有些信箱和 AI App 會拒收。"""
import os
import sys
from pathlib import Path

# 說明文字：技能不見了、找不到 Python
BAT = r"""@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
set "SEO_DATA=%~dp0seo-data"
set "PYTHONDONTWRITEBYTECODE=1"
set "TOOL=@@TOOL@@"
set "OWN=@@PYTHON@@"
if not exist "%TOOL%" goto noskill
set "PY="
if exist "%OWN%" set PY="%OWN%"
if not defined PY py -3 -c "import sys" >nul 2>nul && set "PY=py -3"
if not defined PY python -c "import sys" >nul 2>nul && set "PY=python"
if not defined PY goto nopython
%PY% "%TOOL%" @@COMMAND@@
set "RC=%ERRORLEVEL%"
if defined SEO_QUIET exit /b %RC%
if "%RC%"=="0" for %%F in ("%SEO_DATA%\*.html") do start "" "%%F"
if "%RC%"=="3" for %%F in ("%~dp0*.html") do start "" "%%F"
pause
exit /b %RC%

:noskill
echo The skill is not installed. Give the zip to your AI desktop app again.
if not defined SEO_QUIET pause
exit /b 1

:nopython
echo Python was not found. Ask your AI: help me install Python for the SEO tools.
if not defined SEO_QUIET pause
exit /b 1
"""

COMMAND = """#!/bin/sh
cd "$(dirname "$0")" || exit 1
export SEO_DATA="$PWD/seo-data" PYTHONDONTWRITEBYTECODE=1
TOOL="@@TOOL@@"
PY="@@PYTHON@@"
[ -f "$TOOL" ] || { echo "技能還沒安裝，請把壓縮包再交給 AI 一次。The skill is not installed. Give the ZIP to your AI again."; exit 1; }
[ -x "$PY" ] || PY=$(command -v python3)
# 沒裝開發工具的 Mac，/usr/bin/python3 只會跳出安裝視窗
[ "$PY" = /usr/bin/python3 ] && [ "$(uname)" = Darwin ] && ! xcode-select -p >/dev/null 2>&1 && PY=""
[ -n "$PY" ] || { echo "找不到 Python，請跟 AI 說：幫我安裝 SEO 工具要用的 Python。Python was not found. Ask your AI to install it for the SEO tools."; exit 1; }
"$PY" "$TOOL" @@COMMAND@@
RC=$?
[ -n "$SEO_QUIET" ] && exit $RC
[ $RC -eq 0 ] && open "$SEO_DATA"/*.html
[ $RC -eq 3 ] && open ./*.html
exit $RC
"""


def short(path, home):
    """家目錄用變數表示，使用者名稱是中文時也不會變成亂碼。"""
    try:
        rest = Path(path).relative_to(Path.home())
    except ValueError:
        return str(path)
    return home + os.sep + str(rest)


def write(folder, tool, names):
    """names 是（檔名、要執行的指令）。只寫目前這個系統用得到的。"""
    windows = os.name == "nt"
    home = "%USERPROFILE%" if windows else "$HOME"
    for name, command in names:
        text = (BAT if windows else COMMAND).replace("@@TOOL@@", short(tool, home)).replace("@@PYTHON@@", short(sys.executable, home)).replace("@@COMMAND@@", command)
        f = folder / (name + (".bat" if windows else ".command"))
        with open(f, "w", encoding="utf-8", newline="\r\n" if windows else "\n") as out:
            out.write(text)
        if not windows:
            f.chmod(0o755)
