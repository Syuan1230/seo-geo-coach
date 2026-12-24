"""文案檢查：風險用詞、AI 腔、未確認術語、尺寸換算，以及改稿前後事實有沒有變。支援中文、英文和日文。"""
import re

import store
from i18n import listed, t, tr
from textkit import CJK, count_words, risky, width

HEALTH = ("涉及醫療效果。不是醫療院所或藥品就不要寫，改說看得到的功能。", "This is a medical claim. Unless you are a clinic or sell medicine, describe a feature people can see.")
RISKS = [
    ("block", r"[\[［【]\s*(?:待確認|to confirm|TBC)[^\]］】\n]*[\]］】]?|\bTBD\b|\bTODO\b|lorem ipsum", ("還有待確認內容，不能發布。", "Something still needs confirming, so it can't be published.")),
    ("block", r"保證(?:有效|見效|第一|治癒|獲利|賺|瘦|排名)|\bguaranteed? (?:results?|ranking|cure|profit)", ("沒有人能保證結果。改寫實際做法、條件或保固內容。", "Nobody can guarantee results. Describe what you do, the conditions or the warranty.")),
    ("block", r"\b(?:cures?|heals?|eliminates?|relieves?|prevents?|treats?)\b[^.\n]{0,30}\b(?:pain(?! points?)|disease|cancer|diabetes|sciatica|scoliosis|insomnia|inflammation)", HEALTH),
    ("block", r"(?:治療|治癒|療效|根治|消炎|排毒|預防)[^。\n]{0,8}(?:疾病|癌|糖尿病|高血壓|失眠|疼痛|過敏|發炎)|(?:改善|緩解|消除)[^。\n]{0,6}(?:腰痛|背痛|痠痛|失眠|過敏|疾病)", HEALTH),
    ("block", r"(?:腰痛|肩こり|痛み|不眠|アレルギー)[^。\n]{0,15}(?:軽減|解消|改善|治)", HEALTH),
    ("fix", r"最(?:便宜|優質|專業|頂級|強大|完美)", ("要拿得出第三方數據或公開資料才能寫，否則刪掉。", "Keep this only with third-party data or public records. Otherwise delete it.")),
    ("fix", r"\b(?:world[- ]class|best[- ]in[- ]class|cutting[- ]edge|state[- ]of[- ]the[- ]art|unparalleled|industry[- ]leading|leading|premier|ultimate|revolutionary|number one|#1)\b", ("沒有證據的形容詞，換成具體規格或事實。", "An adjective with no proof. Use a specification or a fact.")),
    ("fix", r"業界(?:No\.?1|トップ|最高|最安)|日本一|世界一|No\.?1", ("要有調查機構、期間和範圍才能寫，否則刪掉。", "This needs a named survey, period and scope. Otherwise delete it.")),
]
# AI 腔：三種語言最常見的寫法。只是提醒，有事實支持的可以保留
STYLE = {
    "zh": [
        (r"不(?:僅|只)(?:僅|是)?[^。\n]{0,40}(?:更|還|也|而)是?", ("先否定再抬高的句型，直接說重點。", "It denies one thing to praise another. Say the point directly.")),
        (r"(?:在|隨著)[^。，\n]{0,20}(?:時代|浪潮|日益|快速發展|不斷進步|普及)[^。，\n]{0,8}", ("時代背景的開場可以刪掉。", "You can cut openings about the times we live in.")),
        (r"賦能|助力|打造|引領|締造|致力於|深耕|匠心|極致|無縫|全方位|一站式|量身打造", ("說實際做了什麼。說不出來就刪。", "Say what you did. If you can't, delete it.")),
        (r"完美(?:結合|融合|詮釋|呈現)|最佳(?:選擇|夥伴|解決方案)|不二之選|理想(?:選擇|之選)", ("說明為什麼適合，或只留一個真的適合的情況。", "Explain why it fits, or keep the one case where it does.")),
        (r"至關重要|不可或缺|扮演[^。\n]{0,12}角色|彰顯|深入探討|值得一提的是|讓我們(?:一起)?", ("空話或鋪墊，刪掉後意思不變。", "Filler. The meaning stays the same without it.")),
        (r"總而言之|綜上所述|總的來說|期待與您", ("套話收尾，改成明確的下一步。", "A stock ending. Give a clear next step.")),
        (r"優質(?:的)?(?:產品|服務|體驗)|專業(?:的)?團隊|用心(?:的)?服務|高品質(?:的)?(?:產品|服務)", ("換成別家公司也成立。改寫流程、數字或實例。", "Any company could say this. Use your process, a number or an example.")),
        (r"視頻|軟件|網絡(?!紅)|默認|信息(?!素)|質量(?!守恆|數)|屏幕|打印|用戶體驗|支持(?=[^。，\n]{0,6}(?:格式|設備|系統))", ("台灣常用：影片、軟體、網路、預設、資訊、品質、螢幕、列印、使用體驗、支援。", "Mainland Chinese wording. Taiwan uses 影片, 軟體, 網路, 預設, 資訊, 品質, 螢幕, 列印, 使用體驗, 支援.")),
    ],
    "en": [
        (r"\bnot (?:only|just)\b[^.\n]{0,90}\bbut\b", ("直接說重點，不用先否定再轉折。", "Say the point directly instead of denying something first.")),
        (r"\bwhether you(?:'re| are)?\b", ("刪掉開場，從事實開始。", "Cut the opening and start with a fact.")),
        (r"\bat [A-Z][\w&. ]{1,25}, we\b", ("直接說做了什麼。", "Just say what you do.")),
        (r"\bin today's\b|\bin the (?:modern|ever)[- ]\w+", ("時代背景的開場可以刪掉。", "You can cut openings about the times we live in.")),
        (r"\b(?:perfect|ideal|excellent|great) (?:choice|solution|addition)\b|\b(?:perfect|ideal) (?:for|blend)\b", ("說明為什麼適合，或只留一個真的適合的情況。", "Explain why it fits, or keep the one case where it does.")),
        (r"\bplays? an? (?:\w+ )?role\b|\bdelves?\b|\btestament to\b|\b(?:elevate your|look no further|game[- ]changer|unlock the)\b", ("常見 AI 套句，改成具體的動作或結果。", "A stock AI phrase. Use a specific action or result.")),
        (r"\b(?:effortless(?:ly)?|seamless(?:ly)?|versatile|innovative|premium|sleek|timeless|vibrant|sophisticated|comprehensive|meticulous(?:ly)?|crucial|pivotal)\b", ("換成看得到或量得到的事實，沒有就刪。", "Use something people can see or measure, or delete it.")),
        (r"\b(?:ensur(?:e|es|ing)|showcas(?:e|es|ing)|enhanc(?:e|es|ing)|boasts|elevat(?:e|es|ing))\b", ("直接寫怎麼做到，或用 is、has。", "Say how it is done, or use “is” or “has”.")),
        (r"(?:, |—)(?:making|ensuring|providing|offering|allowing|highlighting) [^.\n]{10,}", ("句尾的 -ing 子句常是空話，拆成另一句事實或刪掉。", "An -ing phrase at the end is often filler. Make it a separate fact or delete it.")),
    ],
    "ja": [
        (r"単なる[^。\n]{0,40}(?:ではなく|にとどまらず)|だけでなく", ("先否定再轉折的句型，直接說重點。", "It denies something first. Say the point directly.")),
        (r"革新的|理想的|卓越|シームレス|最適な選択|ワンランク上|こだわり抜いた", ("空泛的形容，換成事實或刪掉。", "A vague adjective. Use a fact or delete it.")),
        (r"ソリューション|体験を(?:最適化|向上|改善)", ("說明實際的產品或功能。", "Name the actual product or feature.")),
        (r"ましょう[！!]?|みてください[！!]?", ("太像廣告，改成直接說明。", "Sounds like an ad. Explain it plainly.")),
        (r"あなた|私たち", ("公司文件多用「当社」或店名，不直接叫讀者 あなた。", "Company text normally uses 当社 or the shop name, and does not address readers as あなた.")),
        (r"することができ", ("改成「〜できます」。", "Use 〜できます.")),
    ],
}
CLAIMS = [
    (("標準或認證", "Standard or certificate"), r"\b(?:ISO ?\d+|HACCP|SGS|CE|FDA|JIS|CNS|EN ?\d{3,}|certifi\w+|patent\w*)\b|認證|認証|專利|特許|獲獎|受賞|檢驗(?:合格|通過)"),
    (("材質、成分或產地", "Material, ingredients or origin"), r"\b(?:material|ingredients?|made (?:in|from|of|by|with)|(?:made|thrown|baked|roasted|brewed|grown|built|sewn|assembled) (?:by hand|locally)|hand[- ]?(?:made|thrown|crafted|sewn)|locally (?:made|grown|sourced)|organic|all[- ]natural|(?:BPA|lead|sugar|gluten|dairy|additive)[- ]free|stoneware|stainless steel|solid wood)\b|\bSUS ?\d{3}|材質|成分|原料|產自|產地|原產|(?:台灣|日本|德國|美國|法國|義大利|韓國)(?:製|進口|生產)|進口|手工|手作|無添加|天然|有機(?!會)|素材|原材料|国産|手作り"),
    (("數量或比例", "Quantity or percentage"), r"[$€£¥]\s?\d|(?<![\w.-])\d[\d,.]*\s?(?:%|％|kg|mm|cm|ml|g|L|liters?|oz|ounces?|cups?|pcs|pieces|units|minutes?|months?|years?|days?|weeks?|hours?|countries|customers|people|employees|inch(?:es)?|ft|feet|lbs?|pounds)(?![A-Za-z])|\d[\d,.]*\s?(?:萬|億|元|天|日|小時|分鐘|個月|人|位|家|件|個|次|倍|台|組|坪|公斤|公分|公克|公升|毫升|円|時間|名|社)|(?<!\d)\d{1,3}\s?(?:多|餘|幾)?\s?年"),
    (("年份", "Year"), r"\b(?:since|in|established) (?:19|20)\d\d\b|(?<!\d)(?:19|20)\d\d\s?年|民國\s?\d{2,3}\s?年"),
    (("保證或承諾", "Promise"), r"\b(?:warranty|guarantee\w*|lead time|MOQ|in stock|refund)\b|保固|保證|退費|退款|交期|到貨|現貨|保証|返金"),
    (("名人或客戶", "Client or endorsement"), r"\b(?:trusted by|supplied to|clients include|featured in)\b|指定(?:使用|品牌)|合作(?:客戶|品牌)|推薦|媒體報導|導入実績"),
    (("比較", "Comparison"), r"\b(?:more|less|better|faster|stronger|cheaper|lighter|longer) than\b|\b(?:the|our|your|america's|taiwan's) (?:\w+ ){0,2}(?:first|only|best|largest|biggest|oldest|fastest|most|leading)\b|第一(?![次步頁天個章課部件位週年季代時手眼印])|唯一|最[大高多快好]|優於|勝過"),
]
COMPARISON = CLAIMS[-1][0]
PROMISES = [k for k, _ in CLAIMS if k[1] in ("Standard or certificate", "Promise")]
CONDITIONS = {"en": ("not", "except", "only", "optional", "indoor", "outdoor", "custom", "minimum", "up to"), "zh": ("不", "僅", "限", "除外", "最低", "以上", "以下", "以內", "約", "需", "可能", "另計"), "ja": ("ない", "ません", "のみ", "以外", "以上", "以下", "約", "要", "別途")}


