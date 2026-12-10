"""مولّد تلقائياً — مكتبة identify لـ APL.

مكتبة identify للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية identify، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IDENTIFY_FUNCS = {
    "يدينتيفي_كلي_مين": "identify.cli.main",
    "يدينتيفي_يدينتيفي_بارس_شيبانج": "identify.identify.parse_shebang",
    "يدينتيفي_يدينتيفي_بارس_شيبانج_فروم_ملف": "identify.identify.parse_shebang_from_file",
    "يدينتيفي_يدينتيفي_تاجس_فروم_فيلينام": "identify.identify.tags_from_filename",
    "يدينتيفي_يدينتيفي_تاجس_فروم_مسار": "identify.identify.tags_from_path",
    "يدينتيفي_يدينتيفي_تاجس_فروم_ينتيربريتير": "identify.identify.tags_from_interpreter",
    "يدينتيفي_يدينتيفي_ليسينس_يد": "identify.identify.license_id",
    "يدينتيفي_يدينتيفي_ملف_هل_نص": "identify.identify.file_is_text",
    "يدينتيفي_يدينتيفي_هل_نص": "identify.identify.is_text",
}

IDENTIFY_CONSTS = {
    "يدينتيفي_يدينتيفي_FILE": "identify.identify.FILE",
    "يدينتيفي_يدينتيفي_NON_يكسيكوتابل": "identify.identify.NON_EXECUTABLE",
    "يدينتيفي_يدينتيفي_TEXT": "identify.identify.TEXT",
    "يدينتيفي_يدينتيفي_بيناري": "identify.identify.BINARY",
    "يدينتيفي_يدينتيفي_ديريكتوري": "identify.identify.DIRECTORY",
    "يدينتيفي_يدينتيفي_سوكيت": "identify.identify.SOCKET",
    "يدينتيفي_يدينتيفي_سيملينك": "identify.identify.SYMLINK",
    "يدينتيفي_يدينتيفي_يكسيكوتابل": "identify.identify.EXECUTABLE",
}

IMPORT_MODULES = ['identify', 'identify.cli', 'identify.identify']
IMPORT_CHECK = r"(?<![\w.])(?:identify)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IDENTIFY_HELP = [
    "# identify - مكتبة identify للغة APL",
]

_IDENTIFY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _identify_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IDENTIFY_CONSTS:
        return IDENTIFY_CONSTS[word]
    if word in IDENTIFY_FUNCS:
        return IDENTIFY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IDENTIFY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IDENTIFY_TOKEN.sub(_identify_replace, text)
