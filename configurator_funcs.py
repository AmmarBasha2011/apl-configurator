"""مولّد تلقائياً — مكتبة configurator لـ APL.

مكتبة configurator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية configurator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONFIGURATOR_FUNCS = {
    "كونفيجوراتور_إعداد_إعداد": "configurator.config.Config",
    "كونفيجوراتور_إعداد_إعداد_اسحب": "configurator.config.Config.pop",
    "كونفيجوراتور_إعداد_إعداد_بوش": "configurator.config.Config.push",
    "كونفيجوراتور_إعداد_إعداد_فروم_تدفق": "configurator.config.Config.from_stream",
    "كونفيجوراتور_إعداد_إعداد_فروم_مسار": "configurator.config.Config.from_path",
    "كونفيجوراتور_إعداد_إعداد_فروم_نص": "configurator.config.Config.from_text",
    "كونفيجوراتور_إعداد_إعداد_فروم_ينف": "configurator.config.Config.from_env",
    "كونفيجوراتور_إعداد_إعداد_كلون": "configurator.config.Config.clone",
    "كونفيجوراتور_إعداد_إعداد_ميرج": "configurator.config.Config.merge",
    "كونفيجوراتور_إعداد_بوش_كونتيكست": "configurator.config.PushContext",
    "كونفيجوراتور_باتيرنس_حمّل_ويث_يكستيندس": "configurator.patterns.load_with_extends",
    "كونفيجوراتور_بارسيرس_بارس_خطأ": "configurator.parsers.ParseError",
    "كونفيجوراتور_بارسيرس_بارسيرس": "configurator.parsers.Parsers",
    "كونفيجوراتور_مابينج_حمّل": "configurator.mapping.load",
    "كونفيجوراتور_مابينج_ريكويريد": "configurator.mapping.required",
    "كونفيجوراتور_مابينج_ستور": "configurator.mapping.store",
    "كونفيجوراتور_مابينج_قيمة": "configurator.mapping.value",
    "كونفيجوراتور_مابينج_كونفيرت": "configurator.mapping.convert",
    "كونفيجوراتور_مابينج_يف_سوبليد": "configurator.mapping.if_supplied",
    "كونفيجوراتور_مسار_أدرج_وب": "configurator.path.InsertOp",
    "كونفيجوراتور_مسار_أدرج_وب_ضبط": "configurator.path.InsertOp.set",
    "كونفيجوراتور_مسار_أدرج_وب_نص": "configurator.path.InsertOp.str",
    "كونفيجوراتور_مسار_أدرج_وب_ينسور": "configurator.path.InsertOp.ensure",
    "كونفيجوراتور_مسار_ألحق_وب": "configurator.path.AppendOp",
    "كونفيجوراتور_مسار_ألحق_وب_ضبط": "configurator.path.AppendOp.set",
    "كونفيجوراتور_مسار_ألحق_وب_نص": "configurator.path.AppendOp.str",
    "كونفيجوراتور_مسار_ألحق_وب_ينسور": "configurator.path.AppendOp.ensure",
    "كونفيجوراتور_مسار_اتر_وب": "configurator.path.AttrOp",
    "كونفيجوراتور_مسار_اتر_وب_جلب": "configurator.path.AttrOp.get",
    "كونفيجوراتور_مسار_اتر_وب_ضبط": "configurator.path.AttrOp.set",
    "كونفيجوراتور_مسار_اتر_وب_نص": "configurator.path.AttrOp.str",
    "كونفيجوراتور_مسار_اتر_وب_ينسور": "configurator.path.AttrOp.ensure",
    "كونفيجوراتور_مسار_بارس_نص": "configurator.path.parse_text",
    "كونفيجوراتور_مسار_ريكويريد_وب": "configurator.path.RequiredOp",
    "كونفيجوراتور_مسار_ريكويريد_وب_جلب": "configurator.path.RequiredOp.get",
    "كونفيجوراتور_مسار_ريكويريد_وب_نص": "configurator.path.RequiredOp.str",
    "كونفيجوراتور_مسار_ريكويريد_وب_نوت_بريسينت": "configurator.path.RequiredOp.not_present",
    "كونفيجوراتور_مسار_عنصر_وب": "configurator.path.ItemOp",
    "كونفيجوراتور_مسار_عنصر_وب_جلب": "configurator.path.ItemOp.get",
    "كونفيجوراتور_مسار_عنصر_وب_ضبط": "configurator.path.ItemOp.set",
    "كونفيجوراتور_مسار_عنصر_وب_نص": "configurator.path.ItemOp.str",
    "كونفيجوراتور_مسار_عنصر_وب_ينسور": "configurator.path.ItemOp.ensure",
    "كونفيجوراتور_مسار_قيمة_وب": "configurator.path.ValueOp",
    "كونفيجوراتور_مسار_قيمة_وب_جلب": "configurator.path.ValueOp.get",
    "كونفيجوراتور_مسار_قيمة_وب_نص": "configurator.path.ValueOp.str",
    "كونفيجوراتور_مسار_كونفيرت_وب": "configurator.path.ConvertOp",
    "كونفيجوراتور_مسار_كونفيرت_وب_جلب": "configurator.path.ConvertOp.get",
    "كونفيجوراتور_مسار_كونفيرت_وب_نص": "configurator.path.ConvertOp.str",
    "كونفيجوراتور_مسار_مسار": "configurator.path.Path",
    "كونفيجوراتور_مسار_مسار_أدرج": "configurator.path.Path.insert",
    "كونفيجوراتور_مسار_مسار_ألحق": "configurator.path.Path.append",
    "كونفيجوراتور_مسار_مسار_ميرج": "configurator.path.Path.merge",
    "كونفيجوراتور_مسار_ميرج_وب": "configurator.path.MergeOp",
    "كونفيجوراتور_مسار_ميرج_وب_ضبط": "configurator.path.MergeOp.set",
    "كونفيجوراتور_مسار_ميرج_وب_نص": "configurator.path.MergeOp.str",
    "كونفيجوراتور_مسار_ميرج_وب_ينسور": "configurator.path.MergeOp.ensure",
    "كونفيجوراتور_مسار_نص_وب": "configurator.path.TextOp",
    "كونفيجوراتور_مسار_نص_وب_جلب": "configurator.path.TextOp.get",
    "كونفيجوراتور_مسار_نص_وب_ضبط": "configurator.path.TextOp.set",
    "كونفيجوراتور_مسار_نص_وب_نص": "configurator.path.TextOp.str",
    "كونفيجوراتور_مسار_نص_وب_ينسور": "configurator.path.TextOp.ensure",
    "كونفيجوراتور_مسار_نوت_بريسينت": "configurator.path.NotPresent",
    "كونفيجوراتور_مسار_وب": "configurator.path.Op",
    "كونفيجوراتور_مسار_وب_جلب": "configurator.path.Op.get",
    "كونفيجوراتور_مسار_وب_ضبط": "configurator.path.Op.set",
    "كونفيجوراتور_مسار_وب_نوت_بريسينت": "configurator.path.Op.not_present",
    "كونفيجوراتور_مسار_وب_ينسور": "configurator.path.Op.ensure",
    "كونفيجوراتور_مسار_يف_سوبليد_وب": "configurator.path.IfSuppliedOp",
    "كونفيجوراتور_مسار_يف_سوبليد_وب_جلب": "configurator.path.IfSuppliedOp.get",
    "كونفيجوراتور_مسار_يف_سوبليد_وب_نص": "configurator.path.IfSuppliedOp.str",
    "كونفيجوراتور_ميرج_ميرج_قائمة": "configurator.merge.merge_list",
    "كونفيجوراتور_ميرج_ميرج_قاموس": "configurator.merge.merge_dict",
    "كونفيجوراتور_ميرج_ميرج_كونتيكست": "configurator.merge.MergeContext",
    "كونفيجوراتور_ميرج_ميرج_كونتيكست_ميرج": "configurator.merge.MergeContext.merge",
    "كونفيجوراتور_ميرج_ميرجيبل_قاموس": "configurator.merge.MergeableDict",
    "كونفيجوراتور_نود_إعداد_نود": "configurator.node.ConfigNode",
    "كونفيجوراتور_نود_إعداد_نود_جلب": "configurator.node.ConfigNode.get",
    "كونفيجوراتور_نود_إعداد_نود_ضبط": "configurator.node.ConfigNode.set",
    "كونفيجوراتور_نود_إعداد_نود_عناصر": "configurator.node.ConfigNode.items",
    "كونفيجوراتور_نود_إعداد_نود_نود": "configurator.node.ConfigNode.node",
}

CONFIGURATOR_CONSTS = {
}

IMPORT_MODULES = ['configurator', 'configurator.config', 'configurator.mapping', 'configurator.merge', 'configurator.node', 'configurator.parsers', 'configurator.path', 'configurator.patterns']
IMPORT_CHECK = r"(?<![\w.])(?:configurator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONFIGURATOR_HELP = [
    "# configurator - مكتبة configurator للغة APL",
]

_CONFIGURATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _configurator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONFIGURATOR_CONSTS:
        return CONFIGURATOR_CONSTS[word]
    if word in CONFIGURATOR_FUNCS:
        return CONFIGURATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONFIGURATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONFIGURATOR_TOKEN.sub(_configurator_replace, text)
