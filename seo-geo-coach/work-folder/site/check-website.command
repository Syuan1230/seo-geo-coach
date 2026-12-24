#!/bin/sh
cd "$(dirname "$0")" || exit 1
export SEO_DATA="$PWD/seo-data" PYTHONDONTWRITEBYTECODE=1
TOOL="$HOME/.agents/skills/seo-geo-coach/tools/seo.py"
[ -f "$TOOL" ] || { echo "技能還沒安裝，請把壓縮包再交給 AI 一次。The skill is not installed. Give the ZIP to your AI again."; exit 1; }
command -v python3 >/dev/null || { echo "找不到 Python，請跟 AI 說：幫我安裝 SEO 工具要用的 Python。Python was not found. Ask your AI to install it for the SEO tools."; exit 1; }
python3 "$TOOL" audit
RC=$?
[ $RC -eq 0 ] && open "$SEO_DATA"/*.html
[ $RC -eq 3 ] && open ./*.html
exit $RC
