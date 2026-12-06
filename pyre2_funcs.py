"""مولّد تلقائياً — مكتبة pyre2 لـ APL.

مكتبة re2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية re2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYRE2_FUNCS = {
    "ري_2_بورج": "re2.purge",
    "ري_2_خيارات": "re2.Options",
    "ري_2_سوب": "re2.sub",
    "ري_2_سوبن": "re2.subn",
    "ري_2_سيرتش": "re2.search",
    "ري_2_صفّي": "re2.Filter",
    "ري_2_صفّي_أضف": "re2.Filter.Add",
    "ري_2_صفّي_ري": "re2.Filter.re",
    "ري_2_صفّي_طابق": "re2.Filter.Match",
    "ري_2_صفّي_كومبيل": "re2.Filter.Compile",
    "ري_2_ضبط": "re2.Set",
    "ري_2_ضبط_أضف": "re2.Set.Add",
    "ري_2_ضبط_سيرتش_ضبط": "re2.Set.SearchSet",
    "ري_2_ضبط_طابق": "re2.Set.Match",
    "ري_2_ضبط_طابق_ضبط": "re2.Set.MatchSet",
    "ري_2_ضبط_فول_طابق_ضبط": "re2.Set.FullMatchSet",
    "ري_2_ضبط_كومبيل": "re2.Set.Compile",
    "ري_2_طابق": "re2.match",
    "ري_2_فولماتش": "re2.fullmatch",
    "ري_2_فيندال": "re2.findall",
    "ري_2_فينديتير": "re2.finditer",
    "ري_2_قسّم": "re2.split",
    "ري_2_كومبيل": "re2.compile",
    "ري_2_يسكاب": "re2.escape",
}

PYRE2_CONSTS = {
}

IMPORT_MODULES = ['re2']
IMPORT_CHECK = r"(?<![\w.])(?:re2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYRE2_HELP = [
    "# pyre2 - مكتبة re2 للغة APL",
]

_PYRE2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyre2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYRE2_CONSTS:
        return PYRE2_CONSTS[word]
    if word in PYRE2_FUNCS:
        return PYRE2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYRE2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYRE2_TOKEN.sub(_pyre2_replace, text)
