import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import tokenize
import types
import unittest
import unittest.mock
import zipfile
from datetime import date, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
PACK = BASE / "seo-geo-coach" if (BASE / "seo-geo-coach").is_dir() else BASE
sys.path.insert(0, str(PACK / "tools"))
os.environ["SEO_DATA"] = tempfile.mkdtemp()
import changes
import copy_check as c
import gsc_report as g
import i18n
import moved
import panel
import platforms
import site_audit as s
import site_profile
import store
import textkit as k


def page(title, body, desc="這一頁介紹我們的手工麵包種類、價格和預約方式。", h1="標題", head="", wrap="div", lang="zh-Hant"):
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{title}</title><meta name="description" content="{desc}">{head}</head>'
            f'<body><header><nav><a href="/">首頁</a><a href="/about">關於我們</a><a href="/menu/toast">吐司</a><a href="/menu/bagel">貝果</a><a href="/contact.pdf">型錄</a></nav></header>'
            f"<{wrap}><h1>{h1}</h1>{body}</{wrap}><footer>版權所有 選單文字</footer></body></html>")


LONG = "這款吐司用高筋麵粉和鮮奶製作，每天早上六點出爐，適合早餐和三明治。" * 5
BAKERY = {
    "/robots.txt": "User-agent: *\nDisallow: /admin",
    "/": page("小麥日常", LONG + '<img src="a.jpg"><img src="b.jpg" alt="">'),
    "/about": page("關於小麥日常", "我們有 20 年烘焙經驗，成立於 2010 年。" + LONG, desc="我們有 15 年的經驗，每天現做。"),
    "/menu/toast": page("A-12", LONG, head='<script type="application/ld+json">{"@type":"Product","name":"鮮奶吐司"}</script>'),
    "/menu/bagel": page("貝果｜小麥日常", "可以改善失眠", desc="h1{ color:red } 貝果"),
    "/admin": page("後台", LONG),
}
MAKER = {
    "/robots.txt": "User-agent: *\nAllow: /\nUser-agent: OAI-SearchBot\nDisallow: /\nSitemap: http://HOST/map.xml",
    "/map.xml": "<sitemapindex><sitemap><loc>http://HOST/p.xml</loc></sitemap></sitemapindex>",
    "/p.xml": "<urlset>" + "".join(f"<url><loc><![CDATA[http://HOST{p}]]></loc></url>" for p in ("/", "/products/valve", "/products/x-200", "/oem", "/app", "/gone", "/file.pdf")) + "</urlset>",
    "/": page("Acme Valves", "word " * 80, desc="Brass valves for water systems, made to order.", wrap="main", lang="en"),
    "/products/valve": page("Brass Ball Valve | Acme Valves", "Durable brass valve for cold water. " * 3, desc="Same text", wrap="main", lang="en"),
    "/products/x-200": page("X-200", "word " * 80, desc="Same text", wrap="main", lang="en"),
    "/oem": page("OEM Valve Manufacturer", "", desc="Same text", wrap="main", lang="en"),
    "/app": '<html><head><title>App</title></head><body><div id="root"></div><script></script><script></script><script></script></body></html>',
}


def getter(site, base="http://x.test"):
    def get(url, tries=2):
        p = url[len(base):] or "/"
        return (200, url, site[p].replace("HOST", "x.test")) if p in site else (404, url, "")
    return get


def fresh(**kw):
    os.environ["SEO_DATA"] = str(Path(tempfile.mkdtemp()) / "seo-data")
    cfg = {**json.loads(json.dumps(store.EMPTY)), "sites": ["http://x.test"], **kw}
    store.write("site.json", cfg)
    return cfg


def rules(r):
    return {(i["rule"], s.path_of(i["url"])) for i in r["issues"]}


QUIET = {"log": lambda *_: 0, "delay": 0}


class Text(unittest.TestCase):
    def test_words_width_language(self):
        self.assertEqual(k.count_words("手工麵包 makes bread"), 6)
        self.assertEqual(k.width("麵包 A"), 6)
        self.assertEqual(k.language("en", LONG), "zh")
        self.assertEqual(k.language("", "これは日本語の文章です。とてもおいしいパンを毎日焼いています。"), "ja")
        self.assertEqual(k.language("de", "Wir backen jeden Tag " * 10), "de")

    def test_robots(self):
        r = k.parse_robots("User-agent: GPTBot\nUser-agent: ClaudeBot\nDisallow: /\n\nUser-agent: *\nDisallow: /a\nAllow: /a/b")
        self.assertFalse(k.robots_allows(r, "ClaudeBot"))
        self.assertTrue(k.robots_allows(r, "Googlebot", "/a/b/c"))
        self.assertFalse(k.robots_allows(r, "Googlebot", "/a/c"))

    def test_body_without_main(self):
        p = k.parse(page("t", "內文在這裡"))
        self.assertEqual(p.main_text, "內文在這裡")
        self.assertEqual(p.h1, ["標題"])

    def test_broken_html(self):
        """真實網頁常見的寫法：沒有 </head>、描述寫兩次、多出來的結尾標籤。"""
        p = k.parse("<html><head><title>麵包</title><meta name=description content=''><meta name=description content='第一段'><meta name=description content='第二段'><body><div><p>內文</span></div><p>還有這段</p>")
        self.assertEqual((p.title, p.description, p.main_text), ("麵包", "第一段", "內文\n還有這段"))
        p = k.parse("<head><title>t</title><div>橫幅</div><link rel=canonical href=/a><meta name=viewport content='width=device-width'></head><p>內文</p>")
        self.assertEqual((p.late, p.viewport), ({"canonical"}, True))
        p = k.parse("<body><main></main><div><p>" + LONG + "</p></div><footer>頁尾</footer>")
        self.assertIn("高筋麵粉", p.main_text)
        self.assertNotIn("頁尾", p.main_text)

    def test_structured_data(self):
        ld = '<script type="application/ld+json">%s</script>'
        self.assertEqual(k.parse(ld % '/* <![CDATA[ */{"@graph":[{"@type":["Bakery","Store"]}]}').schema_types, ["INVALID_JSON"])
        self.assertEqual(k.parse(ld % '<!--{"@graph":[{"@type":["Bakery","Store"],"name":"第一行\n第二行"}]}-->').schema_types, ["Bakery", "Store"])

    def test_big5(self):
        self.assertEqual(s.decode("手工麵包".encode("cp950"), "text/html; charset=big5"), "手工麵包")


