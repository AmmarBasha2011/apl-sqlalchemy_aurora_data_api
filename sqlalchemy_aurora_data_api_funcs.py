"""مولّد تلقائياً — مكتبة sqlalchemy_aurora_data_api لـ APL.

مكتبة sqlalchemy_aurora_data_api للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlalchemy_aurora_data_api، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_AURORA_DATA_API_FUNCS = {
    "سقلالتشيمي_اورورا_بيانات_ابي_اورورا_بوستجريس_بيانات_API_دياليكت": "sqlalchemy_aurora_data_api.AuroraPostgresDataAPIDialect",
    "سقلالتشيمي_اورورا_بيانات_ابي_اورورا_بوستجريس_بيانات_API_دياليكت_يمبورت_دبابي": "sqlalchemy_aurora_data_api.AuroraPostgresDataAPIDialect.import_dbapi",
    "سقلالتشيمي_اورورا_بيانات_ابي_اورورا_مي_SQL_بيانات_API_دياليكت": "sqlalchemy_aurora_data_api.AuroraMySQLDataAPIDialect",
    "سقلالتشيمي_اورورا_بيانات_ابي_اورورا_مي_SQL_بيانات_API_دياليكت_يمبورت_دبابي": "sqlalchemy_aurora_data_api.AuroraMySQLDataAPIDialect.import_dbapi",
    "سقلالتشيمي_اورورا_بيانات_ابي_ريجيستير_دياليكتس": "sqlalchemy_aurora_data_api.register_dialects",
}

SQLALCHEMY_AURORA_DATA_API_CONSTS = {
}

IMPORT_MODULES = ['sqlalchemy_aurora_data_api']
IMPORT_CHECK = r"(?<![\w.])(?:sqlalchemy_aurora_data_api)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_AURORA_DATA_API_HELP = [
    "# sqlalchemy_aurora_data_api - مكتبة sqlalchemy_aurora_data_api للغة APL",
]

_SQLALCHEMY_AURORA_DATA_API_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_aurora_data_api_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_AURORA_DATA_API_CONSTS:
        return SQLALCHEMY_AURORA_DATA_API_CONSTS[word]
    if word in SQLALCHEMY_AURORA_DATA_API_FUNCS:
        return SQLALCHEMY_AURORA_DATA_API_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_AURORA_DATA_API_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_AURORA_DATA_API_TOKEN.sub(_sqlalchemy_aurora_data_api_replace, text)