def main_language(text):
    if len(re.findall(r"[\u3040-\u30ff]", text)) > 8:
        return "ja"
    return "zh" if len(CJK.findall(text)) > len(re.findall(r"[A-Za-z]+", text)) else "en"


def field(text, *names):
    m = re.search(r"^\s*(?:" + "|".join(names) + r")\s*[:：]\s*(.+)$", text, re.I | re.M)
    return m.group(1).strip() if m else ""


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|(?<=[。！？])|\n+", text) if s.strip()]


def open_terms(text):
    """文案用到、但還沒有人確認寫法的產業術語。"""
    done, found = store.progress().get("terms", {}), []
    for w in store.site(False)["ask_terms"]:
        if w["name"] in done:
            continue
        hit = next((m.group(0) for seen in w["seen"] for m in [re.search(re.escape(seen), text, re.I)] if m), None)
        if hit:
            found.append((hit, w["name"], w["ask"]))
    for name, v in done.items():
        for bad in v.get("avoid", []):
            if bad and re.search(re.escape(bad), text, re.I):
                right = " / ".join(x for x in (v.get("zh"), v.get("en"), v.get("ja")) if x)
                found.append((bad, name, t(f"已確認要寫 {right}，請改掉。", f"The confirmed wording is {right}. Please change it.")))
    return found


