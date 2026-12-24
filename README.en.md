# SEO GEO Coach

[Website](https://syuan1230.github.io/seo-geo-coach/en-us/) | [Download ZIP](https://syuan1230.github.io/seo-geo-coach/download/seo-geo-coach.zip) | [繁體中文](README.md)

A free skill that turns ChatGPT, Claude or Gemini into an SEO and GEO coach. Give it your website address. It checks the site first, then teaches you to fix it in ten lessons, one change at a time. No coding needed.

Lessons, audit reports, file names and the dashboard come in English and Traditional Chinese. Switch at the top right of the dashboard, or ask your AI to change the interface. Some background material the AI looks things up in is only in Chinese.

## Get started

1. [Download seo-geo-coach.zip](https://syuan1230.github.io/seo-geo-coach/download/seo-geo-coach.zip). You don't need to unzip it.
2. Drop it into your AI chat and say "Install this skill".
   - **ChatGPT:** choose Codex in the desktop app.
   - **Claude:** choose Code in the desktop app, or upload the ZIP under Customize > Skills.
   - **Gemini:** use Google Antigravity. The web app can run the lessons too, but you attach the ZIP again each time.
3. Paste your website address.

## What it does

- **Ten lessons:** from "Who is searching" to "Your monthly check", all on your own pages.
- **Website check:** finds broken pages, repeated titles, missing descriptions and more, in order, and compares with last time.
- **Writing:** removes AI phrasing while checking that model numbers and figures stay the same, in English, Chinese and Japanese.
- **GEO:** records whether AI mentions you or gets something wrong, using five questions your customers would ask.
- **SEO agencies:** puts jargon, reports and quotes into plain words and drafts a reply.
- **Search Console:** reads your exported file and says which page to work on.

It does not guarantee rankings and never edits your website by itself. Progress and audit results stay in `Documents/SEO-GEO` on your computer.

## Install it yourself

You need Python 3.9 or later and no other packages.

```
git clone https://github.com/Syuan1230/seo-geo-coach.git
cd seo-geo-coach/seo-geo-coach
python install.py --lang en-US            # ChatGPT (Codex), Gemini CLI, Antigravity
python install.py --lang en-US --claude   # also installs for Claude
```

## License

MIT. The teaching material is adapted from eight MIT-licensed open source projects, listed with the changes in [CREDITS.en.md](seo-geo-coach/CREDITS.en.md). Keep the credits files and `licenses/` when you share or modify the skill. The original authors did not take part in or endorse this project. Website fonts are under the SIL Open Font License, see [OFL.txt](docs/assets/fonts/OFL.txt).
