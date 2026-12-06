"""مولّد تلقائياً — مكتبة abbreviations لـ APL.

مكتبة abbreviations للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية abbreviations، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ABBREVIATIONS_FUNCS = {
    "ابريفياتيونس_ستشوارتز_هيرست_بيست_كانديداتيس": "abbreviations.schwartz_hearst.best_candidates",
    "ابريفياتيونس_ستشوارتز_هيرست_جلب_ديفينيتيون": "abbreviations.schwartz_hearst.get_definition",
    "ابريفياتيونس_ستشوارتز_هيرست_سيليكت_ديفينيتيون": "abbreviations.schwartz_hearst.select_definition",
    "ابريفياتيونس_ستشوارتز_هيرست_كانديدات": "abbreviations.schwartz_hearst.Candidate",
    "ابريفياتيونس_ستشوارتز_هيرست_كانديدات_ضبط_بوسيتيون": "abbreviations.schwartz_hearst.Candidate.set_position",
    "ابريفياتيونس_ستشوارتز_هيرست_كونديتيونس": "abbreviations.schwartz_hearst.conditions",
    "ابريفياتيونس_ستشوارتز_هيرست_يكستراكت_ابريفياتيون_ديفينيتيون_أزواج": "abbreviations.schwartz_hearst.extract_abbreviation_definition_pairs",
    "ابريفياتيونس_ستشوارتز_هيرست_يلد_أسطر_فروم_دوك": "abbreviations.schwartz_hearst.yield_lines_from_doc",
    "ابريفياتيونس_ستشوارتز_هيرست_يلد_أسطر_فروم_ملف": "abbreviations.schwartz_hearst.yield_lines_from_file",
}

ABBREVIATIONS_CONSTS = {
}

IMPORT_MODULES = ['abbreviations', 'abbreviations.schwartz_hearst']
IMPORT_CHECK = r"(?<![\w.])(?:abbreviations)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ABBREVIATIONS_HELP = [
    "# abbreviations - مكتبة abbreviations للغة APL",
]

_ABBREVIATIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _abbreviations_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ABBREVIATIONS_CONSTS:
        return ABBREVIATIONS_CONSTS[word]
    if word in ABBREVIATIONS_FUNCS:
        return ABBREVIATIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ABBREVIATIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ABBREVIATIONS_TOKEN.sub(_abbreviations_replace, text)