class Audit(unittest.TestCase):
    def test_crawl_without_sitemap(self):
        cfg = fresh(brand=["小麥日常"], industries=["food"], page_types={"product": ["/menu/*"]}, type="local")
        r = s.run(cfg, getter(BAKERY), **QUIET)
        got = rules(r)
        self.assertEqual({s.path_of(p["url"]) for p in r["pages"]}, {"/", "/about", "/menu/toast", "/menu/bagel"})
        for e in [("TITLE_BARE", "/menu/toast"), ("TITLE_BARE", "/"), ("RISK", "/menu/bagel"), ("DESC_CODE", "/menu/bagel"), ("EMPTY", "/menu/bagel"), ("SCHEMA", "/menu/bagel"), ("SCHEMA", "/"), ("ALT", "/"),
                  ("CONTACT", "/"), ("SITEMAP", "/sitemap.xml"), ("MOBILE", "/about")]:
            self.assertIn(e, got)
        self.assertIn("CONFLICT", {a for a, _ in got})
        self.assertNotIn(("SCHEMA", "/menu/toast"), got)
        self.assertEqual([i["detail"] for i in r["issues"] if i["rule"] == "ALT"], [{"zh-TW": "1/2 張沒有", "en-US": "1 of 2 images"}])

    def test_sitemap_and_compare(self):
        cfg = fresh(company="Acme Valves", type="b2b")
        r = s.run(cfg, getter(MAKER), **QUIET)
        got = rules(r)
        for e in [("THIN", "/products/valve"), ("TITLE_BARE", "/products/x-200"), ("EMPTY", "/oem"), ("JS", "/app"), ("HTTP", "/gone"), ("DUP_DESC", "/oem"), ("BOT", "/robots.txt")]:
            self.assertIn(e, got)
        self.assertNotIn("/file.pdf", {s.path_of(p["url"]) for p in r["pages"]})
        r = s.run(cfg, getter({**MAKER, "/oem": page("OEM Valve Manufacturer", "word " * 60, desc="How our OEM service works.", wrap="main", lang="en")}), **QUIET)
        self.assertEqual({i["rule"] for i in r["compare"]["fixed"]}, {"EMPTY", "DUP_DESC"})
        self.assertEqual(r["compare"]["new"], [])
        self.assertIn("修好", s.markdown(r, cfg))
        self.assertIn("Acme Valves", s.handoff(r, cfg))
        self.assertIn("Acme Valves SEO 進度", panel.build().read_text(encoding="utf-8"))

    def test_new_rules_after_an_update_are_not_new_problems(self):
        """工具更新後多查的項目，不能說成網站新增的問題。"""
        cfg = fresh(company="Acme Valves", type="b2b")
        first = s.run(cfg, getter(MAKER), **QUIET)
        old = store.read("latest-audit.json", None)
        old["rules"] = [x for x in old["rules"] if x != "MOBILE"]
        old["issues"] = [i for i in old["issues"] if i["rule"] != "MOBILE"]
        store.write("latest-audit.json", old)
        again = s.run(cfg, getter(MAKER), **QUIET)
        self.assertIn("MOBILE", {i["rule"] for i in again["issues"]})
        self.assertEqual((again["compare"]["new"], again["compare"]["fixed"]), ([], []))
        self.assertEqual(first["rules"], list(s.RULES))

    def test_stops_in_time_and_continues(self):
        """AI App 會中斷太久的指令，所以時間到就先交出一部分，下次接著做。"""
        cfg = fresh()
        site = {"/robots.txt": "", "/sitemap.xml": "<urlset>" + "".join(f"<loc>http://x.test/p{i}</loc>" for i in range(12)) + "</urlset>", "/": page("小麥日常的手工麵包", LONG), **{f"/p{i}": page(f"第 {i} 款麵包的做法", LONG + str(i)) for i in range(12)}}
        ok, asked = getter(site), []

        def get(url, tries=2):
            asked.append(url)
            return ok(url)

        # 用讀過幾頁當時鐘，結果才不會隨電腦快慢改變
        clock = types.SimpleNamespace(monotonic=lambda: len(asked) * 0.05, sleep=lambda _: None)
        with unittest.mock.patch.object(s, "time", clock):
            a = s.run(cfg, get, seconds=0.25, **QUIET)
            self.assertGreater(a["left"], 0)
            self.assertTrue(a["partial"])
            asked.clear()
            b = s.run(cfg, get, seconds=60, **QUIET)
        self.assertEqual((b["left"], len(b["pages"])), (0, 13))
        self.assertLess(sum("/p" in u for u in asked), 12)
        self.assertFalse((store.data_dir() / s.UNFINISHED).exists())

    def test_redirects(self):
        cfg = fresh()
        ok = getter({"/robots.txt": "", "/sitemap.xml": "<urlset><loc>http://x.test/</loc><loc>http://x.test/%E5%90%90%E5%8F%B8</loc><loc>http://x.test/old</loc></urlset>",
                     "/": page("小麥日常的手工麵包", LONG), "/%E5%90%90%E5%8F%B8": page("鮮奶吐司怎麼保存", LONG), "/new": page("搬到新網址的一頁", LONG)})
        r = s.run(cfg, lambda u, tries=2: (200, "http://x.test/吐司", ok(u)[2]) if "%E5" in u else (200, "http://x.test/new", ok("http://x.test/new")[2]) if u.endswith("/old") else ok(u), **QUIET)
        got = rules(r)
        self.assertIn(("REDIRECT", "/old"), got)  # 中文網址只是編碼不同，不算轉址
        self.assertEqual([x for x in got if x[0] == "REDIRECT"], [("REDIRECT", "/old")])
        self.assertIn("/new", {s.path_of(p["url"]) for p in r["pages"]})

    def test_links_and_https(self):
        cfg = fresh()
        site = {**BAKERY, "/": page("小麥日常的手工麵包", LONG + '<a href="/gone">舊活動</a>'), "/about": page("關於小麥日常這家店", LONG + '<a href="/gone">舊活動</a>')}
        r = s.run(cfg, getter(site), **QUIET)
        link = next(i for i in r["issues"] if i["rule"] == "HTTP" or i["rule"] == "LINK" and "/gone" in i["detail"]["zh-TW"])
        self.assertIn("404", link["detail"]["zh-TW"])
        self.assertEqual(s.https_state("http://x.test", lambda u: (200, u, "")), "both")
        self.assertEqual(s.https_state("http://x.test", lambda u: (0, u, "")), "none")
        self.assertEqual(s.https_state("https://x.test", lambda u: (200, "https://x.test/", "")), "ok")
        self.assertEqual(s.https_state("http://localhost:80", None), "ok")

    def test_years_of_a_person_or_branch_are_fine(self):
        def found(*texts):
            cfg = fresh(company="日安")
            return {i["rule"] for i in s.check([s.extract("http://x.test", f"http://x.test/{n}", 200, page(f"介紹第 {n} 頁", x), cfg) for n, x in enumerate(texts)], {}, cfg)}

        self.assertIn("CONFLICT", found("我們有 20 年的烘焙經驗。", "我們有 15 年的烘焙經驗。"))
        self.assertIn("CONFLICT", found("公司成立於 1998 年。", "民國 90 年成立。"))
        for texts in [("我們有 20 年的烘焙經驗。", "王醫師有 15 年的臨床經驗。"), ("公司成立於 1998 年。", "台中分公司成立於 2010 年。"), ("公司成立於 1998 年。", "民國 87 年成立。"), ("Founded in 1998.", "Our second factory was founded in 2010.")]:
            self.assertNotIn("CONFLICT", found(*texts), texts)

    def test_information_the_law_requires(self):
        """台灣法規要求寫的字號，整個網站都找不到才提醒；賣到國外的網站不用看台灣的規定。"""
        def lost(text, **kw):
            cfg = fresh(company="小島旅宿", **kw)
            pages = [s.extract("http://x.test", "http://x.test/", 200, page("小島旅宿的房間", text), cfg)]
            return [i["detail"]["zh-TW"] for i in s.check(pages, {}, cfg, {}) if i["rule"] == "MUST"]

        inn = "四間客房，訂房請打 03-955-1234，地址是宜蘭縣員山鄉溫泉路 12 號。早上十一點退房，下午三點入住，附早餐。"
        self.assertEqual(len(lost(inn, industries=["travel"])), 1)
        self.assertIn("登記證編號", lost(inn, industries=["travel"])[0])
        self.assertEqual(lost(inn + "合法民宿登記證編號：宜蘭縣民宿 1234 號。", industries=["travel"]), [])
        self.assertEqual(lost(inn, industries=["travel"], market="日本"), [])
        self.assertEqual(lost(inn), [])
        shop = "手作陶杯，加入購物車後下單，台中市西區出貨，宅配兩天到。小島陶藝工作室，統一編號 12345678。每個杯子大小略有不同，介意的話請先問我們。"
        self.assertEqual(len(lost(shop, type="shop")), 1)
        self.assertEqual(lost(shop + "收到商品 7 天內可以退貨。", type="shop"), [])
        self.assertEqual(len(lost(shop + "收到商品 7 天內可以退貨。", type="shop", industries=["food"])), 1)

    def test_warnings_in_the_footer_count(self):
        """警語和字號常放在頁尾，看每一頁時也要算進去。"""
        cfg = fresh(industries=["alcohol", "food"])
        foot = "<footer>禁止酒駕，飲酒過量有害健康。健康食品許可證 衛部健食字第A00123號</footer>"
        pages = [s.extract("http://x.test", "http://x.test/" + path, 200, page("宜蘭梅酒的介紹", "用宜蘭青梅浸泡一年的梅酒，有助於降低血脂。" + LONG + foot), cfg) for path in ("", "wine")]
        got = {(i["rule"], s.path_of(i["url"])) for i in s.check(pages, {}, cfg, {})}
        self.assertFalse({x for x in got if x[0] in ("MUST", "RISK")}, got)

    def test_list_for_the_web_team(self):
        """自己能改網站的人，清單只放對方要做的事，自己的在最後寫一行。"""
        def made(editor):
            cfg = fresh(company="小麥日常", editor=editor, type="local")
            return s.handoff(s.run(cfg, getter({"/": page("首頁", LONG), "/robots.txt": "", "/about": page("關於我們", LONG)}), log=lambda *_: None, delay=0), cfg)
        alone, together = made("自己"), made("網站公司")
        self.assertIn("我們會自己改：標題看不出這頁在講什麼", alone)
        self.assertNotIn(". 標題看不出這頁在講什麼", alone)
        self.assertTrue(". 標題看不出這頁在講什麼" in together and "我們會提供新的標題" in together and "我們會自己改" not in together)
        self.assertFalse(re.search("請請|請網站公司|照寫作流程", alone + together))
        self.assertEqual([s.edits_alone({"editor": x}) for x in ("自己", "me", "owner", "一起", "網站公司", "us and the agency", "")], [True, True, True, False, False, False, False])

    def test_contacts(self):
        cfg = fresh(type="local")
        text = "電話：(04) 2234-5678，地址：台中市北區學士路 91 號，營業時間 10:00–19:00。" + LONG
        ok = [s.extract("http://x.test", "http://x.test/contact", 200, page("聯絡日安麵包", text), cfg)]
        got = s.contacts(ok)
        self.assertTrue(got["phone"] and got["address"] and got["hours"], got)
        self.assertNotIn("CONTACT", {i["rule"] for i in s.check(ok, {}, cfg)})
        # 英文寫法，而且整段寫在一起
        text = "We are a small bakery on the corner, next to the park and the old post office, with room for ten people inside. 12 Rian Road, North District, Taichung. Open 10 a.m. to 6 p.m., closed Monday. Phone +886 4 2200 0000."
        got = s.contacts([s.extract("http://x.test", "http://x.test/visit", 200, page("Visit us", text), cfg)])
        self.assertEqual(list(got["hours"]), ["Open 10 a.m. to 6 p.m., closed Monday."])
        self.assertTrue(got["phone"] and got["address"], got)
        for hours in ("9am-5pm", "Mon to Fri 8:30 am – 5 pm", "11 AM until late", "Open 24 hours", "24 小時營業", "全年無休"):
            self.assertTrue(s.HOURS.search(hours), hours)
        for other in ("24 小時內回覆", "Bake at 350 for 20 minutes", "Order by 5 p.m."):
            self.assertFalse(s.HOURS.search(other), other)

    def test_platforms(self):
        for html, want in {'<link href="/wp-content/themes/x/a.css"><script src="/wp-content/plugins/woocommerce/a.js">': "WordPress+WooCommerce", '<img src="https://img.shoplineapp.com/a.jpg">': "SHOPLINE", '<script src="https://cdn.shopify.com/s/files/1/a.js">': "Shopify",
                           '<img src="https://static.wixstatic.com/a.png">': "Wix", "<p>我們也在 Shopify 開店</p>": ""}.items():
            self.assertEqual(platforms.detect(html), want)
        guide = (PACK / "core/platforms.md").read_text(encoding="utf-8")
        for name in ("SHOPLINE", "CYBERBIZ", "EasyStore", "91APP", "WACA", "Shopify", "WordPress", "Wix", "Squarespace", "Webflow"):
            self.assertRegex(guide, rf"(?m)^## .*{name}")

    def test_moved_addresses(self):
        cfg = fresh(company="小麥日常", brand=["小麥日常"])
        old = {"/": page("小麥日常｜手工麵包", LONG), "/product/1": page("鮮奶吐司｜小麥日常", LONG), "/product/2": page("原味貝果｜小麥日常", LONG), "/product/3": page("肉桂捲｜小麥日常", LONG), "/contact": page("怎麼聯絡我們｜小麥日常", LONG)}
        menu = "".join(f'<a href="{p}">{p}</a>' for p in old)
        s.run(cfg, getter({**old, "/": page("小麥日常｜手工麵包", LONG + menu)}), **QUIET)
        f = next((store.data_dir() / "history").glob("audit-*.json"))
        f.rename(f.with_name("audit-202601010900.json"))
        now = {"/": old["/"], "/contact": old["/contact"], "/menu/milk-toast": old["/product/1"], "/menu/cinnamon": page("肉桂捲（每日限量）｜小麥日常", LONG)}
        s.run(cfg, getter({**now, "/": page("小麥日常｜手工麵包", LONG + "".join(f'<a href="{p}">{p}</a>' for p in now))}), **QUIET)
        ok, to = getter(now), {"/product/1": "/menu/milk-toast", "/product/2": "/"}

        def get(url):
            p = to.get(s.path_of(url))
            return (200, "http://x.test" + p, now[p]) if p else ok(url)

        rows, left = moved.check(cfg, get=get)
        state = {s.path_of(x["url"]): x for x in rows}
        self.assertEqual({p: state[p]["state"] for p in old}, {"/": "same", "/contact": "same", "/product/1": "moved", "/product/2": "home", "/product/3": "gone"})
        self.assertEqual((left, state["/product/3"]["to"]), (0, "http://x.test/menu/cinnamon"))
        self.assertNotIn("to", state["/product/2"])
        f = moved.save(rows)
        self.assertTrue(f.read_bytes().startswith(b"\xef\xbb\xbf"))  # Excel 要靠這個認出中文
        self.assertIn("/product/3（狀態碼 404） → 建議：/menu/cinnamon", moved.markdown(rows, left, f))
        with self.assertRaises(SystemExit):
            moved.check(cfg, get=lambda u: (0, u, ""))

    def test_blocked(self):
        cfg = fresh()
        with self.assertRaises(s.Blocked):
            s.run(cfg, lambda u, tries=2: (403, u, ""), **QUIET)
        ok = getter(MAKER)
        r = s.run(cfg, lambda u, tries=2: (403, u, "") if u.endswith("/oem") else ok(u), **QUIET)
        self.assertEqual((r["refused"], r["partial"]), (1, True))
        self.assertNotIn(("HTTP", "/oem"), rules(r))

    def test_collected(self):
        cfg = fresh()
        files = {"http://x.test" + p: [200, b.replace("HOST", "x.test")] for p, b in MAKER.items()}
        f = Path(os.environ["SEO_DATA"]) / "seo-pages-x.test.json"
        f.write_text(json.dumps({"kind": "seo-pages", "site": "http://x.test", "date": "2026-01-01 10:00", "files": files}), encoding="utf-8")
        r = s.run(cfg, s.collected(cfg["sites"]), **QUIET)
        self.assertEqual({s.path_of(p["url"]) for p in r["pages"]}, {"/", "/products/valve", "/products/x-200", "/oem", "/app"})
        self.assertEqual(r["date"], "2026-01-01 10:00")

    def test_titles_that_say_nothing(self):
        brand = ["大安金屬", "Acme"]
        for title, kind in [("大安金屬工業股份有限公司", "brand"), ("Home | Acme Co., Ltd.", "brand"), ("服務項目", "section"), ("關於我們", "section"), ("Our Services", "section"), ("晨光 01", "series"), ("經典款 A", "series"), ("WB-300 | 大安金屬", "model"),
                            ("服務項目｜大安金屬", ""), ("不鏽鋼網籃 WB-300", ""), ("Acme brass valves", ""), ("植牙", ""), ("日安牙醫診所", "")]:
            self.assertEqual(s.is_bare(title, brand), kind, title)

    def test_company_name_from_titles(self):
        def name(**site):
            return s.own_name([s.extract("http://x.test", "http://x.test/" + k.strip("_"), 200, v) for k, v in site.items()])
        self.assertEqual(name(_=page("大安金屬工業股份有限公司", LONG), a=page("關於我們 | 大安金屬", LONG), b=page("WB-300 | 大安金屬", LONG)), "大安金屬")
        self.assertEqual(name(_=page("Home – Little Island Pottery", LONG), a=page("Mugs – Little Island Pottery", LONG)), "Little Island Pottery")
        self.assertEqual(name(_=page("巷口牛肉麵", LONG).replace("版權所有", "巷口牛肉麵 版權所有"), a=page("菜單", LONG)), "巷口牛肉麵")
        self.assertEqual(name(_=page("首頁", LONG, head='<script type="application/ld+json">{"@type":"Organization","name":"日安麵包"}</script>'), a=page("菜單", LONG)), "日安麵包")
        self.assertEqual(name(_=page("首頁", LONG), a=page("菜單", LONG), b=page("交通", LONG)), "")

    def test_one_page_website(self):
        home = page("清涼冷氣行", "<h2>服務項目</h2><p>安裝、清洗、維修。</p><h2>服務地區</h2><p>" + LONG + "</p>")
        cfg = fresh(company="清涼冷氣行", type="local")
        s.run(cfg, getter({"/": home, "/robots.txt": "", "/sitemap.xml": "<urlset><url><loc>http://x.test/</loc></url></urlset>"}), log=lambda *_: None, delay=0)
        for n in (1, 3, 7):
            got = site_profile.pick(n)
            self.assertIn("服務項目、服務地區", got)
            self.assertIn("http://x.test/", got)

    def test_denied_promise_is_not_a_promise(self):
        for text in ("我們不保證排名。", "能保證排名嗎？", "It does not guarantee rankings.", "Can it guarantee rankings?"):
            self.assertFalse([m for m, _ in c.check(text)["block"]], text)
        for text in ("我們保證排名。", "不滿意就退費，保證排名第一。", "We guarantee rankings.", "Not sure? We guarantee rankings."):
            self.assertTrue([m for m, _ in c.check(text)["block"]], text)

    def test_site_in_a_folder(self):
        self.assertEqual(s.base_of("https://me.github.io/shop/en/"), "https://me.github.io/shop")
        self.assertEqual(s.base_of("https://www.example.com/tw/about.html"), "https://www.example.com")
        self.assertEqual(s.base_of("https://example.com/tw/about.html", False), "https://example.com/tw")
        self.assertTrue(s.same_site("https://me.github.io/shop/a", "https://me.github.io/shop"))
        self.assertFalse(s.same_site("https://me.github.io/shopping", "https://me.github.io/shop"))
        cfg = fresh(sites=["http://x.test/shop"])
        site = {"/robots.txt": "", "/shop/sitemap.xml": "<urlset><loc>http://x.test/shop/</loc><loc>http://x.test/shop/a</loc><loc>http://x.test/other</loc></urlset>", "/shop/": page("小店", LONG), "/shop/a": page("吐司怎麼保存", LONG)}
        r = s.run(cfg, getter(site), **QUIET)
        self.assertEqual({(s.path_of(p["url"]), p["kind"]) for p in r["pages"]}, {("/shop/", "home"), ("/shop/a", "page")})

    def test_sampling_keeps_every_group(self):
        urls = ["http://x.test/"] + [f"http://x.test/blog/{i}" for i in range(500)] + [f"http://x.test/products/{i}" for i in range(20)] + ["http://x.test/about"]
        got = s.spread(urls, 60)
        self.assertEqual(len(got), 60)
        self.assertIn("http://x.test/about", got)
        self.assertEqual(sum("/products/" in u for u in got), 20)

    def test_profile(self):
        cfg = fresh(company="小麥日常", industries=["food"], page_types={"product": ["/menu/*"]})
        s.run(cfg, getter(BAKERY), **QUIET)
        f, new = site_profile.draft(cfg)
        self.assertTrue(new)
        self.assertIn("20 年", f.read_text(encoding="utf-8"))
        self.assertFalse(site_profile.draft(cfg)[1])
        for n in range(1, 11):
            self.assertTrue(site_profile.pick(n))
        self.assertIn("/menu/bagel", site_profile.pick(3))
        self.assertTrue(site_profile.voice().exists())


