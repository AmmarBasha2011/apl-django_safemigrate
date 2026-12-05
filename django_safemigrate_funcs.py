"""مولّد تلقائياً — مكتبة django_safemigrate لـ APL.

مكتبة django_safemigrate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_safemigrate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_SAFEMIGRATE_FUNCS = {
    "دجانجو_سافيميجرات_ابس_ساف_ميجرات_إعداد": "django_safemigrate.apps.SafeMigrateConfig",
    "دجانجو_سافيميجرات_تشيك_فاليدات_ميجراتيونس": "django_safemigrate.check.validate_migrations",
    "دجانجو_سافيميجرات_تشيك_مين": "django_safemigrate.check.main",
    "دجانجو_سافيميجرات_ساف": "django_safemigrate.Safe",
    "دجانجو_سافيميجرات_ساف_بعد_ديبلوي": "django_safemigrate.Safe.after_deploy",
    "دجانجو_سافيميجرات_ساف_دائماً": "django_safemigrate.Safe.always",
    "دجانجو_سافيميجرات_ساف_قبل_ديبلوي": "django_safemigrate.Safe.before_deploy",
    "دجانجو_سافيميجرات_ميجراتيونس_0001_ينيتيال_ميجراتيون": "django_safemigrate.migrations.0001_initial.Migration",
    "دجانجو_سافيميجرات_وهين": "django_safemigrate.When",
}

DJANGO_SAFEMIGRATE_CONSTS = {
    "دجانجو_سافيميجرات_تشيك_فيلور_ميساج": "django_safemigrate.check.FAILURE_MESSAGE",
    "دجانجو_سافيميجرات_تشيك_ميسينج_SAFE_ميساج": "django_safemigrate.check.MISSING_SAFE_MESSAGE",
    "دجانجو_سافيميجرات_تشيك_وبجراد_SAFE_ديفينيتيون_ميساج": "django_safemigrate.check.UPGRADE_SAFE_DEFINITION_MESSAGE",
}

IMPORT_MODULES = ['django_safemigrate', 'django_safemigrate.apps', 'django_safemigrate.check', 'django_safemigrate.migrations.0001_initial']
IMPORT_CHECK = r"(?<![\w.])(?:django_safemigrate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_SAFEMIGRATE_HELP = [
    "# django_safemigrate - مكتبة django_safemigrate للغة APL",
]

_DJANGO_SAFEMIGRATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_safemigrate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_SAFEMIGRATE_CONSTS:
        return DJANGO_SAFEMIGRATE_CONSTS[word]
    if word in DJANGO_SAFEMIGRATE_FUNCS:
        return DJANGO_SAFEMIGRATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_SAFEMIGRATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_SAFEMIGRATE_TOKEN.sub(_django_safemigrate_replace, text)
