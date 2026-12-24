# SEO GEO Coach

[Website](https://syuan1230.github.io/seo-geo-coach/en-us/) | [Download ZIP](https://syuan1230.github.io/seo-geo-coach/download/seo-geo-coach.zip) | [繁體中文](README.md)

A free skill that turns ChatGPT, Claude or Gemini into an SEO and GEO coach. Give it your website address. It checks the site first, then teaches you to fix it in ten lessons, one change at a time. No coding needed.

Lessons, guides, audit reports, file names and the dashboard come in English and Traditional Chinese. Switch at the top right of the dashboard, or ask your AI to change the interface.

## Get started

1. [Download seo-geo-coach.zip](https://syuan1230.github.io/seo-geo-coach/download/seo-geo-coach.zip). You don't need to unzip it.
2. Drop it into your AI chat and say “Install this skill”.
   - **ChatGPT:** choose Codex in the sidebar of the desktop app.
   - **Claude:** on a paid plan, choose Code in the desktop app and set the environment to Local. On the free plan, open Plugins in the sidebar, choose Add, then Upload plugin.
   - **Gemini:** at gemini.google.com, open Customize in the sidebar, then Skills > Create > Upload, and pick the [Gemini version](https://syuan1230.github.io/seo-geo-coach/download/seo-geo-coach-gemini.zip). On a computer you can also install it with Google Antigravity.
3. Paste your website address.

Next time, say “Continue my SEO lessons”. To get a newer version, download the ZIP again, drop it in and say “Update this skill”. Your company facts and progress stay.

![Progress dashboard with the next step, pages changed and website issues](docs/assets/dashboard-en-us.webp)

The shop is made up. The tools produced this screen.

## What it does

- **Ten lessons:** from “Who is searching” to “Your monthly check”, all on your own pages.
- **Website check:** finds broken pages, repeated titles, missing descriptions and more, in order, and compares with last time.
- **Writing:** removes AI phrasing while checking that model numbers and figures stay the same, in English, Chinese and Japanese.
- **GEO:** records whether AI mentions you or gets something wrong, using five questions your customers would ask.
- **Industry rules:** for 15 industries, such as food, skincare, clinics, tutoring and real estate, it lists what you can't write, what to write instead, and the law and fines behind it. Most detail is on Taiwan, with notes for the US, EU, UK and Japan. This is not legal advice.
- **Tracking changes:** saves the old text before you edit, confirms the live page changed, and reminds you after 30 days to compare.
- **SEO agencies:** puts jargon, reports and quotes into plain words and drafts a reply.
- **Search Console:** reads your exported file, including the new Generative AI report, and says which page to work on.
- **Where to change things:** menu paths for Shopify, WordPress, Wix, Squarespace, Webflow, SHOPLINE, CYBERBIZ, EasyStore and other platforms.
- **When something goes wrong:** step-by-step help for falling traffic, a redesign or move, pages Google can't find, a hacked site, bad reviews, a one-page site or no website yet. After a redesign it checks where every old address goes now.

It does not guarantee rankings and never edits your website by itself. Progress and audit results stay in `Documents/SEO-GEO` on your computer.

## Install it yourself

You need Python 3.9 or later and no other packages.

```
git clone https://github.com/Syuan1230/seo-geo-coach.git
cd seo-geo-coach/seo-geo-coach
python install.py --lang en-US            # ChatGPT (Codex), Google Antigravity, Gemini CLI
python install.py --lang en-US --claude   # also installs for Claude
```

## License

MIT. The teaching material is adapted from eight MIT-licensed open source projects, listed with the changes in [CREDITS.en.md](seo-geo-coach/CREDITS.en.md). Keep the credits files and `licenses/third-party.txt` when you share or modify the skill. The original authors did not take part in or endorse this project. Website fonts are under the SIL Open Font License, see [OFL.txt](docs/assets/fonts/OFL.txt).
