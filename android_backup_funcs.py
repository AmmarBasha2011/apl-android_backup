"""مولّد تلقائياً — مكتبة android_backup لـ APL.

مكتبة android_backup للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية android_backup، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANDROID_BACKUP_FUNCS = {
    "اندرويد_باكوب_اندرويد_باكوب_اندرويد_باكوب": "android_backup.android_backup.AndroidBackup",
    "اندرويد_باكوب_اندرويد_باكوب_اندرويد_باكوب_أغلق": "android_backup.android_backup.AndroidBackup.close",
    "اندرويد_باكوب_اندرويد_باكوب_اندرويد_باكوب_افتح": "android_backup.android_backup.AndroidBackup.open",
    "اندرويد_باكوب_اندرويد_باكوب_اندرويد_باكوب_اقرأ_بيانات": "android_backup.android_backup.AndroidBackup.read_data",
    "اندرويد_باكوب_اندرويد_باكوب_اندرويد_باكوب_بارس": "android_backup.android_backup.AndroidBackup.parse",
    "اندرويد_باكوب_اندرويد_باكوب_اندرويد_باكوب_باك": "android_backup.android_backup.AndroidBackup.pack",
    "اندرويد_باكوب_اندرويد_باكوب_اندرويد_باكوب_جلب_فيليس": "android_backup.android_backup.AndroidBackup.get_files",
    "اندرويد_باكوب_اندرويد_باكوب_اندرويد_باكوب_قائمة": "android_backup.android_backup.AndroidBackup.list",
    "اندرويد_باكوب_اندرويد_باكوب_اندرويد_باكوب_هل_ينكريبتيد": "android_backup.android_backup.AndroidBackup.is_encrypted",
    "اندرويد_باكوب_اندرويد_باكوب_اندرويد_باكوب_ونباك": "android_backup.android_backup.AndroidBackup.unpack",
    "اندرويد_باكوب_اندرويد_باكوب_اندرويد_باكوب_ينكود_وتف_8": "android_backup.android_backup.AndroidBackup.encode_utf8",
    "اندرويد_باكوب_اندرويد_باكوب_بروكسي": "android_backup.android_backup.Proxy",
    "اندرويد_باكوب_اندرويد_باكوب_بروكسي_اقرأ": "android_backup.android_backup.Proxy.read",
    "اندرويد_باكوب_اندرويد_باكوب_بروكسي_تيل": "android_backup.android_backup.Proxy.tell",
    "اندرويد_باكوب_اندرويد_باكوب_كومبريسيون_نوع": "android_backup.android_backup.CompressionType",
    "اندرويد_باكوب_اندرويد_باكوب_ينكريبتيون_نوع": "android_backup.android_backup.EncryptionType",
    "اندرويد_باكوب_باك_مين": "android_backup.pack.main",
    "اندرويد_باكوب_ونباك_مين": "android_backup.unpack.main",
}

ANDROID_BACKUP_CONSTS = {
    "اندرويد_باكوب_اندرويد_باكوب_كومبريسيون_نوع_NONE": "android_backup.android_backup.CompressionType.NONE",
    "اندرويد_باكوب_اندرويد_باكوب_كومبريسيون_نوع_ZLIB": "android_backup.android_backup.CompressionType.ZLIB",
}

IMPORT_MODULES = ['android_backup', 'android_backup.android_backup', 'android_backup.pack', 'android_backup.unpack']
IMPORT_CHECK = r"(?<![\w.])(?:android_backup)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANDROID_BACKUP_HELP = [
    "# android_backup - مكتبة android_backup للغة APL",
]

_ANDROID_BACKUP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _android_backup_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANDROID_BACKUP_CONSTS:
        return ANDROID_BACKUP_CONSTS[word]
    if word in ANDROID_BACKUP_FUNCS:
        return ANDROID_BACKUP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANDROID_BACKUP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANDROID_BACKUP_TOKEN.sub(_android_backup_replace, text)
