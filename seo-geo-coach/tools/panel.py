"""產生單一 HTML 進度面板，離線可開。"""
import html

import store
from site_audit import RULES, grouped

STATES = ["還沒開始", "看過示範", "一起做過", "自己會做", "七天後還會"]


def e(x):
    return html.escape(str(x), quote=True)


def next_step(audit, prog, lessons):
    if not audit:
        return "先檢查網站", "雙擊「1-檢查網站」，或請 AI 執行全站檢查。"
    for n, l in enumerate(lessons, 1):
        if prog.get("lessons", {}).get(str(n), {}).get("state", 0) < 3:
            return f"第 {n} 課：{l['name']}", f"對 AI 說「我要上第 {n} 課」。{l['done']}才算完成。模型用途：{l['model']}，名稱見使用說明。"
    return "跑每月檢查", "匯出 Search Console 資料，再重新檢查網站。"


def build():
    cfg, audit, prog = store.site(), store.read("latest-audit.json", None), store.read("progress.json", {})
    gsc, geo, lessons = store.read("latest-gsc.json", None), store.read("ai-visibility.json", []), store.core("lessons.json")
    company = cfg["company"] or "我的網站"
    head, body = next_step(audit, prog, lessons)
    parts = [f'<section class="next"><p class="k">下一步</p><h2>{e(head)}</h2><p>{e(body)}</p></section>']
    if audit:
        cmpv = audit.get("compare")
        pages = {s: sum(p["site"] == s for p in audit["pages"]) for s in audit["sites"]}
        line = "、".join(f"{s.split('//')[-1]} {n} 頁" for s, n in pages.items())
        chg = f'和 {e(cmpv["with"])} 比較，修好 <b>{len(cmpv["fixed"])}</b> 筆，新增 <b>{len(cmpv["new"])}</b> 筆。' if cmpv else "這次沒有和之前比較。"
        rows = []
        for rule, items in grouped(audit["issues"]):
            pr, name, why, fix, who, lesson = RULES[rule]
            li = "".join(f'<li><a href="{e(i["url"])}" target="_blank" rel="noopener">{e(i["url"].split("//")[-1])}</a><span>{e(i["detail"])}</span></li>' for i in items)
            rows.append(f'<details data-who="{e(who)}" data-p="{pr}"><summary><i class="p{pr}">P{pr}</i><b>{e(name)}</b><span>{e(who)}</span><em>{len(items)}</em></summary>'
                        f'<p>{e(why)}</p><p><b>怎麼改：</b>{e(fix)}</p><p class="m">可對 AI 說：「帶我處理{e(name)}」。對應第 {lesson} 課。</p><ul>{li}</ul></details>')
        parts.append(f'<section><h2>網站問題</h2><p class="m">{e(audit["date"])} 檢查 {e(line)}。{chg}</p><div class="f"><button data-f="">全部</button><button data-f="自己">自己處理</button><button data-f="網站公司">網站公司處理</button></div>{"".join(rows)}</section>')
    ls = []
    for n, l in enumerate(lessons, 1):
        st = prog.get("lessons", {}).get(str(n), {})
        lv = st.get("state", 0)
        ls.append(f'<tr><td>{n}</td><td><b>{e(l["name"])}</b><br><span class="m">{e(l["learn"])}<br>模型用途：{e(l["model"])}</span></td><td><meter min="0" max="4" value="{lv}">{lv}</meter><br>{STATES[lv]}</td><td>{e(st.get("evidence", ""))}</td></tr>')
    parts.append(f'<section><h2>學習進度</h2><div class="s"><table><tr><th>課</th><th>內容</th><th>程度</th><th>證據</th></tr>{"".join(ls)}</table></div></section>')
    if gsc:
        near = "".join(f'<tr><td>{e(x["name"])}</td><td>{x["impressions"]:.0f}</td><td>{x["position"]:.1f}</td><td>{e(x["owner"] or "尚未分配")}</td></tr>' for x in gsc["near"][:8])
        parts.append(f'<section><h2>Google 搜尋成效</h2><p class="m">{e(gsc["date"])} 分析。非品牌點擊 {gsc["nonbrand_clicks"]:.0f}，品牌點擊 {gsc["brand_clicks"]:.0f}。{"資料量小，先當線索。" if gsc["small"] else ""}</p><div class="s"><table><tr><th>快到第一頁的查詢</th><th>曝光</th><th>平均排名</th><th>負責頁面</th></tr>{near}</table></div></section>')
    if geo:
        rows = "".join(f'<tr><td>{e(g["date"])}</td><td>{e(g["tool"])}</td><td>第 {e(g["question"])} 題</td><td>{"有" if g["mentioned"] else "沒有"}</td><td>{e(g.get("cited") or "—")}</td><td>{e(g.get("wrong") or "—")}</td></tr>' for g in geo[-20:][::-1])
        hit = sum(g["mentioned"] for g in geo)
        parts.append(f'<section><h2>AI 有沒有提到{e(company)}</h2><p class="m">{len(geo)} 次紀錄中有 {hit} 次提到。AI 每次回答不同，看趨勢就好。</p><div class="s"><table><tr><th>日期</th><th>工具</th><th>題目</th><th>提到</th><th>引用</th><th>講錯</th></tr>{rows}</table></div></section>')
    facts = prog.get("facts", {})
    if facts:
        parts.append("<section><h2>已確認的公司事實</h2><ul class='facts'>" + "".join(f"<li><b>{e(k)}</b>{e(v['value'])}<span class='m'>來源：{e(v['source'])}，{e(v['date'])}</span></li>" for k, v in facts.items()) + "</ul></section>")
    terms = prog.get("terms", {})
    waiting = sum(t["name"] not in terms for t in cfg["ask_terms"])
    rows = "".join(f"<tr><td>{e(k)}</td><td>{e('／'.join(x for x in (v.get('zh'), v.get('en'), v.get('ja')) if x))}</td><td>{e(v['source'])}</td></tr>" for k, v in terms.items())
    table = f'<div class="s"><table><tr><th>名稱</th><th>對外寫法</th><th>誰確認</th></tr>{rows}</table></div>' if rows else ""
    if terms or waiting:
        parts.append(f'<section><h2>產業用語</h2><p class="m">已確認 {len(terms)} 個，還有 {waiting} 個等你回答。寫到的時候 AI 會問你。</p>{table}</section>')
    f = store.data_dir() / "面板.html"
    f.write_text(TEMPLATE.replace("@@BODY@@", "".join(parts)).replace("@@DATE@@", store.now()).replace("@@NAME@@", e(company)), encoding="utf-8")
    return f


