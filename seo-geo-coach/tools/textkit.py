"""共用工具：HTML 解析、中日文字數、robots.txt 判讀。只用 Python 內建套件。"""
import json
import re
from html.parser import HTMLParser

CJK = re.compile(r"[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
KANA = re.compile(r"[\u3040-\u30ff]")
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’./%-]*")
VOID = {"area", "base", "br", "col", "embed", "frame", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
BLOCK = {"p", "div", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "br", "section", "article", "td", "th", "ul", "ol", "table", "dl", "dt", "dd", "header", "footer", "main", "nav", "aside", "form", "figure", "figcaption", "blockquote", "details", "summary", "option"}
# 只會出現在 <head> 的標籤。看到別的標籤，就代表內文已經開始（很多網站沒有寫 </head>）
HEAD = {"html", "head", "title", "meta", "link", "base", "script", "style", "noscript", "noframes", "template"}
# 每頁都一樣的區塊，和不會顯示成內容的區塊
FRAME = {"nav", "footer", "aside", "select", "button", "textarea"}
ROLES = {"navigation", "contentinfo", "search", "menu", "menubar", "dialog", "alertdialog"}
HIDDEN = {"script", "style", "noscript", "template", "svg", "title"}
# 網頁沒寫完整時，這些結尾標籤不會關到表格外面；這些標籤遇到同類會自己結束
WALLS = {"table", "td", "th", "caption", "template", "object"}
TABLE = {"table", "caption", "thead", "tbody", "tfoot", "tr", "td", "th"}
AUTO = {"p", "li", "option", "dt", "dd", "tr", "td", "th"}
INLINE = {"a", "abbr", "b", "bdi", "bdo", "big", "cite", "code", "del", "em", "font", "i", "ins", "kbd", "label", "mark", "q", "s", "samp", "small", "span", "strike", "strong", "sub", "sup", "time", "tt", "u", "var"}
# 用程式產生畫面的網站，原始碼裡通常只有這種空的容器
ROOTS = {"root", "app", "__next", "__nuxt", "___gatsby", "app-root", "react-root", "main-app", "q-app"}
NEEDS_JS = re.compile(r"(?:enable|requires?|turn on|need)[^.]{0,30}javascript|javascript[^.]{0,40}(?:enable|required|disabled)|(?:啟用|開啟|启用|支援)[^。]{0,12}JavaScript|JavaScript[^。]{0,16}(?:啟用|開啟|启用|有効|必須|必要)", re.I)


def squash(s):
    return re.sub(r"\s+", " ", s or "").strip()


def count_words(text):
    """英文算單字，中日文算字元。只用空格切會把整段中文當成一個字。"""
    text = text or ""
    return len(CJK.findall(text)) + len(WORD.findall(CJK.sub(" ", text)))


def width(text):
    """顯示寬度：中日文字算 2，其他算 1。搜尋結果是看寬度截斷。"""
    return sum(2 if CJK.match(c) or "\uff00" <= c <= "\uffef" else 1 for c in text)


# 「不能治療疾病」「not intended to treat or cure」是在說明限制，不是在宣稱
NOT_ZH = re.compile(r"(?:不(?:是|得|能|可|會|具|宜|敢|代表|等於|宣稱|提供)?|無法|沒有(?:人能)?|沒人能|並非|並無|非|無|未|勿|禁止|避免)(?:任何|用於|用來|作為|宣稱|具有|醫療|診斷|取代|代替|替代|藥物|治療|療程|手術|說是|[以有供說人、或的能])*$")
NOT_EN = {"not", "never", "cannot", "can't", "won't", "doesn't", "don't", "isn't", "aren't", "no", "nor", "nobody", "without"}
LINKS_EN = set("intended meant to a an any be used for claim claims offer offers make makes give promise provide that we it one can diagnose treat cure prevent mitigate or and medical".split())


def denied(text, m):
    """這個字前面有否定，或是在問「能保證嗎？」。"""
    before = re.split(r"[。！？!?.；;\n]", text[max(0, m.start() - 120):m.start()])[-1]
    if NOT_ZH.search(before):
        return True
    if re.search(r"\bno \w+ (?:can|could|will|would)\b[a-z ]*$", before, re.I):
        return True
    words = re.findall(r"[a-z']+", before.lower().replace("’", "'"))
    while words and words[-1] in LINKS_EN:
        words.pop()
    if words and words[-1] in NOT_EN and not CJK.search(before[-8:]):
        return True
    return bool(re.match(r"保證|guarantee", m.group(0), re.I)) and re.match(r"[^。！？!?.\n]*(.?)", text[m.end():])[1] in ("？", "?")


def risky(text, red, frame=""):
    """踩到紅線的地方：（比對結果、規則）。frame 是每頁都有的頁首頁尾，警語和字號常放在那裡。"""
    for r in red:
        if r.get("when") and not re.search(r["when"], text, re.I) or r.get("unless") and re.search(r["unless"], text + "\n" + frame, re.I):
            continue
        for m in re.finditer(r["match"], text, re.I):
            if not denied(text, m):
                yield m, r


def language(declared, text):
    """用內文判斷語言；模板常把中文網站標成 en。"""
    sample = text[:4000]
    cjk, words = len(CJK.findall(sample)), len(WORD.findall(CJK.sub(" ", sample)))
    if len(KANA.findall(sample)) > 20 and len(KANA.findall(sample)) > cjk * 0.1:
        return "ja"
    if cjk > 30 and cjk > words * 0.5:
        return "zh"
    if words > 20:
        d = (declared or "")[:2].lower()
        return d if d and d not in ("zh", "ja") else "en"
    return (declared or "")[:2].lower()


class Page(HTMLParser):
    """讀一頁 HTML。真實網頁常常少寫或寫錯標籤，所以照瀏覽器的規則容錯。"""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = self.title = self.description = self.canonical = self.robots = self.generator = ""
        self.hreflang, self.h1, self.jsonld, self.links, self.images, self.og, self.outline = {}, [], [], [], [], {}, []
        self.viewport, self.root, self.scripts, self.noscript, self.late, self.fields, self.owner = False, False, 0, "", set(), 0, ""
        self._stack, self._open, self._head = [], {}, True
        self._title = self._ld = self._heading = None
        self._main, self._body, self._side, self._frame = [], [], [], []

    def _in(self, *names):
        return any(self._open.get(n) for n in names)

    def _pop(self):
        for n in self._stack.pop():
            self._open[n] -= 1

    def _framed(self):
        """選單、頁首、頁尾這類每頁都一樣的區塊。"""
        return self._in("frame") or self._in("header") and not self._in("main", "article")

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag not in HEAD and not self._in("template", "noscript"):
            self._head = False
        if tag == "html":
            self.lang = self.lang or a.get("lang", "")
        elif self._in("template", "noscript"):
            pass
        elif tag == "meta":
            self._meta(a)
        elif tag == "link":
            rel = a.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canonical = self.canonical or a.get("href", "").strip()
                self._place("canonical")
            if "alternate" in rel and a.get("hreflang"):
                self.hreflang[a["hreflang"].lower()] = a.get("href", "").strip()
                self._place("hreflang")
        elif tag == "title" and not self.title and not self._in("svg"):
            self._title = []
        elif tag in ("h1", "h2", "h3"):
            self._heading = (tag, [])
        elif tag == "script":
            if "ld+json" in a.get("type", ""):
                self._ld = []
            else:
                self.scripts += 1
        elif tag in ("a", "area") and a.get("href") or tag == "frame" and a.get("src"):
            self.links.append(((a.get("href") or a["src"]).strip(), not self._framed()))
        elif tag == "textarea" or tag == "input" and a.get("type", "text").lower() in ("text", "email", "tel", "number", "date"):
            self.fields += 1
        elif tag == "img":
            if self._heading:
                self._heading[1].append(a.get("alt", ""))
            if not self._framed():
                src = a.get("data-lazy-src") or a.get("data-src") or a.get("data-original") or a.get("src", "")
                small = {a.get("width"), a.get("height")} & {"0", "1"}
                if not src.startswith("data:") and not small and a.get("aria-hidden") != "true" and a.get("role") not in ("presentation", "none"):
                    self.images.append((src, a.get("alt")))
        if tag in ROOTS or a.get("id") in ROOTS:
            self.root = True
        if tag in BLOCK:
            self._add("\n")
        if tag not in VOID:
            if tag in AUTO and self._stack and tag in self._stack[-1]:
                self._pop()
            names = {tag} | ({"frame"} if tag in FRAME or a.get("role", "").lower() in ROLES else set())
            self._stack.append(names)
            for n in names:
                self._open[n] = self._open.get(n, 0) + 1

    def _place(self, name):
        """內文開始後才出現的設定，Google 可能不採用。"""
        if not self._head:
            self.late.add(name)

    def _meta(self, a):
        name, content = a.get("name", "").lower(), squash(a.get("content"))
        if name == "description":  # 佈景和外掛各輸出一次時，取第一個有內容的
            self.description = self.description or content
            self._place(name)
        elif name in ("robots", "googlebot"):
            self.robots = (self.robots + " " + content.lower()).strip()
            self._place("robots")
        elif name == "viewport":
            self.viewport = self.viewport or bool(re.search(r"width|initial-scale", content))
        elif name == "generator":
            self.generator = squash(self.generator + " " + content)
        if a.get("property", "").startswith("og:"):
            self.og.setdefault(a["property"][3:], content)

    def handle_startendtag(self, tag, attrs):
        """<div /> 在 HTML 裡不算結束，照瀏覽器當成開始。SVG 裡的例外。"""
        self.handle_starttag(tag, attrs)
        if self._in("svg") and tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == "title" and self._title is not None:
            self.title, self._title = squash("".join(self._title)), None
        elif self._heading and tag == self._heading[0]:
            name, text = tag, squash("".join(self._heading[1]))
            self._heading = None
            if text:
                self.outline.append((name, text))
                if name == "h1":
                    self.h1.append(text)
        elif tag == "script" and self._ld is not None:
            self.jsonld.append("".join(self._ld))
            self._ld = None
        if tag == "head":
            self._head = False
        if tag in BLOCK:
            self._add("\n")
        if tag in ("html", "body", "head") or not self._open.get(tag):
            return
        walls = {"table", "template"} if tag in TABLE else WALLS
        for names in reversed(self._stack):
            if tag in names:
                break
            if names & walls or tag in INLINE and not names & INLINE:
                return  # 寫錯位置的結尾標籤，不能關掉外層的區塊
        while tag not in self._stack[-1]:
            self._pop()
        self._pop()

    def _add(self, s):
        if self._in("noscript"):
            self.noscript += s
        if self._in(*HIDDEN) or self._head or self._heading and self._heading[0] == "h1":
            return
        if self._framed():
            (self._side if self._in("aside") and not self._in("nav", "footer", "header") else self._frame).append(s)
            return
        self._body.append(s)
        if self._in("main"):
            self._main.append(s)

    def handle_data(self, data):
        if self._title is not None:
            self._title.append(data)
        elif self._ld is not None:
            self._ld.append(data)
            return
        elif self._head and data.strip() and not self._in(*HIDDEN):
            self._head = False
        if self._heading:
            self._heading[1].append(data)
        self._add(data)

    @staticmethod
    def _lines(parts):
        return "\n".join(x for x in (squash(x) for x in "".join(parts).split("\n")) if x)

    @property
    def main_text(self):
        """有 <main> 就用它；裡面幾乎沒東西時，依序改用整頁（扣掉選單和頁尾）、側欄。"""
        best = self._lines(self._main)
        for part in (self._body, self._body + ["\n"] + self._side):
            if (n := count_words(best)) >= 40:
                break
            text = self._lines(part)
            if count_words(text) > n * 3:
                best = text
        return best

    @property
    def frame_text(self):
        """頁首、選單和頁尾的文字。"""
        return self._lines(self._frame)

    @property
    def needs_js(self):
        return self.root or bool(NEEDS_JS.search(squash(self.noscript)))

    @property
    def schema_types(self):
        """結構化資料的種類。格式錯到讀不出來的，記成 INVALID_JSON。"""
        found = set()

        def walk(node):
            if isinstance(node, dict):
                kind = [x for x in (node["@type"] if isinstance(node.get("@type"), list) else [node.get("@type")]) if isinstance(x, str)]
                found.update(kind)
                if isinstance(node.get("name"), str) and not self.owner and any(re.search(r"Organization$|Corporation$|Business$|^WebSite$", x) for x in kind):
                    self.owner = squash(node["name"])
                node = list(node.values())
            if isinstance(node, list):
                for v in node:
                    walk(v)

        for raw in self.jsonld:
            # 外掛常在前後包註解；字串裡直接換行也很常見，都不影響使用
            raw = re.sub(r"^\s*(?://\s*)?<!(?:\[CDATA\[|--)|(?://\s*)?(?:\]\]|--)>\s*$", "", raw.strip()).strip().rstrip(";")
            if raw:
                try:
                    walk(json.loads(raw, strict=False))
                except ValueError:
                    found.add("INVALID_JSON")
        return sorted(found)


def parse(html):
    p = Page()
    p.feed(html)
    p.close()
    return p


def parse_robots(text):
    """依 RFC 9309 分組：連續多行 User-agent 共用後面的規則，同名群組合併。"""
    groups, agents, started = {}, [], False
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if ":" not in line:
            continue
        key, value = (x.strip() for x in line.split(":", 1))
        key = key.lower()
        if key == "user-agent":
            if started:
                agents, started = [], False
            agents.append(value.lower())
            groups.setdefault(value.lower(), [])
        elif key in ("allow", "disallow"):
            started = True
            for a in agents:
                if value:
                    groups[a].append((key, value))
    return groups


def robots_allows(groups, agent, path="/"):
    agent = agent.lower()
    names = [g for g in groups if g != "*" and agent.startswith(g)]
    rules = groups[max(names, key=len)] if names else groups.get("*", [])
    best = (-1, True)
    for kind, pattern in rules:
        rx = re.escape(pattern).replace(r"\*", ".*")
        rx = rx[:-2] + "$" if rx.endswith(r"\$") else rx
        if re.match(rx, path):
            cand = (len(pattern), kind == "allow")
            if cand > best:
                best = cand
    return best[1]