KEEP = [(("型號", "model"), r"(?<![A-Za-z0-9-])(?=[A-Z0-9.-]*\d)(?=[A-Z0-9.-]*[A-Z])[A-Z0-9]+(?:[.-][A-Z0-9]+)*(?![a-z0-9])"),
        (("數字", "number"), r"(?<![\w.-])\d[\d,]*(?:\.\d+)?(?![A-Za-z0-9.]*[A-Z]\d)")]


def compare(old, new):
    """改稿前後的型號與數字差異。只列出來，由人判斷是不是故意的。"""
    lost, added = [], []
    for name, rx in KEEP:
        a, b = ({x.replace(",", "") for x in re.findall(rx, re.sub(r"(?<=\d)(?=[\u3040-\u9fff])|(?<=[\u3040-\u9fff])(?=\d)", " ", t))} for t in (old, new))
        lost += [f"{tr(name)} {x}" for x in sorted(a - b)]
        added += [f"{tr(name)} {x}" for x in sorted(b - a)]
    la, lb = main_language(old), main_language(new)
    for word in CONDITIONS[la] if la == lb else ():
        a, b = ((len(re.findall(rf"\b{word}s?\b", t, re.I)) if la == "en" else t.count(word)) > 0 for t in (old, new))
        if a != b:
            (lost if a else added).append(t("條件字", "condition word") + f" {word}")
    return lost, added


