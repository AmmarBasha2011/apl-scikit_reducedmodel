"""مولّد تلقائياً — مكتبة scikit_reducedmodel لـ APL.

مكتبة skreducedmodel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية skreducedmodel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCIKIT_REDUCEDMODEL_FUNCS = {
    "سكريدوسيدموديل_ريدوسيدباسيس_ريدوسيد_باسيس": "skreducedmodel.reducedbasis.ReducedBasis",
    "سكريدوسيدموديل_ريدوسيدباسيس_ريدوسيد_باسيس_ترانسفورم": "skreducedmodel.reducedbasis.ReducedBasis.transform",
    "سكريدوسيدموديل_ريدوسيدباسيس_ريدوسيد_باسيس_جلب_بارامس": "skreducedmodel.reducedbasis.ReducedBasis.get_params",
    "سكريدوسيدموديل_ريدوسيدباسيس_ريدوسيد_باسيس_سكور": "skreducedmodel.reducedbasis.ReducedBasis.score",
    "سكريدوسيدموديل_ريدوسيدباسيس_ريدوسيد_باسيس_سيرتش_ليف": "skreducedmodel.reducedbasis.ReducedBasis.search_leaf",
    "سكريدوسيدموديل_ريدوسيدباسيس_ريدوسيد_باسيس_ضبط_بارامس": "skreducedmodel.reducedbasis.ReducedBasis.set_params",
    "سكريدوسيدموديل_ريدوسيدباسيس_ريدوسيد_باسيس_فيت": "skreducedmodel.reducedbasis.ReducedBasis.fit",
    "سكريدوسيدموديل_ريدوسيدباسيس_ريدوسيد_باسيس_قسّم": "skreducedmodel.reducedbasis.ReducedBasis.partition",
    "سكريدوسيدموديل_ريدوسيدباسيس_سكواريد_ديستانك": "skreducedmodel.reducedbasis.squared_distance",
    "سكريدوسيدموديل_ريدوسيدباسيس_سيليكت_تشيلد_نود": "skreducedmodel.reducedbasis.select_child_node",
    "سكريدوسيدموديل_ريدوسيدباسيس_نورماليز_ضبط": "skreducedmodel.reducedbasis.normalize_set",
    "سكريدوسيدموديل_ريدوسيدورديركوادراتور_ريدوسيد_وردير_كوادراتور": "skreducedmodel.reducedorderquadrature.ReducedOrderQuadrature",
    "سكريدوسيدموديل_ريدوسيدورديركوادراتور_ريدوسيد_وردير_كوادراتور_بريديكت": "skreducedmodel.reducedorderquadrature.ReducedOrderQuadrature.predict",
    "سكريدوسيدموديل_ريدوسيدورديركوادراتور_ريدوسيد_وردير_كوادراتور_فيت": "skreducedmodel.reducedorderquadrature.ReducedOrderQuadrature.fit",
    "سكريدوسيدموديل_سوروجات_سوروجات": "skreducedmodel.surrogate.Surrogate",
    "سكريدوسيدموديل_سوروجات_سوروجات_بريديكت": "skreducedmodel.surrogate.Surrogate.predict",
    "سكريدوسيدموديل_سوروجات_سوروجات_جلب_بارامس": "skreducedmodel.surrogate.Surrogate.get_params",
    "سكريدوسيدموديل_سوروجات_سوروجات_سكور": "skreducedmodel.surrogate.Surrogate.score",
    "سكريدوسيدموديل_سوروجات_سوروجات_ضبط_بارامس": "skreducedmodel.surrogate.Surrogate.set_params",
    "سكريدوسيدموديل_سوروجات_سوروجات_فيت": "skreducedmodel.surrogate.Surrogate.fit",
    "سكريدوسيدموديل_مكسوروجات_مكسوروجات": "skreducedmodel.mksurrogate.mksurrogate",
    "سكريدوسيدموديل_مكسوروجات_ينبوت_خطأ": "skreducedmodel.mksurrogate.InputError",
    "سكريدوسيدموديل_يمبيريكالينتيربولاتيون_يمبيريكال_ينتيربولاتيون": "skreducedmodel.empiricalinterpolation.EmpiricalInterpolation",
    "سكريدوسيدموديل_يمبيريكالينتيربولاتيون_يمبيريكال_ينتيربولاتيون_ترانسفورم": "skreducedmodel.empiricalinterpolation.EmpiricalInterpolation.transform",
    "سكريدوسيدموديل_يمبيريكالينتيربولاتيون_يمبيريكال_ينتيربولاتيون_جلب_بارامس": "skreducedmodel.empiricalinterpolation.EmpiricalInterpolation.get_params",
    "سكريدوسيدموديل_يمبيريكالينتيربولاتيون_يمبيريكال_ينتيربولاتيون_سكور": "skreducedmodel.empiricalinterpolation.EmpiricalInterpolation.score",
    "سكريدوسيدموديل_يمبيريكالينتيربولاتيون_يمبيريكال_ينتيربولاتيون_ضبط_بارامس": "skreducedmodel.empiricalinterpolation.EmpiricalInterpolation.set_params",
    "سكريدوسيدموديل_يمبيريكالينتيربولاتيون_يمبيريكال_ينتيربولاتيون_فيت": "skreducedmodel.empiricalinterpolation.EmpiricalInterpolation.fit",
    "سكريدوسيدموديل_ينتيجرالس_ينتيجراتيون": "skreducedmodel.integrals.Integration",
    "سكريدوسيدموديل_ينتيجرالس_ينتيجراتيون_دوت": "skreducedmodel.integrals.Integration.dot",
    "سكريدوسيدموديل_ينتيجرالس_ينتيجراتيون_نورم": "skreducedmodel.integrals.Integration.norm",
    "سكريدوسيدموديل_ينتيجرالس_ينتيجراتيون_نورماليز": "skreducedmodel.integrals.Integration.normalize",
    "سكريدوسيدموديل_ينتيجرالس_ينتيجراتيون_ينتيجرال": "skreducedmodel.integrals.Integration.integral",
}

SCIKIT_REDUCEDMODEL_CONSTS = {
}

IMPORT_MODULES = ['skreducedmodel', 'skreducedmodel.empiricalinterpolation', 'skreducedmodel.integrals', 'skreducedmodel.mksurrogate', 'skreducedmodel.reducedbasis', 'skreducedmodel.reducedorderquadrature', 'skreducedmodel.surrogate']
IMPORT_CHECK = r"(?<![\w.])(?:skreducedmodel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCIKIT_REDUCEDMODEL_HELP = [
    "# scikit_reducedmodel - مكتبة skreducedmodel للغة APL",
]

_SCIKIT_REDUCEDMODEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scikit_reducedmodel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCIKIT_REDUCEDMODEL_CONSTS:
        return SCIKIT_REDUCEDMODEL_CONSTS[word]
    if word in SCIKIT_REDUCEDMODEL_FUNCS:
        return SCIKIT_REDUCEDMODEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCIKIT_REDUCEDMODEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCIKIT_REDUCEDMODEL_TOKEN.sub(_scikit_reducedmodel_replace, text)