class Copy(unittest.TestCase):
    def test_risks(self):
        fresh(industries=["food", "furniture"], rules=[{"level": "擋下", "match": "手作", "why": "只有吐司是手作", "unless": "吐司"}])
        for bad in ["喝了可以降血糖", "這款面霜保證有效", "It relieves back pain.", "The chair is BIFMA certified.", "數量 [待確認：盒數]", "全部手作", "腰痛を軽減します。"]:
            self.assertTrue(c.check(bad)["block"], bad)
        for ok in ["吐司是手作的。", "This guide eliminates pain points for editors.", "冷藏可以放三天。"]:
            self.assertFalse(c.check(ok)["block"], ok)
        self.assertTrue(c.check("全台第一的麵包店")["fix"])

    def test_industry_wording(self):
        """每個行業常見的句子：b 要先處理、f 建議修改、o 沒問題。"""
        cases = """
food b 本產品可改善便祕、降血壓。|薑黃能護肝、養肝。|我們的健康食品沒有添加物。|幫助瘦身、促進代謝的代餐。|養生湯頭，改善手腳冰冷。|改善體質、解酒。|Our tea helps treat insomnia.
food f 全台第一的手工蛋捲。|通過 SGS 認證，安心食用。|選用有機小麥，每天現做。|FDA approved ingredients|標題：健康綜合堅果
food o 含有維生素 C，具抗氧化作用。|幫助消化、使排便順暢，調整體質、增強體力。|養顏美容、幫助入睡、促進新陳代謝、滋補強身。|退火、開胃、生津止渴。|看心情和胃口點餐。|把湯清血水兩次再熬。|本產品非藥品，不具治療疾病之效能。|本食品不能取代藥物治療。|衛部健食字第A00123號，有助於降低血脂。|用有機肥種植的小番茄。|有機會試試新口味。|2026 年 5 月送 SGS 檢驗，未檢出農藥。|Not intended to diagnose, treat, cure, or prevent any disease.
common b 五星評論送飲料一杯。|Get 10% off for a five-star review.
common f 留下 Google 評論即贈飲料。|The leading AC company in Texas.|The largest bakery in the country.|CE 認證產品|Eco-friendly packaging
common o 客人的評價很好，送貨也快。|The best way to store bread at home.|Our first shop opened in Tainan.|產品有 CE 標示。|市場第一線的觀察。
cosmetic b 換膚級精華，淡化疤痕。|促進膠原蛋白增生。|This cream heals eczema.
cosmetic f Dermatologist tested.
cosmetic o 溫和清潔、保濕，適合乾燥肌膚。|促進肌膚新陳代謝、淡化細紋、延緩肌膚老化。
medical b 全台唯一的療程。|完全根治。
medical f 無痛植牙，限時優惠。
medical o 最新消息：中秋節休診。|第一次看診請帶健保卡。|沒有任何治療能保證成功。|無痛分娩相關問題
device b 遠紅外線護膝，改善關節疼痛。
device o 醫療用口罩，衛部醫器製字第 001234 號。|衛部醫器廣字第 11012345 號，可舒緩痠痛。
beauty b 專治五十肩。|由資深治療師服務。
beauty o 放鬆筋骨，一次 60 分鐘。|本店為民俗調理，非醫療行為。
alcohol b 自家釀的梅酒，加入購物車|睡前一杯，養生助眠。
alcohol o 蛋捲禮盒，加入購物車
finance b 保證獲利，穩賺不賠。|Guaranteed returns with no risk.
finance o 我們不保證獲利。|No investment can offer guaranteed returns.
property b No kids, singles only.
property f 使用坪數 45 坪。
property o 權狀 32.5 坪，主建物 18.2 坪。
legal b 包過，保證勝訴。|保證拿到最高賠償！
legal o 律師不能保證勝訴。|必勝客加盟糾紛案例
education b 保證錄取。
education f 錄取率高達 98%。
education o 2026 年 32 人報考，21 人錄取。
pet b 改善皮膚病、預防腎病的主食罐。
pet o 維持皮毛良好狀態，幫助消化。
care f 全台最優質的長照機構。
home f 終身保固不漏水。|Lifetime warranty on every unit.
home o 保固兩年，不含結構裂縫。
"""
        for line in cases.strip().split("\n"):
            code, want, texts = line.split(" ", 2)
            fresh(industries=[] if code == "common" else [code])
            for text in texts.split("|"):
                got = c.check(text)
                self.assertEqual("b" if got["block"] else "f" if got["fix"] else "o", want, (code, text, got["block"], got["fix"]))
        self.assertEqual({x.split(" ")[0] for x in cases.strip().split("\n")} | {"travel", "furniture"}, set(store.core("claims.json")))

    def test_style(self):
        fresh()
        zh = c.check("在這個快速發展的時代，我們致力於打造優質的服務，不僅美味，更是堅持。")
        self.assertGreaterEqual(len(zh["style"]), 4)
        self.assertFalse(c.check("每天早上六點出爐，賣完就休息。")["style"])
        self.assertTrue(c.check("It ensures comfort, making it an ideal choice for everyone.")["style"])
        self.assertTrue(c.check("革新的なソリューションです。ぜひ試してみてください。")["style"])

    def test_compare(self):
        fresh()
        lost, added = c.compare("X-200 重 5 公斤，不含運費。", "X-200S 重 6 公斤。")
        for e in ("型號 X-200", "數字 5", "條件字 不"):
            self.assertIn(e, lost)
        self.assertIn("數字 6", added)
        self.assertEqual(c.compare(LONG, LONG), ([], []))

    def test_terms(self):
        fresh(ask_terms=[{"name": "老麵", "seen": ["酸種"], "ask": "你們叫老麵還是酸種？"}])
        self.assertEqual(c.check("用酸種發酵")["ask"][0][1], "老麵")
        store.write("progress.json", {"terms": {"老麵": {"zh": "老麵", "en": "", "ja": "", "avoid": ["酸種"], "source": "師傅", "date": "d"}}})
        self.assertIn("老麵", c.check("用酸種發酵")["ask"][0][2])
        self.assertEqual(c.check("用老麵發酵")["ask"], [])


