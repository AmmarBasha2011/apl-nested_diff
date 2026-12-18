"""مولّد تلقائياً — مكتبة nested_diff لـ APL.

مكتبة nested_diff للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nested_diff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NESTED_DIFF_FUNCS = {
    "نيستد_ديف_باتش": "nested_diff.patch",
    "نيستد_ديف_باتش_تول_اب": "nested_diff.patch_tool.App",
    "نيستد_ديف_باتش_تول_اب_باتش": "nested_diff.patch_tool.App.patch",
    "نيستد_ديف_باتش_تول_اب_جلب_بوسيتيونال_ارجس_بارسير": "nested_diff.patch_tool.App.get_positional_args_parser",
    "نيستد_ديف_باتش_تول_اب_جلب_دومبير": "nested_diff.patch_tool.App.get_dumper",
    "نيستد_ديف_باتش_تول_اب_شغّل": "nested_diff.patch_tool.App.run",
    "نيستد_ديف_باتشير": "nested_diff.Patcher",
    "نيستد_ديف_باتشير_باتش": "nested_diff.Patcher.patch",
    "نيستد_ديف_باتشير_ضبط_هاندلير": "nested_diff.Patcher.set_handler",
    "نيستد_ديف_ديف": "nested_diff.diff",
    "نيستد_ديف_ديف_تول_اب": "nested_diff.diff_tool.App",
    "نيستد_ديف_ديف_تول_اب_جلب_بوسيتيونال_ارجس_بارسير": "nested_diff.diff_tool.App.get_positional_args_parser",
    "نيستد_ديف_ديف_تول_اب_جلب_دومبير": "nested_diff.diff_tool.App.get_dumper",
    "نيستد_ديف_ديف_تول_اب_جلب_وبتيونال_ارجس_بارسير": "nested_diff.diff_tool.App.get_optional_args_parser",
    "نيستد_ديف_ديف_تول_اب_جينيرات_ديفس": "nested_diff.diff_tool.App.generate_diffs",
    "نيستد_ديف_ديف_تول_اب_ديف": "nested_diff.diff_tool.App.diff",
    "نيستد_ديف_ديف_تول_اب_شغّل": "nested_diff.diff_tool.App.run",
    "نيستد_ديف_ديف_تول_فورماتير_دومبير": "nested_diff.diff_tool.FormatterDumper",
    "نيستد_ديف_ديف_تول_فورماتير_دومبير_جلب_فورماتير_كلاس": "nested_diff.diff_tool.FormatterDumper.get_formatter_class",
    "نيستد_ديف_ديف_تول_فورماتير_دومبير_جلب_وبتس": "nested_diff.diff_tool.FormatterDumper.get_opts",
    "نيستد_ديف_ديف_تول_فورماتير_دومبير_ينكود": "nested_diff.diff_tool.FormatterDumper.encode",
    "نيستد_ديف_ديفير": "nested_diff.Differ",
    "نيستد_ديف_ديفير_ديف": "nested_diff.Differ.diff",
    "نيستد_ديف_ديفير_ضبط_هاندلير": "nested_diff.Differ.set_handler",
    "نيستد_ديف_فورماتيرس_تيرم_فورماتير": "nested_diff.formatters.TermFormatter",
    "نيستد_ديف_فورماتيرس_تيرم_فورماتير_جلب_ديف_هيدير": "nested_diff.formatters.TermFormatter.get_diff_header",
    "نيستد_ديف_فورماتيرس_مجرد_فورماتير": "nested_diff.formatters.AbstractFormatter",
    "نيستد_ديف_فورماتيرس_مجرد_فورماتير_ضبط_هاندلير": "nested_diff.formatters.AbstractFormatter.set_handler",
    "نيستد_ديف_فورماتيرس_مجرد_فورماتير_فورمات": "nested_diff.formatters.AbstractFormatter.format",
    "نيستد_ديف_فورماتيرس_نص_فورماتير": "nested_diff.formatters.TextFormatter",
    "نيستد_ديف_فورماتيرس_نص_فورماتير_جلب_ديف_هيدير": "nested_diff.formatters.TextFormatter.get_diff_header",
    "نيستد_ديف_فورماتيرس_نص_فورماتير_جينيرات_ديف": "nested_diff.formatters.TextFormatter.generate_diff",
    "نيستد_ديف_فورماتيرس_نص_فورماتير_جينيرات_قيمة": "nested_diff.formatters.TextFormatter.generate_value",
    "نيستد_ديف_فورماتيرس_نص_فورماتير_جينيرات_مفتاح": "nested_diff.formatters.TextFormatter.generate_key",
    "نيستد_ديف_فورماتيرس_نص_فورماتير_جينيرات_نص": "nested_diff.formatters.TextFormatter.generate_string",
    "نيستد_ديف_فورماتيرس_نص_فورماتير_فورمات_قيمة": "nested_diff.formatters.TextFormatter.format_value",
    "نيستد_ديف_فورماتيرس_نص_فورماتير_فورمات_مفتاح": "nested_diff.formatters.TextFormatter.format_key",
    "نيستد_ديف_فورماتيرس_نص_فورماتير_فورمات_نص": "nested_diff.formatters.TextFormatter.format_string",
    "نيستد_ديف_فورماتيرس_هتمل_فورماتير": "nested_diff.formatters.HtmlFormatter",
    "نيستد_ديف_فورماتيرس_هتمل_فورماتير_جلب_باج_فوتير": "nested_diff.formatters.HtmlFormatter.get_page_footer",
    "نيستد_ديف_فورماتيرس_هتمل_فورماتير_جلب_باج_هيدير": "nested_diff.formatters.HtmlFormatter.get_page_header",
    "نيستد_ديف_فورماتيرس_هتمل_فورماتير_جلب_ديف_هيدير": "nested_diff.formatters.HtmlFormatter.get_diff_header",
    "نيستد_ديف_فورماتيرس_هتمل_فورماتير_جلب_سكريبت": "nested_diff.formatters.HtmlFormatter.get_script",
    "نيستد_ديف_فورماتيرس_هتمل_فورماتير_جلب_كس": "nested_diff.formatters.HtmlFormatter.get_css",
    "نيستد_ديف_فورماتيرس_هتمل_فورماتير_فورمات_قيمة": "nested_diff.formatters.HtmlFormatter.format_value",
    "نيستد_ديف_فورماتيرس_هتمل_فورماتير_فورمات_مفتاح": "nested_diff.formatters.HtmlFormatter.format_key",
    "نيستد_ديف_فورماتيرس_هتمل_فورماتير_فورمات_نص": "nested_diff.formatters.HtmlFormatter.format_string",
    "نيستد_ديف_كلي_اب": "nested_diff.cli.App",
    "نيستد_ديف_كلي_اب_جلب_ارجبارسير": "nested_diff.cli.App.get_argparser",
    "نيستد_ديف_كلي_اب_جلب_بوسيتيونال_ارجس_بارسير": "nested_diff.cli.App.get_positional_args_parser",
    "نيستد_ديف_كلي_اب_جلب_دومبير": "nested_diff.cli.App.get_dumper",
    "نيستد_ديف_كلي_اب_جلب_لودير": "nested_diff.cli.App.get_loader",
    "نيستد_ديف_كلي_اب_جلب_وبتيونال_ارجس_بارسير": "nested_diff.cli.App.get_optional_args_parser",
    "نيستد_ديف_كلي_اب_جويس_فمت": "nested_diff.cli.App.guess_fmt",
    "نيستد_ديف_كلي_اب_حمّل": "nested_diff.cli.App.load",
    "نيستد_ديف_كلي_اب_شغّل": "nested_diff.cli.App.run",
    "نيستد_ديف_كلي_اب_كلي": "nested_diff.cli.App.cli",
    "نيستد_ديف_كلي_اب_وفيريد_يكسيبثوك": "nested_diff.cli.App.override_excepthook",
    "نيستد_ديف_كلي_برينت_دومبير": "nested_diff.cli.PprintDumper",
    "نيستد_ديف_كلي_برينت_دومبير_جلب_وبتس": "nested_diff.cli.PprintDumper.get_opts",
    "نيستد_ديف_كلي_برينت_دومبير_ينكود": "nested_diff.cli.PprintDumper.encode",
    "نيستد_ديف_كلي_تومل_دومبير": "nested_diff.cli.TomlDumper",
    "نيستد_ديف_كلي_تومل_دومبير_ينكود": "nested_diff.cli.TomlDumper.encode",
    "نيستد_ديف_كلي_تومل_لودير": "nested_diff.cli.TomlLoader",
    "نيستد_ديف_كلي_تومل_لودير_ديكود": "nested_diff.cli.TomlLoader.decode",
    "نيستد_ديف_كلي_جسون_دومبير": "nested_diff.cli.JsonDumper",
    "نيستد_ديف_كلي_جسون_دومبير_جلب_وبتس": "nested_diff.cli.JsonDumper.get_opts",
    "نيستد_ديف_كلي_جسون_دومبير_ينكود": "nested_diff.cli.JsonDumper.encode",
    "نيستد_ديف_كلي_جسون_لودير": "nested_diff.cli.JsonLoader",
    "نيستد_ديف_كلي_جسون_لودير_ديكود": "nested_diff.cli.JsonLoader.decode",
    "نيستد_ديف_كلي_دومبير": "nested_diff.cli.Dumper",
    "نيستد_ديف_كلي_دومبير_جلب_وبتس": "nested_diff.cli.Dumper.get_opts",
    "نيستد_ديف_كلي_دومبير_فرّغ": "nested_diff.cli.Dumper.dump",
    "نيستد_ديف_كلي_دومبير_ينكود": "nested_diff.cli.Dumper.encode",
    "نيستد_ديف_كلي_قائمة_من_دوكومينتس": "nested_diff.cli.ListOfDocuments",
    "نيستد_ديف_كلي_قائمة_من_دوكومينتس_هاندلير": "nested_diff.cli.ListOfDocumentsHandler",
    "نيستد_ديف_كلي_قائمة_من_دوكومينتس_هاندلير_ديف": "nested_diff.cli.ListOfDocumentsHandler.diff",
    "نيستد_ديف_كلي_لودير": "nested_diff.cli.Loader",
    "نيستد_ديف_كلي_لودير_جلب_وبتس": "nested_diff.cli.Loader.get_opts",
    "نيستد_ديف_كلي_لودير_حمّل": "nested_diff.cli.Loader.load",
    "نيستد_ديف_كلي_لودير_ديكود": "nested_diff.cli.Loader.decode",
    "نيستد_ديف_كلي_يامل_دومبير": "nested_diff.cli.YamlDumper",
    "نيستد_ديف_كلي_يامل_دومبير_جلب_وبتس": "nested_diff.cli.YamlDumper.get_opts",
    "نيستد_ديف_كلي_يامل_دومبير_ينكود": "nested_diff.cli.YamlDumper.encode",
    "نيستد_ديف_كلي_يامل_لودير": "nested_diff.cli.YamlLoader",
    "نيستد_ديف_كلي_يامل_لودير_ديكود": "nested_diff.cli.YamlLoader.decode",
    "نيستد_ديف_كلي_يامل_نود": "nested_diff.cli.YamlNode",
    "نيستد_ديف_كلي_يامل_نود_هاندلير": "nested_diff.cli.YamlNodeHandler",
    "نيستد_ديف_كلي_يامل_نود_هاندلير_جينيرات_فورماتيد_ديف": "nested_diff.cli.YamlNodeHandler.generate_formatted_diff",
    "نيستد_ديف_كلي_يامل_نود_هاندلير_ديف": "nested_diff.cli.YamlNodeHandler.diff",
    "نيستد_ديف_كلي_يني_دومبير": "nested_diff.cli.IniDumper",
    "نيستد_ديف_كلي_يني_دومبير_ينكود": "nested_diff.cli.IniDumper.encode",
    "نيستد_ديف_كلي_يني_لودير": "nested_diff.cli.IniLoader",
    "نيستد_ديف_كلي_يني_لودير_ديكود": "nested_diff.cli.IniLoader.decode",
    "نيستد_ديف_مكرر": "nested_diff.Iterator",
    "نيستد_ديف_مكرر_ضبط_هاندلير": "nested_diff.Iterator.set_handler",
    "نيستد_ديف_مكرر_كرر": "nested_diff.Iterator.iterate",
    "نيستد_ديف_هاندليرس_بايتات_هاندلير": "nested_diff.handlers.BytesHandler",
    "نيستد_ديف_هاندليرس_سكالار_هاندلير": "nested_diff.handlers.ScalarHandler",
    "نيستد_ديف_هاندليرس_سكالار_هاندلير_ديف": "nested_diff.handlers.ScalarHandler.diff",
    "نيستد_ديف_هاندليرس_صحيح_هاندلير": "nested_diff.handlers.IntHandler",
    "نيستد_ديف_هاندليرس_صف_هاندلير": "nested_diff.handlers.TupleHandler",
    "نيستد_ديف_هاندليرس_صف_هاندلير_باتش": "nested_diff.handlers.TupleHandler.patch",
    "نيستد_ديف_هاندليرس_صف_هاندلير_ديف": "nested_diff.handlers.TupleHandler.diff",
    "نيستد_ديف_هاندليرس_ضبط_هاندلير": "nested_diff.handlers.SetHandler",
    "نيستد_ديف_هاندليرس_ضبط_هاندلير_باتش": "nested_diff.handlers.SetHandler.patch",
    "نيستد_ديف_هاندليرس_ضبط_هاندلير_جينيرات_فورماتيد_ديف": "nested_diff.handlers.SetHandler.generate_formatted_diff",
    "نيستد_ديف_هاندليرس_ضبط_هاندلير_ديف": "nested_diff.handlers.SetHandler.diff",
    "نيستد_ديف_هاندليرس_عشري_هاندلير": "nested_diff.handlers.FloatHandler",
    "نيستد_ديف_هاندليرس_فروزين_ضبط_هاندلير": "nested_diff.handlers.FrozenSetHandler",
    "نيستد_ديف_هاندليرس_فروزين_ضبط_هاندلير_باتش": "nested_diff.handlers.FrozenSetHandler.patch",
    "نيستد_ديف_هاندليرس_قائمة_هاندلير": "nested_diff.handlers.ListHandler",
    "نيستد_ديف_هاندليرس_قائمة_هاندلير_باتش": "nested_diff.handlers.ListHandler.patch",
    "نيستد_ديف_هاندليرس_قائمة_هاندلير_جينيرات_فورماتيد_ديف": "nested_diff.handlers.ListHandler.generate_formatted_diff",
    "نيستد_ديف_هاندليرس_قائمة_هاندلير_ديف": "nested_diff.handlers.ListHandler.diff",
    "نيستد_ديف_هاندليرس_قائمة_هاندلير_كرر_ديف": "nested_diff.handlers.ListHandler.iterate_diff",
    "نيستد_ديف_هاندليرس_قاموس_هاندلير": "nested_diff.handlers.DictHandler",
    "نيستد_ديف_هاندليرس_قاموس_هاندلير_باتش": "nested_diff.handlers.DictHandler.patch",
    "نيستد_ديف_هاندليرس_قاموس_هاندلير_جينيرات_فورماتيد_ديف": "nested_diff.handlers.DictHandler.generate_formatted_diff",
    "نيستد_ديف_هاندليرس_قاموس_هاندلير_ديف": "nested_diff.handlers.DictHandler.diff",
    "نيستد_ديف_هاندليرس_قاموس_هاندلير_كرر_ديف": "nested_diff.handlers.DictHandler.iterate_diff",
    "نيستد_ديف_هاندليرس_نص_هاندلير": "nested_diff.handlers.StrHandler",
    "نيستد_ديف_هاندليرس_نص_هاندلير_2": "nested_diff.handlers.TextHandler",
    "نيستد_ديف_هاندليرس_نص_هاندلير_باتش": "nested_diff.handlers.TextHandler.patch",
    "نيستد_ديف_هاندليرس_نص_هاندلير_جينيرات_فورماتيد_ديف": "nested_diff.handlers.TextHandler.generate_formatted_diff",
    "نيستد_ديف_هاندليرس_نص_هاندلير_ديف": "nested_diff.handlers.TextHandler.diff",
    "نيستد_ديف_هاندليرس_نوع_هاندلير": "nested_diff.handlers.TypeHandler",
    "نيستد_ديف_هاندليرس_نوع_هاندلير_باتش": "nested_diff.handlers.TypeHandler.patch",
    "نيستد_ديف_هاندليرس_نوع_هاندلير_جينيرات_فورماتيد_ديف": "nested_diff.handlers.TypeHandler.generate_formatted_diff",
    "نيستد_ديف_هاندليرس_نوع_هاندلير_ديف": "nested_diff.handlers.TypeHandler.diff",
    "نيستد_ديف_هاندليرس_نوع_هاندلير_كرر_ديف": "nested_diff.handlers.TypeHandler.iterate_diff",
}

NESTED_DIFF_CONSTS = {
    "نيستد_ديف_باتش_تول_HELP_يبيلوج": "nested_diff.patch_tool.HELP_EPILOG",
    "نيستد_ديف_ديف_تول_HELP_يبيلوج": "nested_diff.diff_tool.HELP_EPILOG",
    "نيستد_ديف_كلي_HELP_يبيلوج": "nested_diff.cli.HELP_EPILOG",
}

IMPORT_MODULES = ['nested_diff', 'nested_diff.cli', 'nested_diff.diff_tool', 'nested_diff.formatters', 'nested_diff.handlers', 'nested_diff.patch_tool']
IMPORT_CHECK = r"(?<![\w.])(?:nested_diff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NESTED_DIFF_HELP = [
    "# nested_diff - مكتبة nested_diff للغة APL",
]

_NESTED_DIFF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nested_diff_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NESTED_DIFF_CONSTS:
        return NESTED_DIFF_CONSTS[word]
    if word in NESTED_DIFF_FUNCS:
        return NESTED_DIFF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NESTED_DIFF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NESTED_DIFF_TOKEN.sub(_nested_diff_replace, text)
