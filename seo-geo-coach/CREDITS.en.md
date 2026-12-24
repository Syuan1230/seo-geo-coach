# Credits and licence

This skill is released under the MIT licence (see `LICENSE`). The teaching material is adapted from eight MIT-licensed open source projects. The tools were written separately.

| Module | Source | What we used |
|---|---|---|
| `modules/coach` | [seo-coach](https://github.com/akseolabs-seo/seo-coach) | The full course, exercises and Search Console dashboard |
| `modules/audit` | [claude-seo](https://github.com/AgriciDaniel/claude-seo) | Checks for pages, technical issues, structured data, languages and images, and before-and-after comparison |
| `modules/geo` | [geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude), plus Google documents collected by claude-seo | Citability, brand mentions, platform checks |
| `modules/writing` | [claude-blog](https://github.com/AgriciDaniel/claude-blog), plus content planning from claude-seo | Planning, writing, editing, fact-checking and article templates |
| `modules/humanize` | [Humanizer-zh-TW](https://github.com/kevintsai1202/Humanizer-zh-TW) (version of 2026-09-25) | Removing AI phrasing in Traditional Chinese |
| `modules/humanize` | [humanizer](https://github.com/blader/humanizer) 5.0.2 | Main rules for English |
| `modules/humanize` | [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) 3.43.0 | English editing principles and detailed word lists |
| `modules/humanize` | [yomiyasu](https://github.com/nanaism/yomiyasu) 3.6.1 | Japanese editing principles, translated phrasing and word lists |

- The full licences are in `licenses/` and `modules/coach/LICENSE`. The NOTICE files of claude-blog and avoid-ai-writing are kept too. Please keep these files when you share or change this skill.
- Each adapted file names its source at the top. Main changes: removed commands and paid services that aren't included, corrected Chinese and Japanese word counts and crawler checks, and dropped total scores with no basis. From the material on AI phrasing we removed “you may add facts yourself” and everything about text watermarks, and did not include its programs.
- `tools/`, `install.py`, `core/`, `modules/vendor/` and each module's guide were written for this skill and use only what comes with Python.
- The authors of these projects did not take part in or endorse this skill.