def style_hits(text, lang=None):
    lang = lang or main_language(text)
    for rx, why in STYLE.get(lang, STYLE["en"]):
        for m in re.finditer(rx, text, re.I if lang != "en" or r"\bat [A-Z]" not in rx else 0):
            yield m.group(0).strip(" ,"), tr(why)


def check(text):
    out = {"block": [], "fix": [], "style": [], "facts": [], "notes": []}
    cfg = store.site(False)
    title = field(text, "SEO title", "title", "SEO 標題（title）", "SEO 標題", "標題", "タイトル")
    desc = field(text, "meta description", "description", "描述", "説明文")
    clinic = {"medical", "device"} & set(cfg["industries"])  # 可以談治療，另外照醫療廣告的規則檢查
    red = store.rules(cfg) + [{"level": l, "match": rx, "why": why[0], "why_en": why[1]} for l, rx, why in RISKS if not (clinic and why is HEALTH)]
    hits = [*risky(text, [r for r in red if r.get("only") != "name"]), *risky(title, [r for r in red if r.get("only") == "name"])]
    taken, said = [], set()
    for m, r in sorted(hits, key=lambda x: x[1]["level"] == "fix"):  # 同一段文字只說一次，嚴重的優先
        if any(m.string is s and a < m.end() and m.start() < b for s, a, b in taken):
            continue
        taken.append((m.string, *m.span()))
        if m.group(0) not in said:
            said.add(m.group(0))
            out[r["level"]].append((m.group(0), t(r["why"], r.get("why_en") or r["why"])))
    seen = {a.lower() for a, _ in out["fix"]}
    for m, why in style_hits(text):
        if m.lower() not in seen:
            out["style"].append((m[:80], why))
            seen.add(m.lower())
    dashes = len(re.findall(r"——|—|――|──", text))
    if dashes >= 2:
        out["style"].append((t(f"破折號 {dashes} 個", f"{dashes} dashes"), t("改成句號、逗號，或把關係寫清楚。", "Use periods or commas, or say how the ideas connect.")))
    out["ask"] = open_terms(text)
    for n in store.needs(cfg) if main_language(text) == "zh" else ():
        if n.get("when") and re.search(n["when"], text, re.I) and not re.search(n["match"], text, re.I):
            out["notes"].append(t(f"這一頁要看得到{n['what']}（{n['law']}）。每頁的頁尾已經有，就不用再寫。",
                                  f"This page must show the {n['what_en']} ({n['law_en']}). Skip this if the footer already has it on every page."))
    if title and width(title) > 65:
        out["notes"].append(t(f"標題寬度約 {width(title)}（中文字算 2），可能被截斷；把重要的字放前面。這是經驗值，不是 Google 規定。",
                              f"The title is about {width(title)} characters wide and may be cut off. Put the important words first. This is a rule of thumb, not a Google rule."))
    if title and re.match(r"^(?=\S*\d)[A-Z0-9-]+\s*[|｜-]", title):
        out["fix"].append((title, t("標題先寫產品或服務類型，再寫型號。", "Put the type of product or service before the model number.")))
    if desc and not 70 <= width(desc) <= 165:
        out["notes"].append(t(f"描述寬度約 {width(desc)}（中文字算 2）；一般約 120–160 比較不會太短或被截斷。",
                              f"The description is about {width(desc)} characters wide. Around 120 to 160 is usually neither too short nor cut off."))
    for mm, inch in re.findall(r"(\d+(?:\.\d+)?)\s?mm\s?[(/（]\s?(\d+(?:\.\d+)?)\s?(?:in\b|inch|inches|\"|”|吋)", text):
        real = float(mm) / 25.4
        if abs(real - float(inch)) > 0.15:
            out["block"].append((f"{mm} mm / {inch} in", t(f"換算不對，應約 {real:.1f} in。", f"Wrong conversion. It should be about {real:.1f} in.")))
    for s in sentences(text):
        kinds = [k for k, rx in CLAIMS if re.search(rx, s, re.I)]
        if kinds:
            out["facts"].append((s[:220], listed(tr(k) for k in kinds)))
    for p in (p.strip() for p in re.split(r"\n\s*\n", text) if count_words(p) >= 25):
        if re.match(r"(?:It|This|They|These|That|He|She|However|But|And|Also)\b|(?:它|這|此|因此|所以|另外|それ|これ)", p):
            out["notes"].append(t(f"段落開頭「{p[:30]}…」離開上下文就看不懂，改用明確名稱開頭。", f"The paragraph starting “{p[:30]}…” makes no sense on its own. Begin with a clear name."))
    out["words"] = count_words(text)
    return out


