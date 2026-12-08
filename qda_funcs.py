"""مولّد تلقائياً — مكتبة qda لـ APL.

مكتبة QDA للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية QDA، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QDA_FUNCS = {
    "QDA_QDA_كوربوس_خطأ": "QDA.QDACorpusError",
    "QDA_بويلد_جراف": "QDA.build_graph",
    "QDA_جلب_ناونس": "QDA.get_nouns",
    "QDA_جلب_نوديس": "QDA.get_nodes",
    "QDA_جلب_يدجيس": "QDA.get_edges",
    "QDA_ديسكورسيف_كومونيتي": "QDA.discursive_community",
    "QDA_ديسكورسيف_وبجيكت": "QDA.discursive_object",
    "QDA_ريسونات": "QDA.resonate",
    "QDA_ريسونات_اس_سيريس": "QDA.resonate_as_series",
    "QDA_ريسونات_اس_ماتريكس": "QDA.resonate_as_matrix",
    "QDA_سبيكتروم": "QDA.spectrum",
}

QDA_CONSTS = {
}

IMPORT_MODULES = ['QDA']
IMPORT_CHECK = r"(?<![\w.])(?:QDA)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QDA_HELP = [
    "# qda - مكتبة QDA للغة APL",
]

_QDA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qda_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QDA_CONSTS:
        return QDA_CONSTS[word]
    if word in QDA_FUNCS:
        return QDA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QDA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QDA_TOKEN.sub(_qda_replace, text)
