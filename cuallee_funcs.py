"""مولّد تلقائياً — مكتبة cuallee لـ APL.

مكتبة cuallee للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cuallee، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CUALLEE_FUNCS = {
    "كوالي_بانداس_فاليداتيون_سوماري": "cuallee.pandas_validation.summary",
    "كوالي_بانداس_فاليداتيون_فاليدات_بيانات_أنواع": "cuallee.pandas_validation.validate_data_types",
    "كوالي_بانداس_فاليداتيون_كومبوت": "cuallee.pandas_validation.Compute",
    "كوالي_بانداس_فاليداتيون_كومبوت_2": "cuallee.pandas_validation.compute",
    "كوالي_بانداس_فاليداتيون_كومبوت_ار_فريد": "cuallee.pandas_validation.Compute.are_unique",
    "كوالي_بانداس_فاليداتيون_كومبوت_ار_كومبليت": "cuallee.pandas_validation.Compute.are_complete",
    "كوالي_بانداس_فاليداتيون_كومبوت_ساتيسفيس": "cuallee.pandas_validation.Compute.satisfies",
    "كوالي_بانداس_فاليداتيون_كومبوت_نوت_كونتينيد_ين": "cuallee.pandas_validation.Compute.not_contained_in",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_بيتوين": "cuallee.pandas_validation.Compute.is_between",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_جريتير_ثان": "cuallee.pandas_validation.Compute.is_greater_than",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_جريتير_ور_يكوال_ثان": "cuallee.pandas_validation.Compute.is_greater_or_equal_than",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_ديلي": "cuallee.pandas_validation.Compute.is_daily",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_عند_تويسدي": "cuallee.pandas_validation.Compute.is_on_tuesday",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_عند_ثورسدي": "cuallee.pandas_validation.Compute.is_on_thursday",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_عند_ساتوردي": "cuallee.pandas_validation.Compute.is_on_saturday",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_عند_ستشيدول": "cuallee.pandas_validation.Compute.is_on_schedule",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_عند_سوندي": "cuallee.pandas_validation.Compute.is_on_sunday",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_عند_فريدي": "cuallee.pandas_validation.Compute.is_on_friday",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_عند_موندي": "cuallee.pandas_validation.Compute.is_on_monday",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_عند_ويدنيسدي": "cuallee.pandas_validation.Compute.is_on_wednesday",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_عند_ويكدي": "cuallee.pandas_validation.Compute.is_on_weekday",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_عند_ويكيند": "cuallee.pandas_validation.Compute.is_on_weekend",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_فريد": "cuallee.pandas_validation.Compute.is_unique",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_كوستوم": "cuallee.pandas_validation.Compute.is_custom",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_كومبليت": "cuallee.pandas_validation.Compute.is_complete",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_كونتينيد_ين": "cuallee.pandas_validation.Compute.is_contained_in",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_ليس_ثان": "cuallee.pandas_validation.Compute.is_less_than",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_ليس_ور_يكوال_ثان": "cuallee.pandas_validation.Compute.is_less_or_equal_than",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_يكوال_ثان": "cuallee.pandas_validation.Compute.is_equal_than",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_يمبتي": "cuallee.pandas_validation.Compute.is_empty",
    "كوالي_بانداس_فاليداتيون_كومبوت_هل_ينسيد_ينتيركوارتيل_مدى": "cuallee.pandas_validation.Compute.is_inside_interquartile_range",
    "كوالي_بانداس_فاليداتيون_كومبوت_يملك_أدنى": "cuallee.pandas_validation.Compute.has_min",
    "كوالي_بانداس_فاليداتيون_كومبوت_يملك_أدنى_حسب": "cuallee.pandas_validation.Compute.has_min_by",
    "كوالي_بانداس_فاليداتيون_كومبوت_يملك_أقصى": "cuallee.pandas_validation.Compute.has_max",
    "كوالي_بانداس_فاليداتيون_كومبوت_يملك_أقصى_حسب": "cuallee.pandas_validation.Compute.has_max_by",
    "كوالي_بانداس_فاليداتيون_كومبوت_يملك_باتيرن": "cuallee.pandas_validation.Compute.has_pattern",
    "كوالي_بانداس_فاليداتيون_كومبوت_يملك_بيرسينتيل": "cuallee.pandas_validation.Compute.has_percentile",
    "كوالي_بانداس_فاليداتيون_كومبوت_يملك_ستد": "cuallee.pandas_validation.Compute.has_std",
    "كوالي_بانداس_فاليداتيون_كومبوت_يملك_كارديناليتي": "cuallee.pandas_validation.Compute.has_cardinality",
    "كوالي_بانداس_فاليداتيون_كومبوت_يملك_كوريلاتيون": "cuallee.pandas_validation.Compute.has_correlation",
    "كوالي_بانداس_فاليداتيون_كومبوت_يملك_متوسط": "cuallee.pandas_validation.Compute.has_mean",
    "كوالي_بانداس_فاليداتيون_كومبوت_يملك_مجموع": "cuallee.pandas_validation.Compute.has_sum",
    "كوالي_بانداس_فاليداتيون_كومبوت_يملك_وركفلو": "cuallee.pandas_validation.Compute.has_workflow",
    "كوالي_بانداس_فاليداتيون_كومبوت_يملك_ينتروبي": "cuallee.pandas_validation.Compute.has_entropy",
    "كوالي_بانداس_فاليداتيون_كومبوت_يملك_ينفوجين": "cuallee.pandas_validation.Compute.has_infogain",
    "كوالي_بانداس_فاليداتيون_وك": "cuallee.pandas_validation.ok",
    "كوالي_بيو_تشيكس_بيو_تشيكس": "cuallee.bio.checks.BioChecks",
    "كوالي_بيو_تشيكس_بيو_تشيكس_هل_بروتين": "cuallee.bio.checks.BioChecks.is_protein",
    "كوالي_بيو_تشيكس_بيو_تشيكس_هل_دنا": "cuallee.bio.checks.BioChecks.is_dna",
    "كوالي_بيو_تشيكس_بيو_تشيكس_هل_كدس": "cuallee.bio.checks.BioChecks.is_cds",
    "كوالي_تشيك": "cuallee.Check",
    "كوالي_تشيك_أضف_رول": "cuallee.Check.add_rule",
    "كوالي_تشيك_احذف_رول_حسب_اتريبوت": "cuallee.Check.delete_rule_by_attribute",
    "كوالي_تشيك_احذف_رول_حسب_مفتاح": "cuallee.Check.delete_rule_by_key",
    "كوالي_تشيك_ادجوست_رول_كوفيراج": "cuallee.Check.adjust_rule_coverage",
    "كوالي_تشيك_ار_فريد": "cuallee.Check.are_unique",
    "كوالي_تشيك_ار_كومبليت": "cuallee.Check.are_complete",
    "كوالي_تشيك_بيانات_نوع": "cuallee.CheckDataType",
    "كوالي_تشيك_ساتيسفيس": "cuallee.Check.satisfies",
    "كوالي_تشيك_ستاتوس": "cuallee.CheckStatus",
    "كوالي_تشيك_فاليدات": "cuallee.Check.validate",
    "كوالي_تشيك_ليفيل": "cuallee.CheckLevel",
    "كوالي_تشيك_نوت_كونتينيد_ين": "cuallee.Check.not_contained_in",
    "كوالي_تشيك_نوت_ين": "cuallee.Check.not_in",
    "كوالي_تشيك_هل_بريماري_مفتاح": "cuallee.Check.is_primary_key",
    "كوالي_تشيك_هل_بوسيتيف": "cuallee.Check.is_positive",
    "كوالي_تشيك_هل_بيتوين": "cuallee.Check.is_between",
    "كوالي_تشيك_هل_ت_ناقص_1": "cuallee.Check.is_t_minus_1",
    "كوالي_تشيك_هل_ت_ناقص_2": "cuallee.Check.is_t_minus_2",
    "كوالي_تشيك_هل_ت_ناقص_3": "cuallee.Check.is_t_minus_3",
    "كوالي_تشيك_هل_ت_ناقص_ن": "cuallee.Check.is_t_minus_n",
    "كوالي_تشيك_هل_تودي": "cuallee.Check.is_today",
    "كوالي_تشيك_هل_جريتير_ثان": "cuallee.Check.is_greater_than",
    "كوالي_تشيك_هل_جريتير_ور_يكوال_ثان": "cuallee.Check.is_greater_or_equal_than",
    "كوالي_تشيك_هل_ديلي": "cuallee.Check.is_daily",
    "كوالي_تشيك_هل_عند_تويسدي": "cuallee.Check.is_on_tuesday",
    "كوالي_تشيك_هل_عند_ثورسدي": "cuallee.Check.is_on_thursday",
    "كوالي_تشيك_هل_عند_ساتوردي": "cuallee.Check.is_on_saturday",
    "كوالي_تشيك_هل_عند_ستشيدول": "cuallee.Check.is_on_schedule",
    "كوالي_تشيك_هل_عند_سوندي": "cuallee.Check.is_on_sunday",
    "كوالي_تشيك_هل_عند_فريدي": "cuallee.Check.is_on_friday",
    "كوالي_تشيك_هل_عند_موندي": "cuallee.Check.is_on_monday",
    "كوالي_تشيك_هل_عند_ويدنيسدي": "cuallee.Check.is_on_wednesday",
    "كوالي_تشيك_هل_عند_ويكدي": "cuallee.Check.is_on_weekday",
    "كوالي_تشيك_هل_عند_ويكيند": "cuallee.Check.is_on_weekend",
    "كوالي_تشيك_هل_فريد": "cuallee.Check.is_unique",
    "كوالي_تشيك_هل_كوستوم": "cuallee.Check.is_custom",
    "كوالي_تشيك_هل_كومبليت": "cuallee.Check.is_complete",
    "كوالي_تشيك_هل_كومبوسيت_مفتاح": "cuallee.Check.is_composite_key",
    "كوالي_تشيك_هل_كونتينيد_ين": "cuallee.Check.is_contained_in",
    "كوالي_تشيك_هل_ليجيت": "cuallee.Check.is_legit",
    "كوالي_تشيك_هل_ليس_ثان": "cuallee.Check.is_less_than",
    "كوالي_تشيك_هل_ليس_ور_يكوال_ثان": "cuallee.Check.is_less_or_equal_than",
    "كوالي_تشيك_هل_نيجاتيف": "cuallee.Check.is_negative",
    "كوالي_تشيك_هل_يستيردي": "cuallee.Check.is_yesterday",
    "كوالي_تشيك_هل_يكوال_ثان": "cuallee.Check.is_equal_than",
    "كوالي_تشيك_هل_يمبتي": "cuallee.Check.is_empty",
    "كوالي_تشيك_هل_ين": "cuallee.Check.is_in",
    "كوالي_تشيك_هل_ين_بيليونس": "cuallee.Check.is_in_billions",
    "كوالي_تشيك_هل_ين_ميليونس": "cuallee.Check.is_in_millions",
    "كوالي_تشيك_هل_ينسيد_ينتيركوارتيل_مدى": "cuallee.Check.is_inside_interquartile_range",
    "كوالي_تشيك_وك": "cuallee.Check.ok",
    "كوالي_تشيك_يملك_أدنى": "cuallee.Check.has_min",
    "كوالي_تشيك_يملك_أدنى_حسب": "cuallee.Check.has_min_by",
    "كوالي_تشيك_يملك_أقصى": "cuallee.Check.has_max",
    "كوالي_تشيك_يملك_أقصى_حسب": "cuallee.Check.has_max_by",
    "كوالي_تشيك_يملك_باتيرن": "cuallee.Check.has_pattern",
    "كوالي_تشيك_يملك_بيرسينتيل": "cuallee.Check.has_percentile",
    "كوالي_تشيك_يملك_ستد": "cuallee.Check.has_std",
    "كوالي_تشيك_يملك_كارديناليتي": "cuallee.Check.has_cardinality",
    "كوالي_تشيك_يملك_كوريلاتيون": "cuallee.Check.has_correlation",
    "كوالي_تشيك_يملك_متوسط": "cuallee.Check.has_mean",
    "كوالي_تشيك_يملك_مجموع": "cuallee.Check.has_sum",
    "كوالي_تشيك_يملك_وركفلو": "cuallee.Check.has_workflow",
    "كوالي_تشيك_يملك_ينتروبي": "cuallee.Check.has_entropy",
    "كوالي_تشيك_يملك_ينفوجين": "cuallee.Check.has_infogain",
    "كوالي_داجستير_جلب_سيفيريتي": "cuallee.dagster.get_severity",
    "كوالي_داجستير_ماك_تشيك_سبيكس": "cuallee.dagster.make_check_specs",
    "كوالي_داجستير_ماك_داجستير_تشيكس": "cuallee.dagster.make_dagster_checks",
    "كوالي_داجستير_يلد_تشيك_ريسولتس": "cuallee.dagster.yield_check_results",
    "كوالي_رول": "cuallee.Rule",
    "كوالي_رول_يفالوات": "cuallee.Rule.evaluate",
    "كوالي_رول_يفالوات_باس_معدل": "cuallee.Rule.evaluate_pass_rate",
    "كوالي_رول_يفالوات_ستاتوس": "cuallee.Rule.evaluate_status",
    "كوالي_رول_يفالوات_فيولاتيونس": "cuallee.Rule.evaluate_violations",
    "كوالي_كلاود_بوبليش": "cuallee.cloud.publish",
    "كوالي_كلاود_ستاندارديز": "cuallee.cloud.standardize",
    "كوالي_كلاود_كومبريس": "cuallee.cloud.compress",
    "كوالي_كوستوم_كومبوت_استثناء": "cuallee.CustomComputeException",
    "كوالي_كومبوت_ينجين": "cuallee.ComputeEngine",
    "كوالي_كومبوت_ينجين_سوماري": "cuallee.ComputeEngine.summary",
    "كوالي_كومبوت_ينجين_فاليدات_بيانات_أنواع": "cuallee.ComputeEngine.validate_data_types",
    "كوالي_كومبوت_ينجين_كومبوت": "cuallee.ComputeEngine.compute",
    "كوالي_كومبوت_ينجين_وك": "cuallee.ComputeEngine.ok",
    "كوالي_كونترول": "cuallee.Control",
    "كوالي_كونترول_بيرسينتاج_فيل": "cuallee.Control.percentage_fill",
    "كوالي_كونترول_بيرسينتاج_يمبتي": "cuallee.Control.percentage_empty",
    "كوالي_كونترول_كومبليتينيس": "cuallee.Control.completeness",
    "كوالي_كونترول_ينتيليجينك": "cuallee.Control.intelligence",
    "كوالي_كونترول_ينفورماتيون": "cuallee.Control.information",
    "كوالي_لوجيك_لوجيك_تشيك": "cuallee.logic.LogicCheck",
    "كوالي_وتيلس_جلب_تاريخ_روليس": "cuallee.utils.get_date_rules",
    "كوالي_وتيلس_جلب_تيميستامب_روليس": "cuallee.utils.get_timestamp_rules",
    "كوالي_وتيلس_جلب_رول_كولومنس": "cuallee.utils.get_rule_columns",
    "كوالي_وتيلس_جلب_كولومن_ضبط": "cuallee.utils.get_column_set",
    "كوالي_وتيلس_جلب_نص_روليس": "cuallee.utils.get_string_rules",
    "كوالي_وتيلس_جلب_نوميريك_روليس": "cuallee.utils.get_numeric_rules",
    "كوالي_وتيلس_طابق_بيانات_أنواع": "cuallee.utils.match_data_types",
    "كوالي_وتيلس_طابق_كولومنس": "cuallee.utils.match_columns",
    "كوالي_يسو_تشيكس_ISO": "cuallee.iso.checks.ISO",
    "كوالي_يسو_تشيكس_ISO_يسو_3166": "cuallee.iso.checks.ISO.iso_3166",
    "كوالي_يسو_تشيكس_ISO_يسو_4217": "cuallee.iso.checks.ISO.iso_4217",
    "كوالي_يسو_تشيكس_ISO_يسو_كاونتريس": "cuallee.iso.checks.ISO.iso_countries",
    "كوالي_يسو_تشيكس_ISO_يسو_كورينسيس": "cuallee.iso.checks.ISO.iso_currencies",
    "كوالي_يسو_تشيكس_كورينسي": "cuallee.iso.checks.Currency",
}

CUALLEE_CONSTS = {
    "كوالي_يسو_تشيكس_ISO_CCY_CODE": "cuallee.iso.checks.ISO.CCY_CODE",
    "كوالي_يسو_تشيكس_ISO_CCY_رقم": "cuallee.iso.checks.ISO.CCY_NUMBER",
    "كوالي_يسو_تشيكس_ISO_كاونتري_CODE": "cuallee.iso.checks.ISO.COUNTRY_CODE",
    "كوالي_يسو_تشيكس_ISO_كاونتري_NAME": "cuallee.iso.checks.ISO.COUNTRY_NAME",
}

IMPORT_MODULES = ['cuallee', 'cuallee.bio.checks', 'cuallee.cloud', 'cuallee.dagster', 'cuallee.iso.checks', 'cuallee.logic', 'cuallee.pandas_validation', 'cuallee.utils']
IMPORT_CHECK = r"(?<![\w.])(?:cuallee)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CUALLEE_HELP = [
    "# cuallee - مكتبة cuallee للغة APL",
]

_CUALLEE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cuallee_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CUALLEE_CONSTS:
        return CUALLEE_CONSTS[word]
    if word in CUALLEE_FUNCS:
        return CUALLEE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CUALLEE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CUALLEE_TOKEN.sub(_cuallee_replace, text)