def markdown(r):
    todo = [t(f"有 {len(r['block'])} 項要先處理", f"{len(r['block'])} to fix first")] if r["block"] else []
    if r["ask"]:
        todo.append(t(f"{'' if todo else '有 '}{len(r['ask'])} 個術語要先問", f"{len(r['ask'])} terms to ask about"))
    verdict = t(f"**{'，'.join(todo)}，還不能發布。**", f"**Not ready to publish: {', '.join(todo)}.**") if todo else t("**沒有抓到必擋的用詞。發布前仍要由公司確認下面的事實。**", "**No blocked wording found. The company still has to confirm the facts below before publishing.**")
    sep = t("：", ": ")
    lines = [t("# 文案檢查", "# Wording check"), "", t(f"約 {r['words']} 字。", f"About {r['words']} words. ") + verdict, ""]
    for name, k in [(t("先處理", "Fix first"), "block"), (t("建議修改", "Suggested changes"), "fix")]:
        if r[k]:
            lines += [f"## {name}", ""] + [f"- `{a}`{sep}{b}" for a, b in r[k]] + [""]
    if r["ask"]:
        lines += [t("## 先問清楚的術語", "## Terms to ask about first"), "", t("一次問一個。確認後用 `term` 指令存起來，以後不再問。", "Ask one at a time. Save the answer with `term` so nobody has to ask again."), ""]
        lines += [f"- `{a}`" + t(f"（{name}）", f" ({name})") + sep + q for a, name, q in r["ask"]] + [""]
    if r["style"]:
        lines += [t("## AI 腔與空話", "## AI phrasing and filler"), "", t("這是提醒，不是判定。有事實支持的可以保留。", "These are hints, not verdicts. Keep anything a fact supports."), ""] + [f"- `{a}`{sep}{b}" for a, b in r["style"]] + [""]
    if r.get("compare"):
        lost, added = r["compare"]
        lines += [t("## 和舊稿比較", "## Compared with the old draft"), ""]
        lines += [t("- 不見了：", "- Missing: ") + listed(lost)] if lost else []
        lines += [t("- 多出來：", "- Added: ") + listed(added) + t("，要說得出來源", ". You need a source for these")] if added else []
        lines += [] if lost or added else [t("- 型號、數字和條件字都沒有變。", "- Model numbers, figures and conditions are unchanged.")]
        lines.append("")
    if r["facts"]:
        lines += [t("## 逐句確認事實", "## Confirm each fact"), "", t("每一句都要找到證據。工具只負責列出，不能判斷真假。", "Every sentence needs evidence. The tool only lists them and can't tell whether they are true."), "",
                  t("| 句子 | 類型 | 證據在哪裡 | 確認 |", "| Sentence | Kind | Where is the evidence | Confirmed |"), "|---|---|---|---|"]
        lines += [f"| {s.replace('|', '／')} | {k} |  | ☐ |" for s, k in r["facts"]] + [""]
    if r["notes"]:
        lines += [t("## 提醒", "## Notes"), ""] + [f"- {x}" for x in r["notes"]]
    return "\n".join(lines)
