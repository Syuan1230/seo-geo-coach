"""產生單一 HTML 進度面板，離線可開。中文和英文都在同一個檔案裡，用右上角的選單切換。"""
import html

import changes
import gsc_report
import i18n
import store
from i18n import listed, t, tr
from site_audit import RULES, grouped, rule

STATES = [("還沒開始", "Not started"), ("看過示範", "Seen a demo"), ("一起做過", "Done together"), ("自己會做", "Can do it alone"), ("七天後還會", "Still can after a week")]


def e(x):
    return html.escape(str(x), quote=True)


def link(url):
    return f'<a href="{e(url)}" target="_blank" rel="noopener">{e(url.split("//")[-1])}</a>'


def table(heads, rows, name=""):
    return f'<div class="s {name}"><table><tr>{"".join(f"<th>{e(h)}</th>" for h in heads)}</tr>{"".join(rows)}</table></div>'


def next_step(cfg, audit, prog, lessons):
    if cfg["sites"] and not audit:
        return t("先檢查網站", "Check the website first"), t("雙擊「1-檢查網站」，或請 AI 執行全站檢查。", "Double-click “1-check-website”, or ask your AI to check the whole site.")
    if audit and audit.get("left"):
        return t("把網站檢查完", "Finish the website check"), t(f"還有約 {audit['left']} 頁。雙擊「1-檢查網站」，或請 AI 再執行一次檢查，會接著做。", f"About {audit['left']} pages to go. Double-click “1-check-website” or ask your AI to run the check again. It will continue.")
    if due := next((x for x in changes.waiting() if changes.is_due(x)), None):
        return t(f"回來看改過的頁面：{changes.name(due)}", f"Look again at {changes.name(due)}"), t(
            f"{due['date']} 改了{due['what']}。{changes.how(due)}看完告訴 AI 結果，或把匯出的檔案給它。",
            f"You changed this on {due['date']}: {due['what']}. {changes.how(due)} Tell your AI what you see, or give it the exported file.")
    for n, l in enumerate(lessons, 1):
        if prog.get("lessons", {}).get(str(n), {}).get("state", 0) < 3:
            return t(f"第 {n} 課：{l['name']}", f"Lesson {n}: {l['name']}"), t(
                f"對 AI 說「我要上第 {n} 課」。{l['done']}才算完成。模型用途：{l['model']}，名稱見使用說明。",
                f"Tell your AI “Start lesson {n}”. You are done when you {l['done']}. Model: {l['model']}.")
    return t("跑每月檢查", "Run the monthly check"), t("匯出 Search Console 資料，再重新檢查網站。", "Export your Search Console data, then check the website again.")


def issues(audit):
    pages = {s: sum(p["site"] == s for p in audit["pages"]) for s in audit["sites"]}
    line = listed(s.split("//")[-1] + t(f" {n} 頁", f" ({n} pages)") for s, n in pages.items())
    c = audit.get("compare")
    change = t(f"和 {e(c['with'])} 比較，修好 <b>{len(c['fixed'])}</b> 筆，新增 <b>{len(c['new'])}</b> 筆。",
               f"Since {e(c['with'])}: <b>{len(c['fixed'])}</b> fixed, <b>{len(c['new'])}</b> new.") if c else t("這次沒有和之前比較。", "No earlier check to compare with.")
    when = t(f"{e(audit['date'])} 檢查 {e(line)}。", f"Checked {e(line)} on {e(audit['date'])}. ")
    if audit.get("platform"):
        when += t(f"架站平台：{e(audit['platform'])}。", f"Built with {e(audit['platform'])}. ")
    rows = []
    for code, items in grouped(audit["issues"]):
        pr, name, why, fix, who, lesson = rule(code)
        li = "".join(f'<li>{link(i["url"])}<span>{e(tr(i["detail"]))}</span></li>' for i in items)
        rows.append(f'<details data-who="{RULES[code][4]}"><summary><i class="p{pr}">P{pr}</i><b>{e(name)}</b><span>{e(who)}</span><em>{len(items)}</em></summary>'
                    f'<p>{e(why)}</p><p><b>{t("怎麼改：", "How to fix: ")}</b>{e(fix)}</p>'
                    f'<p class="m">{e(t(f"可對 AI 說：「帶我處理{name}」。對應第 {lesson} 課。", f"Tell your AI: “Help me fix this: {name}”. See lesson {lesson}."))}</p><ul>{li}</ul></details>')
    buttons = "".join(f'<button type="button" data-f="{k}"{on}>{e(x)}</button>' for k, x, on in (("", t("全部", "All"), ' class="on"'), ("self", t("自己處理", "For you"), ""), ("dev", t("網站公司處理", "For the web team"), "")))
    return f'<section><h2>{t("網站問題", "Website issues")}</h2><p class="m">{when}{change}</p><div class="f">{buttons}</div>{"".join(rows)}</section>'


