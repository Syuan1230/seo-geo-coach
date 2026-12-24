# Credits and license

[中文](CREDITS.md)

This skill is released under the MIT License (see `LICENSE.txt`). The teaching material is adapted from eight MIT-licensed open source projects. The tools were written separately.

| Module | Source | What we used |
|---|---|---|
| `modules/coach` | [seo-coach](https://github.com/akseolabs-seo/seo-coach) | Teaching method, Search Console, GA4, principles, and exercises. Its material on titles, keywords, technical issues, shops, and local businesses is in the other modules |
| `modules/audit` | [claude-seo](https://github.com/AgriciDaniel/claude-seo) | Checks for pages, technical issues, structured data, languages, and images, and before-and-after comparison. The original concept for the language checks is by Chris Muller (Pro Hub Challenge) |
| `modules/geo` | [geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude), plus Google documents collected by claude-seo | Citability, brand mentions, platform checks |
| `modules/writing` | [claude-blog](https://github.com/AgriciDaniel/claude-blog), plus content planning from claude-seo | Planning, writing, editing, fact-checking, and article templates |
| `modules/humanize/chinese.md` | [Humanizer-zh-TW](https://github.com/kevintsai1202/Humanizer-zh-TW) (version of 2026-09-25) | Removing AI phrasing in Traditional Chinese, groups A to F |
| `modules/humanize/english.md` | [humanizer](https://github.com/blader/humanizer) 5.0.2 | Removing AI phrasing in English, groups A to F |
| `modules/humanize/english-patterns.md` | [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) 3.43.0 | English word lists and sentence patterns |
| `modules/humanize/japanese.md`, `modules/humanize/japanese-patterns.md` | [yomiyasu](https://github.com/nanaism/yomiyasu) 3.6.1 | Japanese editing principles, translated phrasing, and word lists |

- The full licenses are in `licenses/third-party.txt`, with the NOTICE files of claude-blog and avoid-ai-writing. Please keep that file when you share or change this skill.
- Every adapted file names its source at the top or the bottom. More than a hundred source files became one file per topic, rechecked, with official links and the date of the check, in Chinese and English.
- Mainly removed: commands and paid services that aren't included, total scores and statistics with no basis, detection programs for developers, “you may add facts yourself”, and everything about text watermarks.
- Written for this skill: `tools/`, `install.py`, `core/`, `modules/vendor/`, each module's guide, groups G to J in Chinese, groups G to I in English, chapters 8 to 10 in Japanese, and the invented businesses in all exercises. The tools use only what comes with Python.
- The authors of these projects did not take part in or endorse this skill.
