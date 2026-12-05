"""مولّد تلقائياً — مكتبة aia لـ APL.

مكتبة aia للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aia، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIA_FUNCS = {
    "يا_AIA_خطأ": "aia.AIAError",
    "يا_AIA_دونلود_خطأ": "aia.AIADownloadError",
    "يا_AIA_ستشيم_خطأ": "aia.AIASchemeError",
    "يا_AIA_سيسيون": "aia.AIASession",
    "يا_AIA_سيسيون_دونلود": "aia.AIASession.download",
    "يا_AIA_سيسيون_سل_كونتيكست_فروم_هوست": "aia.AIASession.ssl_context_from_host",
    "يا_AIA_سيسيون_سل_كونتيكست_فروم_ورل": "aia.AIASession.ssl_context_from_url",
    "يا_AIA_سيسيون_فاليدات_سيرتيفيكات_سلسلة": "aia.AIASession.validate_certificate_chain",
    "يا_AIA_سيسيون_كاداتا_فروم_ورل": "aia.AIASession.cadata_from_url",
    "يا_AIA_سيسيون_ورلوبين": "aia.AIASession.urlopen",
    "يا_AIA_سيسيون_يا_تشاس": "aia.AIASession.aia_chase",
    "يا_دونلود_خطأ": "aia.DownloadError",
    "يا_طريقة_مخزّنة": "aia.CachedMethod",
    "يا_وبينسل_جلب_سيرت_معلومات": "aia.openssl_get_cert_info",
    "يا_ينفاليد_CA_خطأ": "aia.InvalidCAError",
}

AIA_CONSTS = {
    "يا_افتراضي_USER_AGENT": "aia.DEFAULT_USER_AGENT",
}

IMPORT_MODULES = ['aia']
IMPORT_CHECK = r"(?<![\w.])(?:aia)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIA_HELP = [
    "# aia - مكتبة aia للغة APL",
]

_AIA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aia_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIA_CONSTS:
        return AIA_CONSTS[word]
    if word in AIA_FUNCS:
        return AIA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIA_TOKEN.sub(_aia_replace, text)
