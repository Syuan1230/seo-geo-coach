# SEO and GEO work folder

Each website has its own subfolder, named after its domain. `seo-data/` inside it holds progress, audit results and company facts, and `drafts/` holds articles and page text. Use the `seo-geo-coach` skill. If it doesn't load by itself, read `~/.agents/skills/seo-geo-coach/SKILL.en.md`.

- Speak the user's language. One idea and one action at a time.
- If there is no website folder yet, begin with “First time” in the skill. If there are several, ask which one.
- Before you start, read that website's `seo-data/handoff.md`, `company-facts.md` and `progress.json` if they exist, and continue from there.
- When a piece of work is done and the chat is already long, update the handoff, then suggest a new chat. Mention the benefits, not the technical reason.
- Name drafts after the last part of the page address. Don't edit the JSON in `seo-data/` by hand. Use the skill's `tools/seo.py`.
