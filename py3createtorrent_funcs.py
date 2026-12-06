"""مولّد تلقائياً — مكتبة py3createtorrent لـ APL.

مكتبة py3createtorrent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية py3createtorrent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY3CREATETORRENT_FUNCS = {
    "بي_3_كريتيتورينت_إعداد": "py3createtorrent.Config",
    "بي_3_كريتيتورينت_إعداد_جلب_مسار_إلى_إعداد_ملف": "py3createtorrent.Config.get_path_to_config_file",
    "بي_3_كريتيتورينت_إعداد_حمّل_إعداد": "py3createtorrent.Config.load_config",
    "بي_3_كريتيتورينت_إنشاء_تورينت": "py3createtorrent.create_torrent",
    "بي_3_كريتيتورينت_إنشاء_سينجل_ملف_معلومات": "py3createtorrent.create_single_file_info",
    "بي_3_كريتيتورينت_إنشاء_مولتي_ملف_معلومات": "py3createtorrent.create_multi_file_info",
    "بي_3_كريتيتورينت_احذف_دوبليكاتيس": "py3createtorrent.remove_duplicates",
    "بي_3_كريتيتورينت_برينتف": "py3createtorrent.printv",
    "بي_3_كريتيتورينت_جلب_بيست_تراكيرس": "py3createtorrent.get_best_trackers",
    "بي_3_كريتيتورينت_جلب_فيليس_ين_ديريكتوري": "py3createtorrent.get_files_in_directory",
    "بي_3_كريتيتورينت_ريبلاك_ين_قائمة": "py3createtorrent.replace_in_list",
    "بي_3_كريتيتورينت_ريس_خطأ": "py3createtorrent.raise_error",
    "بي_3_كريتيتورينت_شا_1": "py3createtorrent.sha1",
    "بي_3_كريتيتورينت_قسّم_مسار": "py3createtorrent.split_path",
    "بي_3_كريتيتورينت_كالكولات_بيك_طول": "py3createtorrent.calculate_piece_length",
    "بي_3_كريتيتورينت_كلين_نص_فور_كونسول": "py3createtorrent.clean_str_for_console",
    "بي_3_كريتيتورينت_مين": "py3createtorrent.main",
}

PY3CREATETORRENT_CONSTS = {
    "بي_3_كريتيتورينت_KIB": "py3createtorrent.KIB",
    "بي_3_كريتيتورينت_MIB": "py3createtorrent.MIB",
    "بي_3_كريتيتورينت_فيربوس": "py3createtorrent.VERBOSE",
}

IMPORT_MODULES = ['py3createtorrent']
IMPORT_CHECK = r"(?<![\w.])(?:py3createtorrent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY3CREATETORRENT_HELP = [
    "# py3createtorrent - مكتبة py3createtorrent للغة APL",
]

_PY3CREATETORRENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py3createtorrent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY3CREATETORRENT_CONSTS:
        return PY3CREATETORRENT_CONSTS[word]
    if word in PY3CREATETORRENT_FUNCS:
        return PY3CREATETORRENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY3CREATETORRENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY3CREATETORRENT_TOKEN.sub(_py3createtorrent_replace, text)
