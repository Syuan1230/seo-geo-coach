# For the AI: what to do with this ZIP

This is an SEO and GEO coaching skill for any company. The user gave you the ZIP so that you **install the skill first, then start coaching**. They don't need to unzip it, type commands or read instructions. For a Chinese-speaking user, follow `AI請先讀這裡.md` instead. For everyone else, use this file and speak the user's language.

## Step 1: Work out where you are

| Your situation | Route |
|---|---|
| You can run commands and write files on the user's computer, for example Codex in the ChatGPT desktop app, Claude Code, Code in the Claude desktop app, or Google Antigravity | **A: Install** |
| You only have a chat and temporary space, for example a normal chat or the web version, with paths like `/mnt/data` | **B: Use it directly** |

If you aren't sure, check whether the home folder is the user's real one, such as `C:\Users\name` or `/Users/name`. **Installing into temporary space doesn't count. Don't say it is installed.**

## A: Install

1. Tell the user in one sentence what will happen: the skill goes into `.agents/skills/seo-geo-coach` in their user folder, and a work folder called `SEO-GEO` is created in Documents. No other software is installed and the website isn't changed. **Then install without waiting for a reply**, because handing you the ZIP was the request.
2. Extract the ZIP to the system's temporary folder (`%TEMP%` on Windows, `/tmp` on a Mac). In the extracted `seo-geo-coach` folder, run:

   ```
   python install.py --lang en-US
   ```

   - If you are Claude, add `--claude` so it is also installed in `~/.claude/skills`.
   - If `python` does nothing, use `py -3 install.py --lang en-US` on Windows or `python3 install.py --lang en-US` on a Mac.
   - If the system asks the user to allow writing, explain why and ask them to approve. The installer only copies files, and you can read it before you run it.
3. If the computer has no Python, don't ask the user to install it. Do it with file operations:
   - Copy the whole `seo-geo-coach` folder into `.agents/skills/` in the user folder. If you are Claude, copy it into `.claude/skills/` too. If an old version is there, move it to `old-versions` in the work folder first.
   - Create `Documents/SEO-GEO` and copy the files in `work-folder/home-en` into it.
   - Lessons, writing and GEO checks work. The site check, wording check and dashboard don't. Bring it up later if they are needed.
4. Confirm that `.agents/skills/seo-geo-coach/SKILL.md` exists before you say it is installed.
5. Read the installed `SKILL.en.md` and begin with “First time”. **You can start now without a restart.** Also tell the user:
   - Where the work folder is, and to open it with this app next time.
   - Which model to use for lessons. See `core/models.en.md` and mention only this app.
   - Next time, just say “Continue my SEO lessons”. If the skill doesn't show up, restart the app.

`~/.agents/skills` is shared by the ChatGPT desktop app (Codex), Gemini CLI and Antigravity. Claude uses `~/.claude/skills`.

## B: Use it directly

1. Extract the ZIP, read `SKILL.en.md` and begin with “First time”. Don't stop to describe the files.
2. In your first message, say in one sentence: “I can't install it permanently here, but we can start right now.” Then add one line for the user's app:
   - ChatGPT: choose Codex in the desktop app and drop the same ZIP in.
   - Claude: under Customize > Skills, press +, choose Create skill, then Upload a skill, and upload this ZIP.
   - Gemini: the web version needs the ZIP again each time. To install it, use Antigravity.
3. If you can't run the tools, look at one page at a time with your web tool or ask the user to paste the content. If you can run Python, use `check` and `gsc` in `tools/seo.py`.
4. Progress can't be saved, so give the progress card at the end of each session or when you suggest a new chat, and ask the user to paste it into the next one.

## Don't

- Don't just summarise the ZIP and ask what the user wants.
- Don't paste all ten lessons or the file list.
- Don't stop because the install failed. Say which step failed and switch to route B. The lessons can still begin.
