"""介面語言：繁體中文（zh-TW）和英文（en-US）。兩種文字寫在同一個地方：t("中文", "English")。"""
from contextlib import contextmanager

LANGS = {"zh-TW": "繁體中文", "en-US": "English"}
_ui = "zh-TW"


def normal(lang):
    """zh、zh-Hant、en、en_GB 這類寫法都認得；其他語言用英文。空白傳回空字串。"""
    lang = (lang or "").strip().lower()
    return "" if not lang else "zh-TW" if lang.startswith("zh") else "en-US"


def use(lang):
    global _ui
    _ui = normal(lang) or "zh-TW"
    return _ui


def ui():
    return _ui


def t(zh, en):
    return en if _ui == "en-US" else zh


def both(zh, en):
    """存進檔案、之後兩種介面都要顯示的文字。"""
    return {"zh-TW": zh, "en-US": en}


def tr(x):
    """把 (中文, English) 或 both() 的結果變成目前語言的文字；一般文字照原樣傳回。"""
    if isinstance(x, dict):
        return x.get(_ui) or x.get("zh-TW", "")
    return t(*x) if isinstance(x, (tuple, list)) else x


def listed(items):
    return t("、", ", ").join(items)


@contextmanager
def using(lang):
    before = _ui
    use(lang)
    try:
        yield
    finally:
        use(before)
