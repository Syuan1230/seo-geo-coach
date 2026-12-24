# For the AI: what to do with this ZIP

This is an SEO and GEO coaching skill for any company. The user gave you the ZIP so that you **install the skill first, then start coaching**. They don't need to unzip it, type commands or read instructions. For a Chinese-speaking user, follow `AI-START-HERE.md` instead. For everyone else, use this file and speak the user's language.

## Step 1: Work out where you are

| Your situation | Route |
|---|---|
| You can run commands and write files on the user's computer, for example Codex in the ChatGPT desktop app, Claude Code, Code in the Claude desktop app (with the environment set to Local) or Google Antigravity | **A: Install** |
| You only have a chat and temporary space, for example a normal chat or the web version, with paths like `/mnt/data` | **B: Use it directly** |

If you aren't sure, check whether the home folder is the user's real one, such as `C:\Users\name` or `/Users/name`. **Installing into temporary space doesn't count. Don't say it is installed.**

## A: Install

**If it is already installed, this is an update.** When `.agents/skills/seo-geo-coach` already exists in the user folder, still start from step 2, but open with “I'll switch you to the new version. Your company facts and progress stay.” The old version moves to `old-versions` in the work folder. Afterward, follow “Picking up where you left off” in `SKILL.en.md` and don't ask for the address again.

1. Tell the user in one sentence what will happen: the skill goes into `.agents/skills/seo-geo-coach` in their user folder, and a work folder called `SEO-GEO` is created in Documents. The website isn't changed. **Then install without waiting for a reply**, because handing you the ZIP was the request.
2. Extract the ZIP to the system's temporary folder (`%TEMP%` on Windows, `/tmp` on a Mac). In the extracted `seo-geo-coach` folder, run:

   ```
   python install.py --lang en-US
   ```

   - If you are Claude, add `--claude` so it is also installed in `~/.claude/skills`.
   - The installer only copies files and doesn't go online. You can read it before you run it.
   - **If the sandbox stops you** (permission denied, Operation not permitted, read-only), it can still be installed. Run the same command again in the way that asks the user for approval, and explain why.
3. If `python` does nothing, try the next one in order:
   - Windows: `py -3`, then `%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe` (the Python that comes with the ChatGPT desktop app).
   - Mac: run `xcode-select -p` first. Use `python3` only if it prints a path, or an install window will pop up. Then try `~/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3`.
4. If there is no Python at all, install with file operations first. Don't stop:
   - Copy the whole `seo-geo-coach` folder into `.agents/skills/` in the user folder. If you are Claude, copy it into `.claude/skills/` too. If an old version is there, move it to `old-versions` in the work folder first.
   - Create `Documents/SEO-GEO` and copy the files in `work-folder/en` into it.
   - Lessons, writing and GEO checks work. The site check, wording check and dashboard need Python. The first time one is needed, **ask once**: “Checking the whole website needs Python, which is free, official software. Shall I install it? If not, I'll look at one page at a time.” If they agree, run `winget install -e --id Python.Python.3.14 --scope user` on Windows, or ask them to download it from https://www.python.org/downloads/ on a Mac.
5. Confirm that `.agents/skills/seo-geo-coach/SKILL.md` exists before you say it is installed.
6. Read the installed `SKILL.en.md` and begin with “First time”. **You can start now without a restart.** Also tell the user:
   - Where the work folder is, and to open it with this app next time.
   - Which model to use for lessons. See `core/models.en.md` and mention only this app.
   - Next time, just say “Continue my SEO lessons”. If the skill doesn't show up, restart the app.

`~/.agents/skills` is shared by the ChatGPT desktop app (Codex), Google Antigravity and Gemini CLI. Claude uses `~/.claude/skills`.

## B: Use it directly

1. Extract the ZIP, read `SKILL.en.md` and begin with “First time”. Don't stop to describe the files.
2. In your first message, say in one sentence: “I can't install it permanently here, but we can start right now.” Then add one line for the user's app. Menu names change, so go by meaning if one is missing:
   - **ChatGPT:** choose Codex in the sidebar of the desktop app and drop the same ZIP in. On the web, if Plugins has a Skills tab, you can also choose Add, then Upload from your computer.
   - **Claude:** in the desktop app, open Code at the top of the sidebar, set the environment to Local and drop the same ZIP in. This needs a paid plan. Or open Plugins in the sidebar (https://claude.ai/plugins), choose Add, then Upload plugin, and upload this ZIP, which also works on the free plan. If the sidebar still says Customize, go to Customize > Skills, press + and choose Upload a skill. If it doesn't work, turn on “Create and edit files” under Settings > Capabilities.
   - **Gemini:** at https://gemini.google.com, open Customize in the sidebar (under More if you don't see it), then Skills > Create > Upload, and use the ZIP made for Gemini: https://syuan1230.github.io/seo-geo-coach/download/seo-geo-coach-gemini.zip. You must be 18 or over and signed in.
   - If an older version was uploaded before, delete it first, then upload the new one.
3. If you can't run the tools, look at one page at a time with your web tool or ask the user to paste the content. If you can run Python, use `check` and `gsc` in `tools/seo.py`.
4. Progress can't be saved, so give the progress card at the end of each session or when you suggest a new chat, and ask the user to paste it into the next one.

## Don't

- Don't just summarize the ZIP and ask what the user wants.
- Don't paste all ten lessons or the file list.
- Don't stop because the install failed. Say which step failed and switch to route B. The lessons can still begin.
