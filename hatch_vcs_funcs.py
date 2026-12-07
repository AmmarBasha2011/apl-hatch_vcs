"""مولّد تلقائياً — مكتبة hatch_vcs لـ APL.

مكتبة hatch_vcs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hatch_vcs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HATCH_VCS_FUNCS = {
    "هاتش_فكس_بويلد_هوك_VCS_بويلد_هوك": "hatch_vcs.build_hook.VCSBuildHook",
    "هاتش_فكس_بويلد_هوك_VCS_بويلد_هوك_إعداد_تيمبلات": "hatch_vcs.build_hook.VCSBuildHook.config_template",
    "هاتش_فكس_بويلد_هوك_VCS_بويلد_هوك_إعداد_فيرسيون_ملف": "hatch_vcs.build_hook.VCSBuildHook.config_version_file",
    "هاتش_فكس_بويلد_هوك_VCS_بويلد_هوك_ينيتياليز": "hatch_vcs.build_hook.VCSBuildHook.initialize",
    "هاتش_فكس_فيرسيون_ساورك_VCS_فيرسيون_ساورك": "hatch_vcs.version_source.VCSVersionSource",
    "هاتش_فكس_فيرسيون_ساورك_VCS_فيرسيون_ساورك_جلب_فيرسيون_بيانات": "hatch_vcs.version_source.VCSVersionSource.get_version_data",
    "هاتش_فكس_فيرسيون_ساورك_VCS_فيرسيون_ساورك_كونستروكت_سيتوبتولس_سكم_إعداد": "hatch_vcs.version_source.VCSVersionSource.construct_setuptools_scm_config",
    "هاتش_فكس_ميتاداتا_هوك_VCS_ميتاداتا_هوك": "hatch_vcs.metadata_hook.VCSMetadataHook",
    "هاتش_فكس_ميتاداتا_هوك_VCS_ميتاداتا_هوك_حدّث": "hatch_vcs.metadata_hook.VCSMetadataHook.update",
    "هاتش_فكس_هوكس_هاتش_ريجيستير_بويلد_هوك": "hatch_vcs.hooks.hatch_register_build_hook",
    "هاتش_فكس_هوكس_هاتش_ريجيستير_فيرسيون_ساورك": "hatch_vcs.hooks.hatch_register_version_source",
    "هاتش_فكس_هوكس_هاتش_ريجيستير_ميتاداتا_هوك": "hatch_vcs.hooks.hatch_register_metadata_hook",
}

HATCH_VCS_CONSTS = {
    "هاتش_فكس_بويلد_هوك_VCS_بويلد_هوك_بلوجين_NAME": "hatch_vcs.build_hook.VCSBuildHook.PLUGIN_NAME",
    "هاتش_فكس_فيرسيون_ساورك_VCS_فيرسيون_ساورك_بلوجين_NAME": "hatch_vcs.version_source.VCSVersionSource.PLUGIN_NAME",
    "هاتش_فكس_ميتاداتا_هوك_VCS_ميتاداتا_هوك_بلوجين_NAME": "hatch_vcs.metadata_hook.VCSMetadataHook.PLUGIN_NAME",
}

IMPORT_MODULES = ['hatch_vcs', 'hatch_vcs.build_hook', 'hatch_vcs.hooks', 'hatch_vcs.metadata_hook', 'hatch_vcs.version_source']
IMPORT_CHECK = r"(?<![\w.])(?:hatch_vcs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HATCH_VCS_HELP = [
    "# hatch_vcs - مكتبة hatch_vcs للغة APL",
]

_HATCH_VCS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hatch_vcs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HATCH_VCS_CONSTS:
        return HATCH_VCS_CONSTS[word]
    if word in HATCH_VCS_FUNCS:
        return HATCH_VCS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HATCH_VCS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HATCH_VCS_TOKEN.sub(_hatch_vcs_replace, text)