class Reports(unittest.TestCase):
    def test_gsc(self):
        fresh(brand=["小麥日常", "Wheat Daily"], keywords=[{"page": "/menu/toast", "terms": ["鮮奶吐司"]}])
        f = Path(os.environ["SEO_DATA"]) / "x.zip"
        with zipfile.ZipFile(f, "w") as z:
            z.writestr("查詢.csv", "熱門查詢項目,點擊,曝光,點閱率,排名\n小麥日常,50,60,83%,1\nwheatdaily,5,9,55%,1\n台南 鮮奶吐司,2,300,0.6%,8.2\n".replace("熱門查詢項目", "查詢"))
        r = g.analyze(f)
        self.assertEqual((r["brand_clicks"], r["nonbrand_clicks"]), (55, 2))
        self.assertEqual(r["near"][0]["owner"], "/menu/toast")


    def test_gsc_excel_and_trend(self):
        """Search Console 匯出的 Excel：文字放在 sharedStrings，日期是數字。"""
        fresh(brand=["Wheat Daily"])
        f, last = Path(os.environ["SEO_DATA"]) / "x.xlsx", date(2026, 12, 20)
        words = ["Top queries", "Clicks", "Impressions", "CTR", "Position", "Date", "sourdough near me"]

        def sheet(rows):
            cell = lambda n, r_, v: f'<c r="{"ABCDE"[n]}{r_}"' + (f' t="s"><v>{words.index(v)}</v></c>' if isinstance(v, str) else f"><v>{v}</v></c>")
            return '<worksheet xmlns="x"><sheetData>' + "".join(f'<row r="{i}">' + "".join(cell(n, i, v) for n, v in enumerate(row)) + "</row>" for i, row in enumerate(rows, 1)) + "</sheetData></worksheet>"

        days = [[(last - timedelta(i) - date(1899, 12, 30)).days, 5 if i < 28 else 10, 100, 0.05, 9] for i in range(120)]
        with zipfile.ZipFile(f, "w") as z:
            z.writestr("xl/workbook.xml", "<workbook/>")
            z.writestr("xl/sharedStrings.xml", '<sst xmlns="x">' + "".join(f"<si><t>{w}</t></si>" for w in words) + "</sst>")
            z.writestr("xl/worksheets/sheet1.xml", sheet([["Date", "Clicks", "Impressions", "CTR", "Position"], *days]))
            z.writestr("xl/worksheets/sheet2.xml", sheet([["Top queries", "Clicks", "Impressions", "CTR", "Position"], ["sourdough near me", 3, 400, 0.0075, 8.5]]))
        r = g.analyze(f)
        self.assertEqual((r["near"][0]["name"], r["trend"]["to"], r["trend"]["now"], r["trend"]["before"]), ("sourdough near me", "2026-12-20", 140, 280))
        self.assertIn("-50%", g.markdown(r))

    def test_ai_search_report(self):
        """生成式 AI 成效報表沒有查詢字和排名，要另外處理，不能蓋掉一般的成效。"""
        fresh()
        f = Path(os.environ["SEO_DATA"]) / "ai.zip"
        with zipfile.ZipFile(f, "w") as z:
            z.writestr("網頁.csv", "熱門網頁,點擊,曝光,點閱率\nhttp://x.test/menu/toast,4,900,0.4%\n")
            z.writestr("日期.csv", "日期,點擊,曝光,點閱率\n2026-12-01,1,300,0.3%\n2026-12-02,3,500,0.6%\n")
        r = g.analyze(f)
        self.assertEqual((r["ai"], r["impressions"], r["clicks"], r["from"]), (True, 800, 4, "2026-12-01"))
        self.assertIn("/menu/toast", g.markdown(r))
        self.assertIsNone(store.read("latest-gsc.json", None))
        self.assertIn("800 次曝光", panel.build().read_text(encoding="utf-8"))

    def test_changes_are_followed_up(self):
        """改寫前存舊內容，上線後記下差別，到期後用兩段日期比較，而且不能蓋掉整站的成效。"""
        cfg = fresh()
        read = lambda html: s.extract("http://x.test", "http://x.test/menu/toast", 200, html, cfg, whole=True)
        old, new = read(BAKERY["/menu/toast"]), read(page("鮮奶吐司｜小麥日常", LONG + "可以冷凍兩週。"))
        f = changes.keep_old(old)
        self.assertIn("標題：A-12", f.read_text(encoding="utf-8"))
        self.assertEqual(changes.keep_old(old), f)
        self.assertNotEqual(changes.keep_old(new), f)  # 內容變了就另存，第一份仍是「改之前」
        before = changes.before(new, None)
        self.assertEqual((before["title"], before["file"]), ("A-12", f.name))
        self.assertTrue(changes.untouched(old, before))
        self.assertFalse(changes.untouched(new, before))
        one = changes.record("/menu/toast", "標題", p=new, old=before)
        self.assertEqual((one["before"]["title"], one["after"]["title"], changes.progress()["before"]), ("A-12", "鮮奶吐司｜小麥日常", {}))
        self.assertEqual(changes.windows({"date": "2026-11-23", "look": "2026-12-23"}), ["2026-11-24", "2026-12-21", "2026-10-26", "2026-11-22"])

        def export(rows, *filters):
            f = Path(os.environ["SEO_DATA"]) / "x.zip"
            with zipfile.ZipFile(f, "w") as z:
                z.writestr("篩選器.csv", "\n".join(["篩選器,值", "搜尋類型,網路", "日期,前 3 個月", *filters]))
                z.writestr("網頁.csv", rows)
            return g.analyze(f)

        single = "熱門網頁,點擊,曝光,點閱率,排名\nhttp://x.test/menu/toast,9,520,1.7%,7.9\n"
        self.assertIn("現在還太早", g.markdown(export(single)))
        data = store.read("progress.json", {})
        data["changes"][0].update(date=str(date.today() - timedelta(31)), look=str(date.today() - timedelta(1)))
        store.write("progress.json", data)
        self.assertIn("只有一段期間", g.markdown(export(single)))
        whole = store.read("latest-gsc.json", None)
        r = export("熱門網頁,過去 28 天 點擊,前 28 天 點擊,過去 28 天 曝光,前 28 天 曝光,過去 28 天 點閱率,前 28 天 點閱率,過去 28 天 排名,前 28 天 排名\nhttp://x.test/menu/toast,19,3,520,410,3.7%,0.7%,7.9,8.4\n", "網頁,+http://x.test/menu/toast")
        self.assertIn("點擊 3 → 19，曝光 410 → 520，點閱率 0.7% → 3.7%，平均排名 8.4 → 7.9", g.markdown(r))
        self.assertIn("只代表這一部分", g.markdown(r))
        self.assertEqual(store.read("latest-gsc.json", None), whole)
        store.write("latest-audit.json", {"date": "2026-12-24 10:00", "sites": cfg["sites"], "pages": [], "issues": []})
        html = panel.build().read_text(encoding="utf-8")
        for want in ("回來看改過的頁面：/menu/toast", "點擊 3 → 19", "Look again at /menu/toast"):
            self.assertTrue(want in html, want)
        self.assertEqual(changes.close("/menu/toast/", "留著")["result"], "留著")
        self.assertIsNone(changes.close("/menu/toast", "再一次"))
        self.assertFalse("回來看改過的頁面" in panel.build().read_text(encoding="utf-8"))

    def test_practice_data(self):
        for lang in i18n.LANGS:
            with i18n.using(lang):
                out = g.markdown(g.demo())
                self.assertEqual(bool(CHINESE.search(out)), lang == "zh-TW")
                self.assertIn("%", out)