def changed(prog):
    """改過的頁面：等著看的在前面，看過的在後面。"""
    items = []
    for x in [*changes.waiting(), *[x for x in prog.get("changes", []) if x["closed"]][-10:][::-1]]:
        was, now = (x["before"] or {}).get("title"), (x["after"] or {}).get("title")
        titles = t("。標題：", ". Title: ") + (was or t("沒有", "none")) + " → " + now if x["before"] and now and was != now else ""
        state = x["result"] if x["closed"] else t("該回來看了", "Time to look again") if changes.is_due(x) else t(f"{x['look']} 回來看", f"Look again on {x['look']}")
        figures = t("。", ". ") + gsc_report.seen(x) if x.get("seen") else ""
        due = " due" if not x["closed"] and changes.is_due(x) else ""
        items.append(f'<li><b>{e(x["what"])}</b>{link(x["where"]) if x["page"] else e(x["where"])}<span class="m">{e(x["date"] + titles)}</span><span class="r{due}">{e(state + figures)}</span></li>')
    return f'<section><h2>{t("改過的頁面", "Pages you changed")}</h2><ul class="facts">{"".join(items)}</ul></section>' if items else ""


def body(cfg, audit, prog, gsc, ai, geo):
    lessons = store.lessons()
    company = cfg["company"] or t("我的網站", "My website")
    head, text = next_step(cfg, audit, prog, lessons)
    parts = [f'<section class="next"><p class="k">{t("下一步", "Next step")}</p><h2>{e(head)}</h2><p>{e(text)}</p></section>']
    parts.append(changed(prog))
    if audit:
        parts.append(issues(audit))

    rows = []
    for n, l in enumerate(lessons, 1):
        st = prog.get("lessons", {}).get(str(n), {})
        lv = st.get("state", 0)
        rows.append(f'<tr><td>{n}</td><td><b>{e(l["name"])}</b><br><span class="m">{e(l["learn"])}<br>{t("模型用途：", "Model: ")}{e(l["model"])}</span></td>'
                    f'<td><meter min="0" max="4" value="{lv}">{lv}</meter><br>{e(tr(STATES[lv]))}</td><td>{e(st.get("evidence", ""))}</td></tr>')
    parts.append(f'<section><h2>{t("學習進度", "Lessons")}</h2>{table((t("課", "No."), t("內容", "Lesson"), t("程度", "Level"), t("證據", "Evidence")), rows, "l")}</section>')

    if gsc:
        rows = [f'<tr><td>{e(x["name"])}</td><td>{x["impressions"]:.0f}</td><td>{x["position"]:.1f}</td><td>{e(x["owner"] or t("尚未分配", "Not assigned"))}</td></tr>' for x in gsc["near"][:8]]
        note = t(f"{gsc['date']} 分析。非品牌點擊 {gsc['nonbrand_clicks']:.0f}，品牌點擊 {gsc['brand_clicks']:.0f}。", f"Data from {gsc['date']}. Non-brand clicks: {gsc['nonbrand_clicks']:.0f}. Brand clicks: {gsc['brand_clicks']:.0f}. ")
        note += t("資料量小，先當線索。", "There is little data, so treat it as a hint.") if gsc["small"] else ""
        if (x := gsc.get("trend")) and x["now"] is not None and x["before"] is not None:
            note += t(f"到 {x['to']} 的 28 天有 {x['now']:.0f} 次點擊，前 28 天 {x['before']:.0f} 次。", f" {x['now']:.0f} clicks in the 28 days to {x['to']}, {x['before']:.0f} in the 28 days before.")
        heads = (t("快到第一頁的查詢", "Queries close to page one"), t("曝光", "Impressions"), t("平均排名", "Position"), t("負責頁面", "Page in charge"))
        parts.append(f'<section><h2>{t("Google 搜尋成效", "Google search results")}</h2><p class="m">{e(note)}</p>{table(heads, rows)}</section>')
    if ai:
        rows = [f'<tr><td>{e(x["name"].split("//")[-1])}</td><td>{x["impressions"]:.0f}</td><td>{x["clicks"]:.0f}</td></tr>' for x in ai["pages"][:8]]
        note = t(f"{ai['date']} 分析 Search Console 的生成式 AI 報表：{ai['impressions']:.0f} 次曝光、{ai['clicks']:.0f} 次點擊。只算 Google 搜尋裡的 AI。", f"Generative AI report from Search Console, read on {ai['date']}: {ai['impressions']:.0f} impressions and {ai['clicks']:.0f} clicks. Covers AI inside Google Search only.")
        parts.append(f'<section><h2>{t("Google 的 AI 回答", "Google AI answers")}</h2><p class="m">{e(note)}</p>{table((t("出現最多的頁面", "Pages shown most"), t("曝光", "Impressions"), t("點擊", "Clicks")), rows)}</section>')
    if geo:
        yes, no = t("有", "Yes"), t("沒有", "No")
        rows = [f'<tr><td>{e(g["date"])}</td><td>{e(g["tool"])}</td><td>{e(t("第 {} 題", "Question {}").format(g["question"]))}</td><td>{yes if g["mentioned"] else no}</td><td>{e(g.get("cited") or "—")}</td><td>{e(g.get("wrong") or "—")}</td></tr>' for g in geo[-20:][::-1]]
        hit = sum(g["mentioned"] for g in geo)
        note = t(f"{len(geo)} 次紀錄中有 {hit} 次提到。AI 每次回答不同，看趨勢就好。", f"Mentioned in {hit} of {len(geo)} records. AI answers change every time, so look at the trend.")
        heads = (t("日期", "Date"), t("工具", "Tool"), t("題目", "Question"), t("提到", "Mentioned"), t("引用", "Cited"), t("講錯", "Wrong"))
        parts.append(f'<section><h2>{e(t(f"AI 有沒有提到{company}", f"Does AI mention {company}?"))}</h2><p class="m">{note}</p>{table(heads, rows)}</section>')
    facts = prog.get("facts", {})
    if facts:
        items = "".join(f'<li><b>{e(k)}</b>{e(v["value"])}<span class="m">{t("來源：", "Source: ")}{e(v["source"])}{t("，", ", ")}{e(v["date"])}</span></li>' for k, v in facts.items())
        parts.append(f'<section><h2>{t("已確認的公司事實", "Confirmed company facts")}</h2><ul class="facts">{items}</ul></section>')
    terms = prog.get("terms", {})
    waiting = sum(x["name"] not in terms for x in cfg["ask_terms"])
    if terms or waiting:
        rows = [f'<tr><td>{e(k)}</td><td>{e(" / ".join(x for x in (v.get("zh"), v.get("en"), v.get("ja")) if x))}</td><td>{e(v["source"])}</td></tr>' for k, v in terms.items()]
        note = t(f"已確認 {len(terms)} 個，還有 {waiting} 個等你回答。寫到的時候 AI 會問你。", f"{len(terms)} confirmed and {waiting} waiting for you. Your AI will ask when it needs them.")
        parts.append(f'<section><h2>{t("產業用語", "Trade terms")}</h2><p class="m">{note}</p>{table((t("名稱", "Name"), t("對外寫法", "Public wording"), t("誰確認", "Confirmed by")), rows) if rows else ""}</section>')
    return (f'<h1>{e(t(f"{company} SEO 進度", f"{company} SEO progress"))}</h1><p class="m">{t(f"更新：{store.now()}。這個檔案只在你的電腦裡。", f"Updated {store.now()}. This file stays on your computer.")}</p>' + "".join(parts))


