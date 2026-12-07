"""مولّد تلقائياً — مكتبة redlock_py لـ APL.

مكتبة redlock للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية redlock، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REDLOCK_PY_FUNCS = {
    "ريدلوك_ريدلوك": "redlock.Redlock",
    "ريدلوك_ريدلوك_جلب_فريد_يد": "redlock.Redlock.get_unique_id",
    "ريدلوك_ريدلوك_قفل": "redlock.Redlock.lock",
    "ريدلوك_ريدلوك_قفل_ينستانك": "redlock.Redlock.lock_instance",
    "ريدلوك_ريدلوك_ونلوك": "redlock.Redlock.unlock",
    "ريدلوك_ريدلوك_ونلوك_ينستانك": "redlock.Redlock.unlock_instance",
    "ريدلوك_قفل": "redlock.Lock",
    "ريدلوك_كانوت_وبتين_قفل": "redlock.CannotObtainLock",
    "ريدلوك_كلي_سجل": "redlock.cli.log",
    "ريدلوك_كلي_قفل": "redlock.cli.lock",
    "ريدلوك_كلي_مين": "redlock.cli.main",
    "ريدلوك_كلي_ونلوك": "redlock.cli.unlock",
    "ريدلوك_مولتيبل_ريدلوك_استثناء": "redlock.MultipleRedlockException",
}

REDLOCK_PY_CONSTS = {
}

IMPORT_MODULES = ['redlock', 'redlock.cli']
IMPORT_CHECK = r"(?<![\w.])(?:redlock)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REDLOCK_PY_HELP = [
    "# redlock_py - مكتبة redlock للغة APL",
]

_REDLOCK_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _redlock_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REDLOCK_PY_CONSTS:
        return REDLOCK_PY_CONSTS[word]
    if word in REDLOCK_PY_FUNCS:
        return REDLOCK_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REDLOCK_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REDLOCK_PY_TOKEN.sub(_redlock_py_replace, text)