CHINESE = re.compile(r"[\u3400-\u9fff]")


class Languages(unittest.TestCase):
    """兩種介面語言要一樣完整。"""

    def test_every_guide_has_both_languages(self):
        one_language = {"AGENTS.md", *(f"modules/humanize/{n}.md" for n in ("chinese", "english", "english-patterns", "japanese", "japanese-patterns"))}
        guides = [f for f in PACK.rglob("*.md") if not f.name.endswith(".en.md") and "work-folder" not in f.parts and f.relative_to(PACK).as_posix() not in one_language]
        self.assertGreater(len(guides), 30)
        for f in guides:
            en = f.with_name(f.stem + ".en.md")
            self.assertTrue(en.is_file(), en)
            a, b = (x.read_text(encoding="utf-8") for x in (f, en))
            self.assertEqual(len(re.findall(r"^## ", a, re.M)), len(re.findall(r"^## ", b, re.M)), f"{f.name} 的段落數不同")

    def test_every_named_file_and_section_exists(self):
        made = {n for group in (store.DOCS, store.FILES) for names in group.values() for n in names}  # 工作資料夾裡的檔案，用的時候才產生
        for f in PACK.rglob("*.md"):
            text = f.read_text(encoding="utf-8")
            where = lambda path: next((q for q in (PACK / path, f.parent / path) if q.is_file()), None)
            for path in re.findall(r"`((?:core|modules|sources|templates|licenses|tools|agents|work-folder)/[\w./-]+\.\w+|[\w-]+(?:\.en)?\.md)`", text):
                self.assertTrue(where(path) or path in made or path == "guide.md" or path == "guide.en.md", f"{f.name}: {path}")
            zh = [(path, name) for path, names in re.findall(r"`([\w./-]+\.md)` ?(?:的|の)(「[^」]+」(?:(?:、|和|或)「[^」]+」)*)", text) for name in re.findall(r"「([^」]+)」", names)]
            en = [(path, name) for names, path in re.findall(r"((?:“[^”\n]{3,80}”(?:, | and | or ))*“[^”\n]{3,80}”) in `([\w./-]+\.md)`", text) for name in re.findall(r"“([^”]+)”", names)]
            for path, name in zh + en:
                if to := where(path):
                    self.assertIn(name.strip(",."), re.sub(r"[`*]", "", to.read_text(encoding="utf-8")), f"{f.name} 提到 {path} 的「{name}」")

    def test_every_text_has_both_languages(self):
        for code, (_, *texts, who, _) in s.RULES.items():
            for zh, en in texts:
                self.assertTrue(CHINESE.search(zh) and not CHINESE.search(en), code)
            self.assertIn(who, s.WHO)
        for x in store.core("lessons.json"):
            self.assertFalse(any(CHINESE.search(v) for v in x["en"].values()))
        for k_, v in store.core("claims.json").items():
            for rule in v["rules"]:
                re.compile(rule["match"])
                self.assertTrue(rule["why"] and rule["why_en"], k_)
                self.assertIn(rule["level"], ("block", "fix"))
            for need in v.get("needs", []):
                re.compile(need["match"] + need.get("when", ""))
                self.assertTrue(all(need[x] for x in ("what", "what_en", "law", "law_en")), k_)

    def test_every_industry_is_explained(self):
        table, table_en, text, text_en = ((PACK / "core" / f).read_text(encoding="utf-8") for f in ("claims.md", "claims.en.md", "industries.md", "industries.en.md"))
        codes = {k_: v for k_, v in store.core("claims.json").items() if k_ != "common"}
        for k_, v in codes.items():
            self.assertIn(f"| `{k_}` | {v['name']} |", table)
            self.assertIn(f"| `{k_}` | {v['name_en']} |", table_en)
            self.assertIn(f"## {v['name']}（`{k_}`）", text)
            self.assertIn(f"## {v['name_en']} (`{k_}`)", text_en)
        self.assertEqual(len(re.findall(r"^\| `\w+` \|", table, re.M)), len(codes))

    def test_language_codes(self):
        for given, want in {"en": "en-US", "en_GB": "en-US", "ja": "en-US", "zh-Hant": "zh-TW", "": ""}.items():
            self.assertEqual(i18n.normal(given), want)

    def test_english_wording_check(self):
        fresh(industries=["food", "finance"])
        with i18n.using("en-US"):
            out = c.markdown(c.check("Our bread cures everything. A risk-free plan. It ensures comfort. [To confirm: year]\n\nWe opened in 2010."))
        self.assertFalse(CHINESE.search(out), out)
        for want in ("Not ready to publish: 3 to fix first", "cures", "risk-free", "To confirm"):
            self.assertIn(want, out)


