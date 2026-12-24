# SEO GEO Coach

[Website](https://syuan1230.github.io/seo-geo-coach/en-us/) | [Download ZIP](https://syuan1230.github.io/seo-geo-coach/download/seo-geo-coach.zip) | [繁體中文](README.md)

A free skill that turns ChatGPT, Claude or Gemini into an SEO and GEO coach. Give it your website address. It checks the site first, then teaches you to fix it in ten lessons, one change at a time. No coding needed.

The lesson files, audit reports and dashboard are in Traditional Chinese. Your AI reads them and can teach you in English. Some advertising rules in the wording check are specific to Taiwan.

## Get started

1. [Download seo-geo-coach.zip](https://syuan1230.github.io/seo-geo-coach/download/seo-geo-coach.zip). You don't need to unzip it.
2. Drop it into your AI chat and say "Install this skill and teach me in English".
   - **ChatGPT:** choose Codex in the desktop app.
   - **Claude:** choose Code in the desktop app, or upload the ZIP under Customize > Skills.
   - **Gemini:** use Google Antigravity. The web app can run the lessons too, but you attach the ZIP again each time.
3. Paste your website address.

It does not guarantee rankings and never edits your website by itself. Progress and audit results stay in `Documents/SEO-GEO` on your computer.

## Install it yourself

You need Python 3.9 or later and no other packages.

```
git clone https://github.com/Syuan1230/seo-geo-coach.git
cd seo-geo-coach/seo-geo-coach
python install.py            # ChatGPT (Codex), Gemini CLI, Antigravity
python install.py --claude   # also installs for Claude
```

## License

MIT. The teaching material is adapted from eight MIT-licensed open source projects, listed with the changes in [CREDITS.md](seo-geo-coach/CREDITS.md). Keep `CREDITS.md` and `licenses/` when you share or modify the skill. The original authors did not take part in or endorse this project. Website fonts are under the SIL Open Font License, see [OFL.txt](docs/assets/fonts/OFL.txt).
