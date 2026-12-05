# مكتبة configurator للغة APL

مكتبة configurator للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `configurator`.

## التثبيت

```
عمار مكتبة تحميل configurator
```

أو من داخل مشروعك:

```apl
استورد configurator
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `configurator`، فلازم تكون متسطبة:

```
pip install configurator
```

## الكلمات اللي بتضيفها

**80 عنصراً عربياً** (الدوال: 80، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كونفيجوراتور_إعداد_إعداد` | `configurator.config.Config` | دالة |
| `كونفيجوراتور_إعداد_إعداد_اسحب` | `configurator.config.Config.pop` | دالة |
| `كونفيجوراتور_إعداد_إعداد_بوش` | `configurator.config.Config.push` | دالة |
| `كونفيجوراتور_إعداد_إعداد_فروم_تدفق` | `configurator.config.Config.from_stream` | دالة |
| `كونفيجوراتور_إعداد_إعداد_فروم_مسار` | `configurator.config.Config.from_path` | دالة |
| `كونفيجوراتور_إعداد_إعداد_فروم_نص` | `configurator.config.Config.from_text` | دالة |
| `كونفيجوراتور_إعداد_إعداد_فروم_ينف` | `configurator.config.Config.from_env` | دالة |
| `كونفيجوراتور_إعداد_إعداد_كلون` | `configurator.config.Config.clone` | دالة |
| `كونفيجوراتور_إعداد_إعداد_ميرج` | `configurator.config.Config.merge` | دالة |
| `كونفيجوراتور_إعداد_بوش_كونتيكست` | `configurator.config.PushContext` | دالة |
| `كونفيجوراتور_باتيرنس_حمّل_ويث_يكستيندس` | `configurator.patterns.load_with_extends` | دالة |
| `كونفيجوراتور_بارسيرس_بارس_خطأ` | `configurator.parsers.ParseError` | دالة |
| `كونفيجوراتور_بارسيرس_بارسيرس` | `configurator.parsers.Parsers` | دالة |
| `كونفيجوراتور_مابينج_حمّل` | `configurator.mapping.load` | دالة |
| `كونفيجوراتور_مابينج_ريكويريد` | `configurator.mapping.required` | دالة |
| `كونفيجوراتور_مابينج_ستور` | `configurator.mapping.store` | دالة |
| `كونفيجوراتور_مابينج_قيمة` | `configurator.mapping.value` | دالة |
| `كونفيجوراتور_مابينج_كونفيرت` | `configurator.mapping.convert` | دالة |
| `كونفيجوراتور_مابينج_يف_سوبليد` | `configurator.mapping.if_supplied` | دالة |
| `كونفيجوراتور_مسار_أدرج_وب` | `configurator.path.InsertOp` | دالة |
| `كونفيجوراتور_مسار_أدرج_وب_ضبط` | `configurator.path.InsertOp.set` | دالة |
| `كونفيجوراتور_مسار_أدرج_وب_نص` | `configurator.path.InsertOp.str` | دالة |
| `كونفيجوراتور_مسار_أدرج_وب_ينسور` | `configurator.path.InsertOp.ensure` | دالة |
| `كونفيجوراتور_مسار_ألحق_وب` | `configurator.path.AppendOp` | دالة |
| `كونفيجوراتور_مسار_ألحق_وب_ضبط` | `configurator.path.AppendOp.set` | دالة |
| `كونفيجوراتور_مسار_ألحق_وب_نص` | `configurator.path.AppendOp.str` | دالة |
| `كونفيجوراتور_مسار_ألحق_وب_ينسور` | `configurator.path.AppendOp.ensure` | دالة |
| `كونفيجوراتور_مسار_اتر_وب` | `configurator.path.AttrOp` | دالة |
| `كونفيجوراتور_مسار_اتر_وب_جلب` | `configurator.path.AttrOp.get` | دالة |
| `كونفيجوراتور_مسار_اتر_وب_ضبط` | `configurator.path.AttrOp.set` | دالة |
| `كونفيجوراتور_مسار_اتر_وب_نص` | `configurator.path.AttrOp.str` | دالة |
| `كونفيجوراتور_مسار_اتر_وب_ينسور` | `configurator.path.AttrOp.ensure` | دالة |
| `كونفيجوراتور_مسار_بارس_نص` | `configurator.path.parse_text` | دالة |
| `كونفيجوراتور_مسار_ريكويريد_وب` | `configurator.path.RequiredOp` | دالة |
| `كونفيجوراتور_مسار_ريكويريد_وب_جلب` | `configurator.path.RequiredOp.get` | دالة |
| `كونفيجوراتور_مسار_ريكويريد_وب_نص` | `configurator.path.RequiredOp.str` | دالة |
| `كونفيجوراتور_مسار_ريكويريد_وب_نوت_بريسينت` | `configurator.path.RequiredOp.not_present` | دالة |
| `كونفيجوراتور_مسار_عنصر_وب` | `configurator.path.ItemOp` | دالة |
| `كونفيجوراتور_مسار_عنصر_وب_جلب` | `configurator.path.ItemOp.get` | دالة |
| `كونفيجوراتور_مسار_عنصر_وب_ضبط` | `configurator.path.ItemOp.set` | دالة |
| `كونفيجوراتور_مسار_عنصر_وب_نص` | `configurator.path.ItemOp.str` | دالة |
| `كونفيجوراتور_مسار_عنصر_وب_ينسور` | `configurator.path.ItemOp.ensure` | دالة |
| `كونفيجوراتور_مسار_قيمة_وب` | `configurator.path.ValueOp` | دالة |
| `كونفيجوراتور_مسار_قيمة_وب_جلب` | `configurator.path.ValueOp.get` | دالة |
| `كونفيجوراتور_مسار_قيمة_وب_نص` | `configurator.path.ValueOp.str` | دالة |
| `كونفيجوراتور_مسار_كونفيرت_وب` | `configurator.path.ConvertOp` | دالة |
| `كونفيجوراتور_مسار_كونفيرت_وب_جلب` | `configurator.path.ConvertOp.get` | دالة |
| `كونفيجوراتور_مسار_كونفيرت_وب_نص` | `configurator.path.ConvertOp.str` | دالة |
| `كونفيجوراتور_مسار_مسار` | `configurator.path.Path` | دالة |
| `كونفيجوراتور_مسار_مسار_أدرج` | `configurator.path.Path.insert` | دالة |
| `كونفيجوراتور_مسار_مسار_ألحق` | `configurator.path.Path.append` | دالة |
| `كونفيجوراتور_مسار_مسار_ميرج` | `configurator.path.Path.merge` | دالة |
| `كونفيجوراتور_مسار_ميرج_وب` | `configurator.path.MergeOp` | دالة |
| `كونفيجوراتور_مسار_ميرج_وب_ضبط` | `configurator.path.MergeOp.set` | دالة |
| `كونفيجوراتور_مسار_ميرج_وب_نص` | `configurator.path.MergeOp.str` | دالة |
| `كونفيجوراتور_مسار_ميرج_وب_ينسور` | `configurator.path.MergeOp.ensure` | دالة |
| `كونفيجوراتور_مسار_نص_وب` | `configurator.path.TextOp` | دالة |
| `كونفيجوراتور_مسار_نص_وب_جلب` | `configurator.path.TextOp.get` | دالة |
| `كونفيجوراتور_مسار_نص_وب_ضبط` | `configurator.path.TextOp.set` | دالة |
| `كونفيجوراتور_مسار_نص_وب_نص` | `configurator.path.TextOp.str` | دالة |
| `كونفيجوراتور_مسار_نص_وب_ينسور` | `configurator.path.TextOp.ensure` | دالة |
| `كونفيجوراتور_مسار_نوت_بريسينت` | `configurator.path.NotPresent` | دالة |
| `كونفيجوراتور_مسار_وب` | `configurator.path.Op` | دالة |
| `كونفيجوراتور_مسار_وب_جلب` | `configurator.path.Op.get` | دالة |
| `كونفيجوراتور_مسار_وب_ضبط` | `configurator.path.Op.set` | دالة |
| `كونفيجوراتور_مسار_وب_نوت_بريسينت` | `configurator.path.Op.not_present` | دالة |
| `كونفيجوراتور_مسار_وب_ينسور` | `configurator.path.Op.ensure` | دالة |
| `كونفيجوراتور_مسار_يف_سوبليد_وب` | `configurator.path.IfSuppliedOp` | دالة |
| `كونفيجوراتور_مسار_يف_سوبليد_وب_جلب` | `configurator.path.IfSuppliedOp.get` | دالة |
| `كونفيجوراتور_مسار_يف_سوبليد_وب_نص` | `configurator.path.IfSuppliedOp.str` | دالة |
| `كونفيجوراتور_ميرج_ميرج_قائمة` | `configurator.merge.merge_list` | دالة |
| `كونفيجوراتور_ميرج_ميرج_قاموس` | `configurator.merge.merge_dict` | دالة |
| `كونفيجوراتور_ميرج_ميرج_كونتيكست` | `configurator.merge.MergeContext` | دالة |
| `كونفيجوراتور_ميرج_ميرج_كونتيكست_ميرج` | `configurator.merge.MergeContext.merge` | دالة |
| `كونفيجوراتور_ميرج_ميرجيبل_قاموس` | `configurator.merge.MergeableDict` | دالة |
| `كونفيجوراتور_نود_إعداد_نود` | `configurator.node.ConfigNode` | دالة |
| `كونفيجوراتور_نود_إعداد_نود_جلب` | `configurator.node.ConfigNode.get` | دالة |
| `كونفيجوراتور_نود_إعداد_نود_ضبط` | `configurator.node.ConfigNode.set` | دالة |
| `كونفيجوراتور_نود_إعداد_نود_عناصر` | `configurator.node.ConfigNode.items` | دالة |
| `كونفيجوراتور_نود_إعداد_نود_نود` | `configurator.node.ConfigNode.node` | دالة |
