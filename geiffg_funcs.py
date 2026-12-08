"""مولّد تلقائياً — مكتبة geiffg لـ APL.

مكتبة setuptools_ext للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية setuptools_ext، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GEIFFG_FUNCS = {
    "سيتوبتولس_يكست_بارس_يكسترا_ميتاداتا": "setuptools_ext.parse_extra_metadata",
    "سيتوبتولس_يكست_بويلد_سديست": "setuptools_ext.build_sdist",
    "سيتوبتولس_يكست_بويلد_وهيل": "setuptools_ext.build_wheel",
    "سيتوبتولس_يكست_ريوريت_ارتشيف_ميتاداتا": "setuptools_ext.rewrite_archive_metadata",
    "سيتوبتولس_يكست_ريوريت_سديست": "setuptools_ext.rewrite_sdist",
    "سيتوبتولس_يكست_ريوريت_ميتاداتا": "setuptools_ext.rewrite_metadata",
    "سيتوبتولس_يكست_ريوريت_وهل": "setuptools_ext.rewrite_whl",
    "سيتوبتولس_يكست_وهيل_ريكورد": "setuptools_ext.WheelRecord",
    "سيتوبتولس_يكست_وهيل_ريكورد_حدّث_فروم_ريكورد": "setuptools_ext.WheelRecord.update_from_record",
    "سيتوبتولس_يكست_وهيل_ريكورد_ريكورد_كونتينتس": "setuptools_ext.WheelRecord.record_contents",
    "سيتوبتولس_يكست_وهيل_ريكورد_ريكورد_ملف": "setuptools_ext.WheelRecord.record_file",
    "سيتوبتولس_يكست_وهيل_موديفير": "setuptools_ext.WheelModifier",
    "سيتوبتولس_يكست_وهيل_موديفير_اقرأ": "setuptools_ext.WheelModifier.read",
    "سيتوبتولس_يكست_وهيل_موديفير_اكتب": "setuptools_ext.WheelModifier.write",
    "سيتوبتولس_يكست_وهيل_موديفير_اكتب_وهيل": "setuptools_ext.WheelModifier.write_wheel",
    "سيتوبتولس_يكست_وهيل_موديفير_ديست_معلومات_ديرنام": "setuptools_ext.WheelModifier.dist_info_dirname",
    "سيتوبتولس_يكست_وهيل_موديفير_زيبينفو": "setuptools_ext.WheelModifier.zipinfo",
}

GEIFFG_CONSTS = {
}

IMPORT_MODULES = ['setuptools_ext']
IMPORT_CHECK = r"(?<![\w.])(?:setuptools_ext)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GEIFFG_HELP = [
    "# geiffg - مكتبة setuptools_ext للغة APL",
]

_GEIFFG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _geiffg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GEIFFG_CONSTS:
        return GEIFFG_CONSTS[word]
    if word in GEIFFG_FUNCS:
        return GEIFFG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GEIFFG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GEIFFG_TOKEN.sub(_geiffg_replace, text)