def build():
    cfg, prog = store.site(), store.read("progress.json", {})
    main = i18n.ui()
    data = (store.read("latest-audit.json", None), prog, store.read("latest-gsc.json", None), store.read("latest-ai-search.json", None), store.read("ai-visibility.json", []))
    views = []
    for lang in i18n.LANGS:
        with i18n.using(lang):
            title = t(f"{cfg['company'] or '我的網站'} SEO 進度", f"{cfg['company'] or 'My website'} SEO progress")
            views.append(f'<main lang="{lang}" data-title="{e(title)}"{"" if lang == main else " hidden"}>{body(cfg, *data)}</main>')
    options = "".join(f'<option value="{k}"{" selected" if k == main else ""}>{v}</option>' for k, v in i18n.LANGS.items())
    f = store.doc("panel")
    f.write_text(TEMPLATE.replace("@@LANG@@", main).replace("@@OPTIONS@@", options).replace("@@TITLE@@", e(cfg["company"] or "SEO")).replace("@@VIEWS@@", "".join(views)), encoding="utf-8")
    return f


TEMPLATE = """<!doctype html><html lang="@@LANG@@"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>@@TITLE@@</title>
<style>:root{--a:#17585f;--t:#23262b;--m:#646b75;--l:#dfe2e6;--b:#f6f7f8}*{box-sizing:border-box}[hidden]{display:none!important}body{margin:0;background:var(--b);color:var(--t);font:16px/1.65 "Segoe UI","Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif}main,.lang{max-width:960px;margin:auto;padding:0 20px}main{padding-bottom:60px}.lang{display:flex;justify-content:flex-end;align-items:center;gap:8px;padding-top:20px;font-size:14px}select{font:inherit;min-height:40px;padding:0 10px;border:1px solid var(--l);border-radius:6px;background:#fff;color:inherit}h1{font-size:26px;margin:0}h2{font-size:20px;margin:0 0 8px}h1,h2{text-wrap:balance}p{margin:4px 0 10px}.m{color:var(--m);font-size:14px}section{background:#fff;border:1px solid var(--l);border-radius:8px;padding:20px;margin-top:18px}.next{background:var(--a);color:#fff;border:0}.next h2{font-size:24px}.k{font-size:14px;margin:0}details{border-top:1px solid var(--l)}summary{display:flex;gap:12px;align-items:center;padding:12px 0;cursor:pointer}summary b{flex:1}summary span{color:var(--m);font-size:14px}summary em{font-style:normal;font-variant-numeric:tabular-nums;min-width:36px;text-align:right}i{font-style:normal;font-size:13px;padding:1px 7px;border-radius:4px;background:#eceef0}.p1{background:var(--a);color:#fff}.p2{background:#d8e8e8;color:#0f4046}details ul{margin:0 0 16px;padding:0;list-style:none;max-height:340px;overflow:auto;font-size:14px}li{padding:6px 0;border-top:1px solid #eef0f2;overflow-wrap:anywhere}li span{display:block;color:var(--m)}a{color:var(--a)}button{font:inherit;font-size:14px;padding:6px 12px;margin:0 8px 10px 0;border:1px solid var(--l);background:#fff;color:inherit;border-radius:6px;cursor:pointer}button.on{border-color:var(--a);color:var(--a)}.s{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px}th,td{text-align:left;padding:9px 10px 9px 0;border-top:1px solid var(--l);vertical-align:top}th{color:var(--m);border:0;white-space:nowrap}meter{width:90px}.facts{list-style:none;margin:0;padding:0}.facts b{margin-right:12px}@media(max-width:600px){.l tr{display:grid;grid-template-columns:28px 1fr;border-top:1px solid var(--l);padding:8px 0}.l tr:first-child{display:none}.l td{border:0;padding:2px 0}.l td:nth-child(n+3){grid-column:2}}li .r{color:inherit}li .due{color:var(--a);font-weight:700}:focus-visible{outline:2px solid var(--a);outline-offset:2px}</style>
<div class="lang"><label for="lang">語言 / Language</label><select id="lang">@@OPTIONS@@</select></div>
@@VIEWS@@
<script>
const pick = document.getElementById('lang'), views = [...document.querySelectorAll('main')];
const show = lang => {
  views.forEach(v => { v.hidden = v.lang !== lang; if (!v.hidden) document.title = v.dataset.title; });
  document.documentElement.lang = pick.value = lang;
};
pick.onchange = () => { show(pick.value); try { localStorage.setItem('seo-geo-coach-ui', pick.value); } catch (e) {} };
let saved = null;
try { saved = localStorage.getItem('seo-geo-coach-ui'); } catch (e) {}
show(views.some(v => v.lang === saved) ? saved : document.documentElement.lang);
const buttons = [...document.querySelectorAll('[data-f]')];
buttons.forEach(b => b.onclick = () => {
  buttons.forEach(x => x.classList.toggle('on', x.dataset.f === b.dataset.f));
  document.querySelectorAll('details').forEach(d => { d.hidden = !!b.dataset.f && d.dataset.who !== b.dataset.f && d.dataset.who !== 'both'; });
});
</script></html>"""
