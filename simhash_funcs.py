"""مولّد تلقائياً — مكتبة simhash لـ APL.

مكتبة simhash للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية simhash، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIMHASH_FUNCS = {
    "سيمهاش_بايتات_إلى_صحيح": "simhash.bytes_to_int",
    "سيمهاش_سيمهاش": "simhash.Simhash",
    "سيمهاش_سيمهاش_بويلد_حسب_فيتوريس": "simhash.Simhash.build_by_features",
    "سيمهاش_سيمهاش_بويلد_حسب_نص": "simhash.Simhash.build_by_text",
    "سيمهاش_سيمهاش_ديستانك": "simhash.Simhash.distance",
    "سيمهاش_سيمهاش_فهرس": "simhash.SimhashIndex",
    "سيمهاش_سيمهاش_فهرس_أضف": "simhash.SimhashIndex.add",
    "سيمهاش_سيمهاش_فهرس_احذف": "simhash.SimhashIndex.delete",
    "سيمهاش_سيمهاش_فهرس_بوكيت_حجم": "simhash.SimhashIndex.bucket_size",
    "سيمهاش_سيمهاش_فهرس_جلب_مفاتيح": "simhash.SimhashIndex.get_keys",
    "سيمهاش_سيمهاش_فهرس_جلب_نير_دوبس": "simhash.SimhashIndex.get_near_dups",
    "سيمهاش_صحيح_إلى_بايتات": "simhash.int_to_bytes",
}

SIMHASH_CONSTS = {
}

IMPORT_MODULES = ['simhash']
IMPORT_CHECK = r"(?<![\w.])(?:simhash)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIMHASH_HELP = [
    "# simhash - مكتبة simhash للغة APL",
]

_SIMHASH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _simhash_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIMHASH_CONSTS:
        return SIMHASH_CONSTS[word]
    if word in SIMHASH_FUNCS:
        return SIMHASH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIMHASH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIMHASH_TOKEN.sub(_simhash_replace, text)