TEMPLATE = """<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>@@NAME@@ SEO 進度</title>
<style>:root{--a:#17585f;--t:#23262b;--m:#646b75;--l:#dfe2e6;--b:#f6f7f8}*{box-sizing:border-box}body{margin:0;background:var(--b);color:var(--t);font:16px/1.65 "Noto Sans TC","Microsoft JhengHei",sans-serif}main{max-width:960px;margin:auto;padding:28px 20px 60px}h1{font-size:26px;margin:0}h2{font-size:20px;margin:0 0 8px}p{margin:4px 0 10px}.m{color:var(--m);font-size:14px}section{background:#fff;border:1px solid var(--l);border-radius:8px;padding:20px;margin-top:18px}.next{background:var(--a);color:#fff;border:0}.next h2{font-size:24px}.k{font-size:14px;margin:0}details{border-top:1px solid var(--l)}summary{display:flex;gap:12px;align-items:center;padding:12px 0;cursor:pointer}summary b{flex:1}summary span{color:var(--m);font-size:14px}summary em{font-style:normal;font-variant-numeric:tabular-nums;min-width:36px;text-align:right}i{font-style:normal;font-size:13px;padding:1px 7px;border-radius:4px;background:#eceef0}.p1{background:var(--a);color:#fff}.p2{background:#d8e8e8;color:#0f4046}details ul{margin:0 0 16px;padding:0;list-style:none;max-height:340px;overflow:auto;font-size:14px}li{padding:6px 0;border-top:1px solid #eef0f2;overflow-wrap:anywhere}li span{display:block;color:var(--m)}a{color:var(--a)}button{font:inherit;font-size:14px;padding:6px 12px;margin:0 8px 10px 0;border:1px solid var(--l);background:#fff;border-radius:6px;cursor:pointer}button.on{border-color:var(--a);color:var(--a)}.s{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px}th,td{text-align:left;padding:9px 10px 9px 0;border-top:1px solid var(--l);vertical-align:top}th{color:var(--m);border:0;white-space:nowrap}meter{width:90px}.facts{list-style:none;padding:0}.facts b{margin-right:12px}:focus-visible{outline:2px solid var(--a);outline-offset:2px}</style>
<main><h1>@@NAME@@ SEO 進度</h1><p class="m">更新：@@DATE@@。這個檔案只在你的電腦裡。</p>@@BODY@@</main>
<script>const b=[...document.querySelectorAll('[data-f]')];b.forEach(x=>x.onclick=()=>{b.forEach(y=>y.classList.toggle('on',y===x));document.querySelectorAll('details').forEach(d=>d.hidden=!!x.dataset.f&&d.dataset.who!==x.dataset.f&&d.dataset.who!=='一起')});if(b[0])b[0].classList.add('on')</script></html>"""
