# SEO and GEO work folder

Each website has its own subfolder, named after its domain. `seo-data/` inside it holds progress, audit results and company facts, and `drafts/` holds articles and page text. Use the `seo-geo-coach` skill. If it doesn't load by itself, read `~/.agents/skills/seo-geo-coach/SKILL.en.md`.

- **Use the skill when the user mentions any of these:** lessons, “continue”, checking the website, titles, product pages, articles, translation, “sounds like AI”, not being found on Google or ChatGPT, falling traffic, a redesign or new platform, a hacked site, bad reviews, a Search Console file, or a message, report or quote from an SEO agency.
- Speak the user's language. One idea and one action at a time.
- If there is no website folder yet, begin with “First time” in the skill. If there are several, ask which one.
- Before you start, run the skill's `tools/seo.py status` in that website's folder, then read `seo-data/company-facts.md`, and continue from there. If you can't run it, read `seo-data/handoff.md` and `progress.json`.
- When a piece of work is done and the chat is already long, update the handoff, then suggest a new chat. Mention the benefits, not the technical reason.
- Name drafts after the last part of the page address. Don't edit the JSON in `seo-data/` by hand. Use the skill's `tools/seo.py`.
