"""共用工具：HTML 解析、中日文字數、robots.txt 判讀。只用 Python 內建套件。"""
import json
import re
from html.parser import HTMLParser

CJK = re.compile(r"[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
KANA = re.compile(r"[\u3040-\u30ff]")
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’./%-]*")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
BLOCK = {"p", "div", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "br", "section", "article", "td", "th", "ul", "ol", "table"}


def squash(s):
    return re.sub(r"\s+", " ", s or "").strip()


def count_words(text):
    """英文算單字，中日文算字元。只用空格切會把整段中文當成一個字。"""
    text = text or ""
    return len(CJK.findall(text)) + len(WORD.findall(CJK.sub(" ", text)))


def width(text):
    """顯示寬度：中日文字算 2，其他算 1。搜尋結果是看寬度截斷。"""
    return sum(2 if CJK.match(c) or "\uff00" <= c <= "\uffef" else 1 for c in text)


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
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = self.title = self.description = self.canonical = self.robots = ""
        self.hreflang, self.h1, self.jsonld, self.links, self.images, self.og = {}, [], [], [], [], {}
        self.has_main, self.scripts = False, 0
        self._stack, self._title, self._h1, self._ld, self._main, self._body = [], None, None, None, [], []

    def _inside(self, *tags):
        return any(t in tags for t in self._stack)

    def _frame(self):
        """選單、頁首、頁尾這類每頁都一樣的區塊。"""
        return self._inside("nav", "footer", "aside", "select", "button") or (self._inside("header") and not self._inside("main", "article"))

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang", "")
        elif tag == "meta":
            name = a.get("name", "").lower()
            if name == "description":
                self.description = squash(a.get("content"))
            elif name in ("robots", "googlebot"):
                self.robots = (self.robots + " " + a.get("content", "").lower()).strip()
            if a.get("property", "").startswith("og:"):
                self.og.setdefault(a["property"][3:], squash(a.get("content")))
        elif tag == "link":
            rel = a.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canonical = a.get("href", "")
            if "alternate" in rel and a.get("hreflang"):
                self.hreflang[a["hreflang"].lower()] = a.get("href", "")
        elif tag == "title" and not self.title and not self._inside("svg"):
            self._title = []
        elif tag == "h1":
            self._h1 = []
        elif tag == "script":
            if "ld+json" in a.get("type", ""):
                self._ld = []
            else:
                self.scripts += 1
        elif tag == "main":
            self.has_main = True
        elif tag == "a" and a.get("href"):
            self.links.append((a["href"], not self._frame()))
        elif tag == "img" and not self._frame():
            src = a.get("data-lazy-src") or a.get("data-src") or a.get("src", "")
            if not src.startswith("data:") and a.get("width") not in ("0", "1") and a.get("height") not in ("0", "1"):
                self.images.append((src, a.get("alt")))
        if tag in BLOCK:
            self._add("\n")
        if tag not in VOID:
            self._stack.append(tag)

    def handle_endtag(self, tag):
        if tag == "title" and self._title is not None:
            self.title, self._title = squash("".join(self._title)), None
        elif tag == "h1" and self._h1 is not None:
            self.h1.append(squash("".join(self._h1)))
            self._h1 = None
        elif tag == "script" and self._ld is not None:
            self.jsonld.append("".join(self._ld))
            self._ld = None
        if tag in BLOCK:
            self._add("\n")
        if tag in self._stack:
            while self._stack and self._stack.pop() != tag:
                pass

    def _add(self, s):
        if self._inside("script", "style", "noscript"):
            return
        if self._inside("h1", "title", "template", "svg"):
            return
        if self._inside("main") and not self._inside("nav"):
            self._main.append(s)
        if not self._inside("head") and not self._frame():
            self._body.append(s)

    def handle_data(self, data):
        if self._title is not None:
            self._title.append(data)
        if self._ld is not None:
            self._ld.append(data)
            return
        if self._h1 is not None:
            self._h1.append(data)
        self._add(data)

    @property
    def main_text(self):
        """有 <main> 就用它；沒有或是空的，改用扣掉選單和頁尾的整頁內容。"""
        for part in (self._main, self._body):
            text = "\n".join(x for x in (squash(x) for x in "".join(part).split("\n")) if x)
            if text:
                return text
        return ""

    @property
    def schema_types(self):
        found = set()

        def walk(node):
            if isinstance(node, dict):
                t = node.get("@type")
                for x in t if isinstance(t, list) else [t]:
                    if x:
                        found.add(x)
                for v in node.values():
                    walk(v)
            elif isinstance(node, list):
                for v in node:
                    walk(v)

        for raw in self.jsonld:
            try:
                walk(json.loads(raw))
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