def installed(*args):
    """裝到暫存的家目錄，傳回（家目錄、工作資料夾、執行指令的函式）。"""
    home, work = Path(tempfile.mkdtemp()), Path(tempfile.mkdtemp()) / "SEO-GEO"
    env = {k_: v for k_, v in os.environ.items() if k_ != "SEO_DATA"}
    env.update(PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1", HOME=str(home), USERPROFILE=str(home))

    def run(*a, cwd=work.parent):
        return subprocess.run([sys.executable, *map(str, a)], cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8")

    return home, work, run


def serve(pages):
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            body = pages.get(self.path)
            self.send_response(200 if body else 404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write((body or "").encode())

        def log_message(self, *_):
            pass

    srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_port}"


class OldPython(unittest.TestCase):
    def test_quotes_inside_f_strings(self):
        """Python 3.9 到 3.11 的 f 字串裡面，不能再用同一種引號或反斜線；3.12 以後不會報錯，所以在這裡先抓。"""
        self.assertEqual(nested_quotes("f'{a[\"b\"]}' + f\"{x('c')}\""), [])
        if sys.version_info >= (3, 12):
            self.assertTrue(nested_quotes("f'{a}{' b' if c else ''}'"))
        for f in [*(PACK / "tools").glob("*.py"), PACK / "install.py", *(BASE / "scripts").glob("*.py")]:
            self.assertEqual(nested_quotes(f.read_text(encoding="utf-8")), [], f.name)


def nested_quotes(code):
    bad, outer = [], []
    for tok in tokenize.generate_tokens(io.StringIO(code).readline):
        kind = tokenize.tok_name[tok.type]
        if kind == "FSTRING_END":
            outer.pop()
        elif kind in ("STRING", "FSTRING_START") and outer and ("\\" in tok.string or any(q in tok.string for q in outer)):
            bad.append((tok.start[0], tok.string))
        if kind == "FSTRING_START":
            outer.append(tok.string.lstrip("rRfF"))
    return bad


class EndToEnd(unittest.TestCase):
    """真的執行安裝和指令，網站用本機的假伺服器。"""

    def test_english_interface(self):
        text = "We bake sourdough every morning at six. Our starter is eight years old. " * 6
        pages = {"/": page("Good Day Bread", text, "Sourdough baked daily.", "Bread", '<meta property="og:site_name" content="Good Day Bread">', lang="en").replace("首頁", "Home").replace("關於我們", "About").replace("吐司", "Toast").replace("貝果", "Bagel").replace("型錄", "Catalogue"),
                 "/about": "<html lang=en><title>About</title><p>" + text + " Founded in 2010. Since 2012 we have won awards.</p></html>", "/menu/toast": "<html lang=en><title>X-200</title><h1>Toast</h1><p>Milk toast cures hunger every day, and it is soft and sweet too.</p></html>",
                 "/menu/bagel": "<html lang=en><title>X-200</title><h1>Bagel</h1></html>"}
        srv, url = serve(pages)
        home, work, run = installed()
        r = run(PACK / "install.py", "--home", home, "--work", work, "--force", "--lang", "en-US")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertFalse(CHINESE.search(r.stdout), r.stdout)
        self.assertTrue((work / "how-to-use.md").is_file())
        tool = home / ".agents/skills/seo-geo-coach/tools/seo.py"
        outputs = [run(tool, "--help", cwd=work).stdout, run(tool, "audit", cwd=work).stderr]
        r = run(tool, "setup", url, "--type", "local", "--industry", "food", "--page-type", "product=/menu/*", cwd=work)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        outputs.append(r.stdout)
        site = next(d for d in work.iterdir() if (d / "seo-data").is_dir())
        (site / "drafts/a.txt").write_text("We bake at six.", encoding="utf-8")
        (site / "drafts/b.txt").write_text("Bread that cures colds, the leading X-9 choice.", encoding="utf-8")
        (site / "gsc.csv").write_text("Top queries,Clicks,Impressions,CTR,Position\nsourdough bakery,2,300,0.6%,8.2\n", encoding="utf-8")
        for args in [["rule", "handmade", "--why", "only toast"], ["keyword", "/menu/toast", "milk toast"], ["question", "1", "Where is a good bakery?"], ["page", "/menu/toast"], ["brief", "/about"], *(["pick", str(n)] for n in range(1, 11)),
                     ["check", "drafts/b.txt", "--before", "drafts/a.txt"], ["voice"], ["term", "starter", "--ask", "What do you call it?"], ["term", "starter", "--en", "starter", "--source", "the baker"], ["fact", "Founded", "2010", "--source", "the owner"],
                     ["gsc", "gsc.csv"], ["gsc", "--demo"], ["ai", "--tool", "Gemini", "--question", "1", "--mentioned", "no"], ["lesson", "1", "--state", "2", "--evidence", "named three things"], ["handoff"], ["audit"], ["change"], ["change", "/menu/bagel", "--what", "title"], ["change", "/menu/bagel", "--what", "photos", "--anyway"], ["change", "Google Business Profile", "--what", "category"], ["change", "/gone", "--what", "x"], ["change", "/about"], ["status"], ["change", "/menu/bagel", "--result", "kept it"], ["links", "/menu/toast"], ["moved"],
                     ["page", "https://example.com/"], ["rule", "(", "--why", "x"]]:
            r = run(tool, *args, cwd=site)
            self.assertNotIn("Traceback", r.stderr, args)
            outputs += [r.stdout, r.stderr]
        for f in ("audit-report.md", "company-facts.md", "stock-phrases.md", "issues-for-web-team.md", "search-report.md", "old-addresses.csv"):
            outputs.append((site / "seo-data" / f).read_text(encoding="utf-8"))
        for out in outputs:
            self.assertFalse(CHINESE.search(out), out)
        html = (site / "seo-data/dashboard.html").read_text(encoding="utf-8")
        self.assertIn('<html lang="en-US">', html)
        zh, en = re.search(r'<main lang="zh-TW".*? hidden>(.*?)</main>.*<main lang="en-US"[^>]*>(.*?)</main>', html, re.S).groups()
        self.assertFalse(CHINESE.search(en), en)
        for a, b in (("下一步", "Next step"), ("一起做過", "Done together"), ("頁面幾乎沒有內文", "Page has almost no text")):
            self.assertIn(a, zh)
            self.assertIn(b, en)
        self.assertEqual({x.name for x in site.iterdir()} & {"收集頁面.html", "稿件"}, set())

        # 換成中文再換回來，資料要留著，檔名要跟著換
        r = run(tool, "ui", "zh-TW", cwd=site)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertTrue((site / "稿件/a.txt").is_file() and (site / "seo-data/面板.html").is_file() and (work / "使用說明.md").is_file())
        self.assertFalse((site / "drafts").exists() or (site / "seo-data/dashboard.html").exists())
        self.assertIn("# Good Day Bread 全站檢查", (site / "seo-data/檢查報告.md").read_text(encoding="utf-8"))
        self.assertIn("第 6 課", run(tool, "pick", "6", cwd=site).stdout)
        run(tool, "ui", "en-US", cwd=site)
        self.assertTrue((site / "drafts/a.txt").is_file())
        self.assertIn("named three things", (site / "seo-data/dashboard.html").read_text(encoding="utf-8"))
        srv.shutdown()

    def test_install_setup_and_commands(self):
        home, work, run = installed()
        for _ in range(2):  # 第二次是更新
            r = run(PACK / "install.py", "--home", home, "--work", work, "--claude", "--force")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("先問使用者的網站網址", r.stdout)
        self.assertTrue((home / ".claude/skills/seo-geo-coach/SKILL.md").is_file())
        self.assertTrue((work / "舊版備份").is_dir())
        self.assertFalse((home / ".agents/skills/seo-geo-coach/tests").exists())
        tool = home / ".agents/skills/seo-geo-coach/tools/seo.py"
        self.assertIn("還沒有設定網站", run(tool, "audit", cwd=work).stderr)

        srv, url = serve(BAKERY)
        r = run(tool, "setup", url, "--company", "小麥日常", "--type", "local", "--goal", "預約", "--editor", "自己", "--industry", "food", "--page-type", "product=/menu/*", cwd=work)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        site = next(d for d in work.iterdir() if (d / "seo-data").is_dir())
        for f in ("seo-data/公司資料.md", "seo-data/檢查報告.md", "seo-data/面板.html", "seo-data/常見空話.md", "收集頁面.html", "稿件"):
            self.assertTrue((site / f).exists(), f)
        (site / "稿件/a.txt").write_text("吐司每天出爐，賣完為止。", encoding="utf-8")
        (site / "稿件/b.txt").write_text("吃了可以降血糖。", encoding="utf-8")
        for code, args in [(0, ["rule", "手作", "--why", "只有吐司"]), (0, ["rule", r"共\s*(\d+)\s*家店", "--number", "店數"]), (0, ["keyword", "/menu/toast", "鮮奶吐司, 台南 吐司"]), (0, ["question", "1", "台南哪裡有推薦的麵包店？"]),
                           (0, ["page", "/about"]), (0, ["brief", url + "/menu/toast"]), (0, ["pick", "2"]), (0, ["check", "稿件/a.txt"]), (1, ["check", "稿件/b.txt", "--before", "稿件/a.txt"]), (0, ["voice"]),
                           (0, ["term", "老麵", "--seen", "酸種", "--ask", "怎麼叫？"]), (0, ["term", "老麵", "--zh", "老麵", "--source", "師傅"]), (0, ["fact", "成立", "2010", "--source", "老闆"]),
                           (0, ["ai", "--tool", "Gemini", "--question", "1", "--mentioned", "no"]), (0, ["lesson", "1", "--state", "2", "--evidence", "說出三件事"]), (0, ["handoff"]), (0, ["panel"]), (0, ["audit", "--wait"]), (0, ["status"]), (0, ["links", "/menu/toast"]), (0, ["moved"]), (0, ["gsc", "--demo"]), (1, ["gsc"]),
                           (0, ["change"]), (1, ["change", "/menu/toast", "--what", "標題"]), (0, ["change", "/menu/toast", "--what", "照片", "--anyway"]), (0, ["change", "Google 商家檔案", "--what", "類別", "--look", "14"]), (1, ["change", "/gone", "--what", "x"]), (1, ["change", "/about"]), (0, ["change", "google 商家檔案", "--result", "來電變多"]), (1, ["change", "/about", "--result", "x"]),
                           (1, ["page", "https://example.com/"]), (1, ["rule", "(", "--why", "x"])]:
            r = run(tool, *args, cwd=site / "稿件" if args[0] == "voice" else site)
            self.assertEqual(r.returncode, code, f"{args}\n{r.stdout}\n{r.stderr}")
        html = (site / "seo-data/面板.html").read_text(encoding="utf-8")
        for t in ("小麥日常 SEO 進度", "說出三件事", "成立", "老麵", "修好 <b>0</b>"):
            self.assertIn(t, html)
        self.assertIn("鮮奶吐司", run(tool, "brief", "/menu/toast", cwd=site).stdout)
        out = run(tool, "status", cwd=site).stdout
        for want in ("一起做過", "說出三件事", "接下來：第 1 課", "改過的頁面", "/menu/toast（"):
            self.assertIn(want, out)

        # 已經有網站時再安裝一次是更新：資料留著，不要重新問網址
        before = (site / "seo-data/progress.json").read_bytes()
        r = run(PACK / "install.py", "--home", home, "--work", work, "--claude", "--force")
        self.assertIn(f"原有的網站：{site.name}", r.stdout)
        self.assertNotIn("先問使用者", r.stdout)
        self.assertEqual((site / "seo-data/progress.json").read_bytes(), before)
        self.assertRegex(run(tool, "--version").stdout, r"^\d{4}-\d\d-\d\d$")

        # 工作資料夾裡有第二個網站時，要能指定用哪一個
        self.assertEqual(run(tool, "setup", "--no-site", "--company", "日安麵包", cwd=work).returncode, 0)
        self.assertNotEqual(run(tool, "status", cwd=work).returncode, 0)
        self.assertIn("# 日安麵包", run(tool, "--site", "日安麵包", "status", cwd=work).stdout)
        srv.shutdown()

    def test_everyday_mistakes(self):
        """稿子的格式、打錯的檔名、忘了先存舊稿：說清楚怎麼做，不要丟出程式錯誤。"""
        home, work, run = installed()
        self.assertEqual(run(PACK / "install.py", "--home", home, "--work", work, "--force").returncode, 0)
        tool = home / ".agents/skills/seo-geo-coach/tools/seo.py"
        site = dict(BAKERY, **{"/menu/bagel": page("貝果", "全台第一的貝果，可以改善失眠，還能降血壓。" + LONG)})
        srv, url = serve(site)
        r = run(tool, "setup", url, "--industry", "food", cwd=work)
        self.assertIn("公司名稱：小麥日常（從網頁標題看到的", r.stdout)
        folder = next(d for d in work.iterdir() if (d / "seo-data").is_dir())
        looked = run(tool, "page", "/menu/bagel", cwd=folder).stdout
        self.assertTrue(all(x in looked for x in ("改善失眠", "降血壓", "全台第一")) and "。。" not in looked, looked)
        draft = folder / "新稿.txt"
        draft.write_bytes("貝果每天早上六點出爐，一個 45 元。".encode("cp950"))
        r = run(tool, "check", draft, "--before", "/menu/bagel", cwd=folder)
        self.assertTrue(r.returncode == 1 and "先執行 brief" in r.stderr and "Traceback" not in r.stderr, r.stderr)
        run(tool, "brief", "/menu/bagel", cwd=folder)
        r = run(tool, "check", draft, "--before", "/menu/bagel", cwd=folder)
        self.assertTrue(r.returncode == 0 and "45" in r.stdout, r.stdout + r.stderr)
        with zipfile.ZipFile(folder / "新稿.docx", "w") as z:
            z.writestr("word/document.xml", "<w:document><w:p><w:t>貝果 &amp; 吐司</w:t></w:p><w:p><w:t>可以改善失眠</w:t></w:p></w:document>")
        self.assertIn("改善失眠", run(tool, "check", folder / "新稿.docx", cwd=folder).stdout)
        self.assertIn("找不到檔案", run(tool, "check", folder / "沒有這個.txt", cwd=folder).stderr)
        for args, said in [(("fact", "電話", "02-1234-5678", "--source", "老闆"), "已記下：電話：02-1234-5678（老闆）"), (("lesson", "1", "--state", "2", "--evidence", "改了一頁"), "讓使用者自己做"),
                           (("question", "1", "台南哪裡買貝果"), "已更新"), (("ai", "--tool", "ChatGPT", "--question", "1", "--mentioned", "no"), "沒有提到公司。這一題共記了 1 次"), (("term", "貝果", "--zh", "貝果", "--source", "老闆"), "已記下「貝果」的寫法：貝果（老闆）")]:
            self.assertIn(said, run(tool, *args, cwd=folder).stdout)
        srv.shutdown()

    def test_start_without_a_website(self):
        """還沒有網站也能開始，網站上線後接著用同一個資料夾。"""
        home, work, run = installed()
        self.assertEqual(run(PACK / "install.py", "--home", home, "--work", work, "--force").returncode, 0)
        tool = home / ".agents/skills/seo-geo-coach/tools/seo.py"
        self.assertEqual(run(tool, "setup", cwd=work).returncode, 1)
        r = run(tool, "setup", "--no-site", "--company", "日安麵包", "--type", "local", "--goal", "來店", cwd=work)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        site = work / "日安麵包"
        self.assertTrue((site / "seo-data/公司資料.md").is_file() and (site / "稿件").is_dir())
        self.assertFalse((site / "收集頁面.html").exists())
        self.assertEqual(run(tool, "lesson", "1", "--state", "3", "--evidence", "說得出三件事", cwd=site).returncode, 0)
        r = run(tool, "audit", cwd=site)
        self.assertEqual((r.returncode, "Traceback" in r.stderr), (1, False))
        self.assertIn("第一頁要寫什麼", run(tool, "pick", "1", cwd=site).stdout)
        self.assertIn("還沒有網站", run(tool, "handoff", cwd=site).stderr)
        srv, url = serve(BAKERY)
        r = run(tool, "setup", url, cwd=work)
        self.assertTrue(r.returncode == 1 and "--folder 日安麵包" in r.stderr, r.stdout + r.stderr)
        r = run(tool, "setup", url, cwd=site)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual([d.name for d in work.iterdir() if (d / "seo-data").is_dir()], ["日安麵包"])
        self.assertTrue((site / "收集頁面.html").is_file())
        self.assertIn("說得出三件事", run(tool, "status", cwd=site).stdout)
        srv.shutdown()

    def test_broken_and_wrong_files(self):
        """檔案同步到一半、給錯檔案時，要說清楚是哪一個檔案、下一步做什麼，不能噴出程式錯誤。"""
        home, work, run = installed()
        self.assertEqual(run(PACK / "install.py", "--home", home, "--work", work, "--force").returncode, 0)
        tool = home / ".agents/skills/seo-geo-coach/tools/seo.py"
        self.assertEqual(run(tool, "setup", "--no-site", "--company", "日安麵包", cwd=work).returncode, 0)
        site = work / "日安麵包"
        run(tool, "lesson", "1", "--state", "3", "--evidence", "說得出三件事", cwd=site)
        for broken in ("progress.json", "site.json"):
            (site / "seo-data" / broken).write_text('{"lessons": {', encoding="utf-8")
            r = run(tool, "status", cwd=site)
            self.assertTrue(broken in r.stderr and "說得出三件事" in r.stdout and "日安麵包" in r.stdout, r.stdout + r.stderr)
        (site / "seo-data/progress.json").write_text("", encoding="utf-8")
        (site / "seo-data/progress.json.bak").unlink()
        r = run(tool, "status", cwd=site)
        self.assertTrue(r.returncode == 0 and "progress.json.broken" in r.stderr, r.stdout + r.stderr)
        for name, raw in (("月報.pdf", b"%PDF-1.7"), ("圖.png", b"\x89PNG\0\0"), ("空的.md", b""), ("壞的.zip", b"PK\x03\x04x"), ("ga.csv", b"a,b\n1,2\n")):
            (site / name).write_bytes(raw)
        for command, said in ((("check", "月報.pdf"), "讀不到"), (("check", "圖.png"), "讀不到"), (("check", "空的.md"), "是空的"), (("check", "沒有.md"), "找不到檔案"), (("gsc", "壞的.zip"), "打不開"),
                              (("gsc", "沒有.csv"), "找不到檔案"), (("gsc", "ga.csv"), "找不到查詢"), (("moved", "--from", "沒有.csv"), "找不到檔案")):
            r = run(tool, *command, cwd=site)
            self.assertTrue(r.returncode == 1 and said in r.stderr and "Traceback" not in r.stderr, f"{command} {r.stdout}{r.stderr}")
        (site / "匯出").mkdir()
        for name, rows in (("查詢.csv", "熱門查詢,點擊,曝光,點閱率,排名\n麵包 台中,10,200,5%,6.1\n"), ("網頁.csv", "熱門網頁,點擊,曝光,點閱率,排名\nhttps://bakery.example/,40,900,4%,5\n")):
            (site / "匯出" / name).write_bytes(rows.encode("cp950"))
        self.assertIn("麵包 台中", run(tool, "gsc", "匯出", cwd=site).stdout)

    def test_addresses_that_are_not_a_website(self):
        """給粉絲專頁、賣場或店名時要先擋下來，不能跑去檢查整個 Facebook。"""
        home, work, run = installed()
        self.assertEqual(run(PACK / "install.py", "--home", home, "--work", work, "--force").returncode, 0)
        tool = home / ".agents/skills/seo-geo-coach/tools/seo.py"
        for given, said in (("https://www.facebook.com/goodday", "社群帳號"), ("shopee.tw/goodday", "賣場"), ("https://maps.app.goo.gl/abc", "地圖"), ("日安麵包", "不是網址")):
            r = run(tool, "setup", given, cwd=work)
            self.assertEqual(r.returncode, 1, given)
            self.assertTrue(said in r.stderr and "--no-site" in r.stderr, r.stderr)
        self.assertFalse([d for d in work.iterdir() if (d / "seo-data").is_dir()])
        for host in ("goodday.en.alibaba.com", "www.google.com.tw", "m.facebook.com", "tw.shop.com", "24h.pchome.com.tw"):
            self.assertEqual(bool(platforms.borrowed(host)), host != "tw.shop.com", host)
        for host in ("bakery.example", "sites.google.com", "goodday.pixnet.net", "myshop.shoplineapp.com", "max.com", "facebook.com.bakery.example", "127.0.0.1:8000"):
            self.assertFalse(platforms.borrowed(host), host)

    def test_double_click_files(self):
        """雙擊用的小程式要真的能執行；路徑有空格和中文也一樣。"""
        home, work, run = installed()
        self.assertEqual(run(PACK / "install.py", "--home", home, "--work", work, "--force").returncode, 0)
        srv, url = serve(BAKERY)
        tool = home / ".agents/skills/seo-geo-coach/tools/seo.py"
        self.assertEqual(run(tool, "setup", url, "--folder", "我的 麵包店", cwd=work).returncode, 0)
        site = next(d for d in work.iterdir() if (d / "seo-data").is_dir())
        (site / "seo-data/面板.html").unlink()
        f = next(site.glob("2-更新面板.*"))
        env = {**os.environ, "SEO_QUIET": "1", "HOME": str(home), "USERPROFILE": str(home)}
        r = subprocess.run(["cmd", "/c", str(f)] if os.name == "nt" else [str(f)], cwd=home, env=env, capture_output=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertTrue((site / "seo-data/面板.html").is_file())
        srv.shutdown()


if __name__ == "__main__":
    unittest.main()
