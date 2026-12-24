@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
set "SEO_DATA=%~dp0seo-data"
set "PYTHONDONTWRITEBYTECODE=1"
set "TOOL=%USERPROFILE%\.agents\skills\seo-geo-coach\tools\seo.py"
if not exist "%TOOL%" goto noskill
set "PY="
py -3 -c "import sys" >nul 2>nul && set "PY=py -3"
if not defined PY python -c "import sys" >nul 2>nul && set "PY=python"
if not defined PY goto nopython
if "%~1"=="" goto auto
%PY% "%TOOL%" audit --from %*
set "RC=%ERRORLEVEL%"
goto done
:auto
%PY% "%TOOL%" audit
set "RC=%ERRORLEVEL%"
:done
if "%RC%"=="0" for %%F in ("%SEO_DATA%\*.html") do start "" "%%F"
if "%RC%"=="3" for %%F in ("%~dp0*.html") do start "" "%%F"
pause
exit /b %RC%

:noskill
echo The skill is not installed. Give the zip to your AI desktop app again.
pause
exit /b 1

:nopython
echo Python was not found. Ask your AI: help me install Python for the SEO tools.
pause
exit /b 1
