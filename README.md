Last updated: 2026-12-18

# مكتبة nested_diff للغة APL

مكتبة nested_diff للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nested_diff`.

## التثبيت

```
عمار مكتبة تحميل nested_diff
```

أو من داخل مشروعك:

```apl
استورد nested_diff
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nested_diff`، فلازم تكون متسطبة:

```
pip install nested-diff
```

## الكلمات اللي بتضيفها

**134 عنصراً عربياً** (الدوال: 131، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نيستد_ديف_باتش` | `nested_diff.patch` | دالة |
| `نيستد_ديف_باتش_تول_اب` | `nested_diff.patch_tool.App` | دالة |
| `نيستد_ديف_باتش_تول_اب_باتش` | `nested_diff.patch_tool.App.patch` | دالة |
| `نيستد_ديف_باتش_تول_اب_جلب_بوسيتيونال_ارجس_بارسير` | `nested_diff.patch_tool.App.get_positional_args_parser` | دالة |
| `نيستد_ديف_باتش_تول_اب_جلب_دومبير` | `nested_diff.patch_tool.App.get_dumper` | دالة |
| `نيستد_ديف_باتش_تول_اب_شغّل` | `nested_diff.patch_tool.App.run` | دالة |
| `نيستد_ديف_باتشير` | `nested_diff.Patcher` | دالة |
| `نيستد_ديف_باتشير_باتش` | `nested_diff.Patcher.patch` | دالة |
| `نيستد_ديف_باتشير_ضبط_هاندلير` | `nested_diff.Patcher.set_handler` | دالة |
| `نيستد_ديف_ديف` | `nested_diff.diff` | دالة |
| `نيستد_ديف_ديف_تول_اب` | `nested_diff.diff_tool.App` | دالة |
| `نيستد_ديف_ديف_تول_اب_جلب_بوسيتيونال_ارجس_بارسير` | `nested_diff.diff_tool.App.get_positional_args_parser` | دالة |
| `نيستد_ديف_ديف_تول_اب_جلب_دومبير` | `nested_diff.diff_tool.App.get_dumper` | دالة |
| `نيستد_ديف_ديف_تول_اب_جلب_وبتيونال_ارجس_بارسير` | `nested_diff.diff_tool.App.get_optional_args_parser` | دالة |
| `نيستد_ديف_ديف_تول_اب_جينيرات_ديفس` | `nested_diff.diff_tool.App.generate_diffs` | دالة |
| `نيستد_ديف_ديف_تول_اب_ديف` | `nested_diff.diff_tool.App.diff` | دالة |
| `نيستد_ديف_ديف_تول_اب_شغّل` | `nested_diff.diff_tool.App.run` | دالة |
| `نيستد_ديف_ديف_تول_فورماتير_دومبير` | `nested_diff.diff_tool.FormatterDumper` | دالة |
| `نيستد_ديف_ديف_تول_فورماتير_دومبير_جلب_فورماتير_كلاس` | `nested_diff.diff_tool.FormatterDumper.get_formatter_class` | دالة |
| `نيستد_ديف_ديف_تول_فورماتير_دومبير_جلب_وبتس` | `nested_diff.diff_tool.FormatterDumper.get_opts` | دالة |
| `نيستد_ديف_ديف_تول_فورماتير_دومبير_ينكود` | `nested_diff.diff_tool.FormatterDumper.encode` | دالة |
| `نيستد_ديف_ديفير` | `nested_diff.Differ` | دالة |
| `نيستد_ديف_ديفير_ديف` | `nested_diff.Differ.diff` | دالة |
| `نيستد_ديف_ديفير_ضبط_هاندلير` | `nested_diff.Differ.set_handler` | دالة |
| `نيستد_ديف_فورماتيرس_تيرم_فورماتير` | `nested_diff.formatters.TermFormatter` | دالة |
| `نيستد_ديف_فورماتيرس_تيرم_فورماتير_جلب_ديف_هيدير` | `nested_diff.formatters.TermFormatter.get_diff_header` | دالة |
| `نيستد_ديف_فورماتيرس_مجرد_فورماتير` | `nested_diff.formatters.AbstractFormatter` | دالة |
| `نيستد_ديف_فورماتيرس_مجرد_فورماتير_ضبط_هاندلير` | `nested_diff.formatters.AbstractFormatter.set_handler` | دالة |
| `نيستد_ديف_فورماتيرس_مجرد_فورماتير_فورمات` | `nested_diff.formatters.AbstractFormatter.format` | دالة |
| `نيستد_ديف_فورماتيرس_نص_فورماتير` | `nested_diff.formatters.TextFormatter` | دالة |
| `نيستد_ديف_فورماتيرس_نص_فورماتير_جلب_ديف_هيدير` | `nested_diff.formatters.TextFormatter.get_diff_header` | دالة |
| `نيستد_ديف_فورماتيرس_نص_فورماتير_جينيرات_ديف` | `nested_diff.formatters.TextFormatter.generate_diff` | دالة |
| `نيستد_ديف_فورماتيرس_نص_فورماتير_جينيرات_قيمة` | `nested_diff.formatters.TextFormatter.generate_value` | دالة |
| `نيستد_ديف_فورماتيرس_نص_فورماتير_جينيرات_مفتاح` | `nested_diff.formatters.TextFormatter.generate_key` | دالة |
| `نيستد_ديف_فورماتيرس_نص_فورماتير_جينيرات_نص` | `nested_diff.formatters.TextFormatter.generate_string` | دالة |
| `نيستد_ديف_فورماتيرس_نص_فورماتير_فورمات_قيمة` | `nested_diff.formatters.TextFormatter.format_value` | دالة |
| `نيستد_ديف_فورماتيرس_نص_فورماتير_فورمات_مفتاح` | `nested_diff.formatters.TextFormatter.format_key` | دالة |
| `نيستد_ديف_فورماتيرس_نص_فورماتير_فورمات_نص` | `nested_diff.formatters.TextFormatter.format_string` | دالة |
| `نيستد_ديف_فورماتيرس_هتمل_فورماتير` | `nested_diff.formatters.HtmlFormatter` | دالة |
| `نيستد_ديف_فورماتيرس_هتمل_فورماتير_جلب_باج_فوتير` | `nested_diff.formatters.HtmlFormatter.get_page_footer` | دالة |
| `نيستد_ديف_فورماتيرس_هتمل_فورماتير_جلب_باج_هيدير` | `nested_diff.formatters.HtmlFormatter.get_page_header` | دالة |
| `نيستد_ديف_فورماتيرس_هتمل_فورماتير_جلب_ديف_هيدير` | `nested_diff.formatters.HtmlFormatter.get_diff_header` | دالة |
| `نيستد_ديف_فورماتيرس_هتمل_فورماتير_جلب_سكريبت` | `nested_diff.formatters.HtmlFormatter.get_script` | دالة |
| `نيستد_ديف_فورماتيرس_هتمل_فورماتير_جلب_كس` | `nested_diff.formatters.HtmlFormatter.get_css` | دالة |
| `نيستد_ديف_فورماتيرس_هتمل_فورماتير_فورمات_قيمة` | `nested_diff.formatters.HtmlFormatter.format_value` | دالة |
| `نيستد_ديف_فورماتيرس_هتمل_فورماتير_فورمات_مفتاح` | `nested_diff.formatters.HtmlFormatter.format_key` | دالة |
| `نيستد_ديف_فورماتيرس_هتمل_فورماتير_فورمات_نص` | `nested_diff.formatters.HtmlFormatter.format_string` | دالة |
| `نيستد_ديف_كلي_اب` | `nested_diff.cli.App` | دالة |
| `نيستد_ديف_كلي_اب_جلب_ارجبارسير` | `nested_diff.cli.App.get_argparser` | دالة |
| `نيستد_ديف_كلي_اب_جلب_بوسيتيونال_ارجس_بارسير` | `nested_diff.cli.App.get_positional_args_parser` | دالة |
| `نيستد_ديف_كلي_اب_جلب_دومبير` | `nested_diff.cli.App.get_dumper` | دالة |
| `نيستد_ديف_كلي_اب_جلب_لودير` | `nested_diff.cli.App.get_loader` | دالة |
| `نيستد_ديف_كلي_اب_جلب_وبتيونال_ارجس_بارسير` | `nested_diff.cli.App.get_optional_args_parser` | دالة |
| `نيستد_ديف_كلي_اب_جويس_فمت` | `nested_diff.cli.App.guess_fmt` | دالة |
| `نيستد_ديف_كلي_اب_حمّل` | `nested_diff.cli.App.load` | دالة |
| `نيستد_ديف_كلي_اب_شغّل` | `nested_diff.cli.App.run` | دالة |
| `نيستد_ديف_كلي_اب_كلي` | `nested_diff.cli.App.cli` | دالة |
| `نيستد_ديف_كلي_اب_وفيريد_يكسيبثوك` | `nested_diff.cli.App.override_excepthook` | دالة |
| `نيستد_ديف_كلي_برينت_دومبير` | `nested_diff.cli.PprintDumper` | دالة |
| `نيستد_ديف_كلي_برينت_دومبير_جلب_وبتس` | `nested_diff.cli.PprintDumper.get_opts` | دالة |
| `نيستد_ديف_كلي_برينت_دومبير_ينكود` | `nested_diff.cli.PprintDumper.encode` | دالة |
| `نيستد_ديف_كلي_تومل_دومبير` | `nested_diff.cli.TomlDumper` | دالة |
| `نيستد_ديف_كلي_تومل_دومبير_ينكود` | `nested_diff.cli.TomlDumper.encode` | دالة |
| `نيستد_ديف_كلي_تومل_لودير` | `nested_diff.cli.TomlLoader` | دالة |
| `نيستد_ديف_كلي_تومل_لودير_ديكود` | `nested_diff.cli.TomlLoader.decode` | دالة |
| `نيستد_ديف_كلي_جسون_دومبير` | `nested_diff.cli.JsonDumper` | دالة |
| `نيستد_ديف_كلي_جسون_دومبير_جلب_وبتس` | `nested_diff.cli.JsonDumper.get_opts` | دالة |
| `نيستد_ديف_كلي_جسون_دومبير_ينكود` | `nested_diff.cli.JsonDumper.encode` | دالة |
| `نيستد_ديف_كلي_جسون_لودير` | `nested_diff.cli.JsonLoader` | دالة |
| `نيستد_ديف_كلي_جسون_لودير_ديكود` | `nested_diff.cli.JsonLoader.decode` | دالة |
| `نيستد_ديف_كلي_دومبير` | `nested_diff.cli.Dumper` | دالة |
| `نيستد_ديف_كلي_دومبير_جلب_وبتس` | `nested_diff.cli.Dumper.get_opts` | دالة |
| `نيستد_ديف_كلي_دومبير_فرّغ` | `nested_diff.cli.Dumper.dump` | دالة |
| `نيستد_ديف_كلي_دومبير_ينكود` | `nested_diff.cli.Dumper.encode` | دالة |
| `نيستد_ديف_كلي_قائمة_من_دوكومينتس` | `nested_diff.cli.ListOfDocuments` | دالة |
| `نيستد_ديف_كلي_قائمة_من_دوكومينتس_هاندلير` | `nested_diff.cli.ListOfDocumentsHandler` | دالة |
| `نيستد_ديف_كلي_قائمة_من_دوكومينتس_هاندلير_ديف` | `nested_diff.cli.ListOfDocumentsHandler.diff` | دالة |
| `نيستد_ديف_كلي_لودير` | `nested_diff.cli.Loader` | دالة |
| `نيستد_ديف_كلي_لودير_جلب_وبتس` | `nested_diff.cli.Loader.get_opts` | دالة |
| `نيستد_ديف_كلي_لودير_حمّل` | `nested_diff.cli.Loader.load` | دالة |
| `نيستد_ديف_كلي_لودير_ديكود` | `nested_diff.cli.Loader.decode` | دالة |
| `نيستد_ديف_كلي_يامل_دومبير` | `nested_diff.cli.YamlDumper` | دالة |
| `نيستد_ديف_كلي_يامل_دومبير_جلب_وبتس` | `nested_diff.cli.YamlDumper.get_opts` | دالة |
| `نيستد_ديف_كلي_يامل_دومبير_ينكود` | `nested_diff.cli.YamlDumper.encode` | دالة |
| `نيستد_ديف_كلي_يامل_لودير` | `nested_diff.cli.YamlLoader` | دالة |
| `نيستد_ديف_كلي_يامل_لودير_ديكود` | `nested_diff.cli.YamlLoader.decode` | دالة |
| `نيستد_ديف_كلي_يامل_نود` | `nested_diff.cli.YamlNode` | دالة |
| `نيستد_ديف_كلي_يامل_نود_هاندلير` | `nested_diff.cli.YamlNodeHandler` | دالة |
| `نيستد_ديف_كلي_يامل_نود_هاندلير_جينيرات_فورماتيد_ديف` | `nested_diff.cli.YamlNodeHandler.generate_formatted_diff` | دالة |
| `نيستد_ديف_كلي_يامل_نود_هاندلير_ديف` | `nested_diff.cli.YamlNodeHandler.diff` | دالة |
| `نيستد_ديف_كلي_يني_دومبير` | `nested_diff.cli.IniDumper` | دالة |
| `نيستد_ديف_كلي_يني_دومبير_ينكود` | `nested_diff.cli.IniDumper.encode` | دالة |
| `نيستد_ديف_كلي_يني_لودير` | `nested_diff.cli.IniLoader` | دالة |
| `نيستد_ديف_كلي_يني_لودير_ديكود` | `nested_diff.cli.IniLoader.decode` | دالة |
| `نيستد_ديف_مكرر` | `nested_diff.Iterator` | دالة |
| `نيستد_ديف_مكرر_ضبط_هاندلير` | `nested_diff.Iterator.set_handler` | دالة |
| `نيستد_ديف_مكرر_كرر` | `nested_diff.Iterator.iterate` | دالة |
| `نيستد_ديف_هاندليرس_بايتات_هاندلير` | `nested_diff.handlers.BytesHandler` | دالة |
| `نيستد_ديف_هاندليرس_سكالار_هاندلير` | `nested_diff.handlers.ScalarHandler` | دالة |
| `نيستد_ديف_هاندليرس_سكالار_هاندلير_ديف` | `nested_diff.handlers.ScalarHandler.diff` | دالة |
| `نيستد_ديف_هاندليرس_صحيح_هاندلير` | `nested_diff.handlers.IntHandler` | دالة |
| `نيستد_ديف_هاندليرس_صف_هاندلير` | `nested_diff.handlers.TupleHandler` | دالة |
| `نيستد_ديف_هاندليرس_صف_هاندلير_باتش` | `nested_diff.handlers.TupleHandler.patch` | دالة |
| `نيستد_ديف_هاندليرس_صف_هاندلير_ديف` | `nested_diff.handlers.TupleHandler.diff` | دالة |
| `نيستد_ديف_هاندليرس_ضبط_هاندلير` | `nested_diff.handlers.SetHandler` | دالة |
| `نيستد_ديف_هاندليرس_ضبط_هاندلير_باتش` | `nested_diff.handlers.SetHandler.patch` | دالة |
| `نيستد_ديف_هاندليرس_ضبط_هاندلير_جينيرات_فورماتيد_ديف` | `nested_diff.handlers.SetHandler.generate_formatted_diff` | دالة |
| `نيستد_ديف_هاندليرس_ضبط_هاندلير_ديف` | `nested_diff.handlers.SetHandler.diff` | دالة |
| `نيستد_ديف_هاندليرس_عشري_هاندلير` | `nested_diff.handlers.FloatHandler` | دالة |
| `نيستد_ديف_هاندليرس_فروزين_ضبط_هاندلير` | `nested_diff.handlers.FrozenSetHandler` | دالة |
| `نيستد_ديف_هاندليرس_فروزين_ضبط_هاندلير_باتش` | `nested_diff.handlers.FrozenSetHandler.patch` | دالة |
| `نيستد_ديف_هاندليرس_قائمة_هاندلير` | `nested_diff.handlers.ListHandler` | دالة |
| `نيستد_ديف_هاندليرس_قائمة_هاندلير_باتش` | `nested_diff.handlers.ListHandler.patch` | دالة |
| `نيستد_ديف_هاندليرس_قائمة_هاندلير_جينيرات_فورماتيد_ديف` | `nested_diff.handlers.ListHandler.generate_formatted_diff` | دالة |
| `نيستد_ديف_هاندليرس_قائمة_هاندلير_ديف` | `nested_diff.handlers.ListHandler.diff` | دالة |
| `نيستد_ديف_هاندليرس_قائمة_هاندلير_كرر_ديف` | `nested_diff.handlers.ListHandler.iterate_diff` | دالة |
| `نيستد_ديف_هاندليرس_قاموس_هاندلير` | `nested_diff.handlers.DictHandler` | دالة |
| `نيستد_ديف_هاندليرس_قاموس_هاندلير_باتش` | `nested_diff.handlers.DictHandler.patch` | دالة |
| `نيستد_ديف_هاندليرس_قاموس_هاندلير_جينيرات_فورماتيد_ديف` | `nested_diff.handlers.DictHandler.generate_formatted_diff` | دالة |
| `نيستد_ديف_هاندليرس_قاموس_هاندلير_ديف` | `nested_diff.handlers.DictHandler.diff` | دالة |
| `نيستد_ديف_هاندليرس_قاموس_هاندلير_كرر_ديف` | `nested_diff.handlers.DictHandler.iterate_diff` | دالة |
| `نيستد_ديف_هاندليرس_نص_هاندلير` | `nested_diff.handlers.StrHandler` | دالة |
| `نيستد_ديف_هاندليرس_نص_هاندلير_2` | `nested_diff.handlers.TextHandler` | دالة |
| `نيستد_ديف_هاندليرس_نص_هاندلير_باتش` | `nested_diff.handlers.TextHandler.patch` | دالة |
| `نيستد_ديف_هاندليرس_نص_هاندلير_جينيرات_فورماتيد_ديف` | `nested_diff.handlers.TextHandler.generate_formatted_diff` | دالة |
| `نيستد_ديف_هاندليرس_نص_هاندلير_ديف` | `nested_diff.handlers.TextHandler.diff` | دالة |
| `نيستد_ديف_هاندليرس_نوع_هاندلير` | `nested_diff.handlers.TypeHandler` | دالة |
| `نيستد_ديف_هاندليرس_نوع_هاندلير_باتش` | `nested_diff.handlers.TypeHandler.patch` | دالة |
| `نيستد_ديف_هاندليرس_نوع_هاندلير_جينيرات_فورماتيد_ديف` | `nested_diff.handlers.TypeHandler.generate_formatted_diff` | دالة |
| `نيستد_ديف_هاندليرس_نوع_هاندلير_ديف` | `nested_diff.handlers.TypeHandler.diff` | دالة |
| `نيستد_ديف_هاندليرس_نوع_هاندلير_كرر_ديف` | `nested_diff.handlers.TypeHandler.iterate_diff` | دالة |
| `نيستد_ديف_باتش_تول_HELP_يبيلوج` | `nested_diff.patch_tool.HELP_EPILOG` | ثابت |
| `نيستد_ديف_ديف_تول_HELP_يبيلوج` | `nested_diff.diff_tool.HELP_EPILOG` | ثابت |
| `نيستد_ديف_كلي_HELP_يبيلوج` | `nested_diff.cli.HELP_EPILOG` | ثابت |
