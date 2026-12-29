Last updated: 2026-12-06

# مكتبة json_five للغة APL

مكتبة json5 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `json5`.

## التثبيت

```
عمار مكتبة تحميل json_five
```

أو من داخل مشروعك:

```apl
استورد json5
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `json5`، فلازم تكون متسطبة:

```
pip install json-five
```

## الكلمات اللي بتضيفها

**207 عنصراً عربياً** (الدوال: 189، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسون_5_بارسير_JSON_بارسير` | `json5.parser.JSONParser` | دالة |
| `جسون_5_بارسير_JSON_بارسير_أول_اري_قيمة` | `json5.parser.JSONParser.first_array_value` | دالة |
| `جسون_5_بارسير_JSON_بارسير_أول_مفتاح_قيمة_زوج` | `json5.parser.JSONParser.first_key_value_pair` | دالة |
| `جسون_5_بارسير_JSON_بارسير_اري_ديليميتير_سين` | `json5.parser.JSONParser.array_delimiter_seen` | دالة |
| `جسون_5_بارسير_JSON_بارسير_اري_قيم` | `json5.parser.JSONParser.array_values` | دالة |
| `جسون_5_بارسير_JSON_بارسير_اري_قيمة_سين` | `json5.parser.JSONParser.array_value_seen` | دالة |
| `جسون_5_بارسير_JSON_بارسير_بارس` | `json5.parser.JSONParser.parse` | دالة |
| `جسون_5_بارسير_JSON_بارسير_بولين` | `json5.parser.JSONParser.boolean` | دالة |
| `جسون_5_بارسير_JSON_بارسير_جسون_اري` | `json5.parser.JSONParser.json_array` | دالة |
| `جسون_5_بارسير_JSON_بارسير_جسون_وبجيكت` | `json5.parser.JSONParser.json_object` | دالة |
| `جسون_5_بارسير_JSON_بارسير_خطأ` | `json5.parser.JSONParser.error` | دالة |
| `جسون_5_بارسير_JSON_بارسير_داوبل_كوتيد_نص` | `json5.parser.JSONParser.double_quoted_string` | دالة |
| `جسون_5_بارسير_JSON_بارسير_رقم` | `json5.parser.JSONParser.number` | دالة |
| `جسون_5_بارسير_JSON_بارسير_سوبسيكوينت_اري_قيمة` | `json5.parser.JSONParser.subsequent_array_value` | دالة |
| `جسون_5_بارسير_JSON_بارسير_سوبسيكوينت_مفتاح_قيمة_زوج` | `json5.parser.JSONParser.subsequent_key_value_pair` | دالة |
| `جسون_5_بارسير_JSON_بارسير_سين_ربراك` | `json5.parser.JSONParser.seen_RBRACE` | دالة |
| `جسون_5_بارسير_JSON_بارسير_سين_ربراكيت` | `json5.parser.JSONParser.seen_RBRACKET` | دالة |
| `جسون_5_بارسير_JSON_بارسير_سين_كولون` | `json5.parser.JSONParser.seen_colon` | دالة |
| `جسون_5_بارسير_JSON_بارسير_سين_لبراك` | `json5.parser.JSONParser.seen_LBRACE` | دالة |
| `جسون_5_بارسير_JSON_بارسير_سين_لبراكيت` | `json5.parser.JSONParser.seen_LBRACKET` | دالة |
| `جسون_5_بارسير_JSON_بارسير_سين_مفتاح` | `json5.parser.JSONParser.seen_key` | دالة |
| `جسون_5_بارسير_JSON_بارسير_سينجل_كوتيد_نص` | `json5.parser.JSONParser.single_quoted_string` | دالة |
| `جسون_5_بارسير_JSON_بارسير_قيمة` | `json5.parser.JSONParser.value` | دالة |
| `جسون_5_بارسير_JSON_بارسير_كومينت` | `json5.parser.JSONParser.comment` | دالة |
| `جسون_5_بارسير_JSON_بارسير_مفتاح` | `json5.parser.JSONParser.key` | دالة |
| `جسون_5_بارسير_JSON_بارسير_مفتاح_قيمة_أزواج` | `json5.parser.JSONParser.key_value_pairs` | دالة |
| `جسون_5_بارسير_JSON_بارسير_نص` | `json5.parser.JSONParser.string` | دالة |
| `جسون_5_بارسير_JSON_بارسير_نص_2` | `json5.parser.JSONParser.text` | دالة |
| `جسون_5_بارسير_JSON_بارسير_نول` | `json5.parser.JSONParser.null` | دالة |
| `جسون_5_بارسير_JSON_بارسير_وبجيكت_ديليميتير_سين` | `json5.parser.JSONParser.object_delimiter_seen` | دالة |
| `جسون_5_بارسير_JSON_بارسير_وبجيكت_قيمة_سين` | `json5.parser.JSONParser.object_value_seen` | دالة |
| `جسون_5_بارسير_JSON_بارسير_وسك` | `json5.parser.JSONParser.wsc` | دالة |
| `جسون_5_بارسير_JSON_بارسير_يدينتيفير` | `json5.parser.JSONParser.identifier` | دالة |
| `جسون_5_بارسير_T_WSC_برودوكتيون` | `json5.parser.T_WSCProduction` | دالة |
| `جسون_5_بارسير_T_أول_اري_قيمة_برودوكتيون` | `json5.parser.T_FirstArrayValueProduction` | دالة |
| `جسون_5_بارسير_T_أول_مفتاح_قيمة_زوج_برودوكتيون` | `json5.parser.T_FirstKeyValuePairProduction` | دالة |
| `جسون_5_بارسير_T_أي_برودوكتيون` | `json5.parser.T_AnyProduction` | دالة |
| `جسون_5_بارسير_T_اري_قيم_برودوكتيون` | `json5.parser.T_ArrayValuesProduction` | دالة |
| `جسون_5_بارسير_T_توكين_شريحة` | `json5.parser.T_TokenSlice` | دالة |
| `جسون_5_بارسير_T_جسون_اري_برودوكتيون` | `json5.parser.T_JsonArrayProduction` | دالة |
| `جسون_5_بارسير_T_جسون_وبجيكت_برودوكتيون` | `json5.parser.T_JsonObjectProduction` | دالة |
| `جسون_5_بارسير_T_رقم_برودوكتيون` | `json5.parser.T_NumberProduction` | دالة |
| `جسون_5_بارسير_T_سوبسيكوينت_اري_قيمة_برودوكتيون` | `json5.parser.T_SubsequentArrayValueProduction` | دالة |
| `جسون_5_بارسير_T_قيمة_برودوكتيون` | `json5.parser.T_ValueProduction` | دالة |
| `جسون_5_بارسير_T_قيمة_رقم_برودوكتيون` | `json5.parser.T_ValueNumberProduction` | دالة |
| `جسون_5_بارسير_T_كومينت_برودوكتيون` | `json5.parser.T_CommentProduction` | دالة |
| `جسون_5_بارسير_T_مفتاح_برودوكتيون` | `json5.parser.T_KeyProduction` | دالة |
| `جسون_5_بارسير_T_مفتاح_قيمة_أزواج_برودوكتيون` | `json5.parser.T_KeyValuePairsProduction` | دالة |
| `جسون_5_بارسير_T_نص_برودوكتيون` | `json5.parser.T_StringProduction` | دالة |
| `جسون_5_بارسير_T_نص_برودوكتيون_2` | `json5.parser.T_TextProduction` | دالة |
| `جسون_5_بارسير_T_نص_توكين_برودوكتيون` | `json5.parser.T_StringTokenProduction` | دالة |
| `جسون_5_بارسير_T_يدينتيفير_برودوكتيون` | `json5.parser.T_IdentifierProduction` | دالة |
| `جسون_5_بارسير_T_يكسبونينت_نوتاتيون_برودوكتيون` | `json5.parser.T_ExponentNotationProduction` | دالة |
| `جسون_5_بارسير_بارس_توكينس` | `json5.parser.parse_tokens` | دالة |
| `جسون_5_بارسير_بارس_ساورك` | `json5.parser.parse_source` | دالة |
| `جسون_5_بارسير_ريبلاك_يسكاب_ليتيرالس` | `json5.parser.replace_escape_literals` | دالة |
| `جسون_5_بارسير_سوبسيكوينت_مفتاح_قيمة_زوج_برودوكتيون` | `json5.parser.SubsequentKeyValuePairProduction` | دالة |
| `جسون_5_بارسير_كويت_سلي_لوجير` | `json5.parser.QuietSlyLogger` | دالة |
| `جسون_5_بارسير_كويت_سلي_لوجير_ديبوج` | `json5.parser.QuietSlyLogger.debug` | دالة |
| `جسون_5_بارسير_كويت_سلي_لوجير_معلومات` | `json5.parser.QuietSlyLogger.info` | دالة |
| `جسون_5_بارسير_كويت_سلي_لوجير_وارنينج` | `json5.parser.QuietSlyLogger.warning` | دالة |
| `جسون_5_بارسير_لاتين_ونيكود_يسكاب_ريبلاك` | `json5.parser.latin_unicode_escape_replace` | دالة |
| `جسون_5_بارسير_ونيكود_يسكاب_ريبلاك` | `json5.parser.unicode_escape_replace` | دالة |
| `جسون_5_توكينيزير_JSON_5_توكين` | `json5.tokenizer.JSON5Token` | دالة |
| `جسون_5_توكينيزير_JSON_ليكسير` | `json5.tokenizer.JSONLexer` | دالة |
| `جسون_5_توكينيزير_JSON_ليكسير_BLOCK_كومينت` | `json5.tokenizer.JSONLexer.BLOCK_COMMENT` | دالة |
| `جسون_5_توكينيزير_JSON_ليكسير_توكينيز` | `json5.tokenizer.JSONLexer.tokenize` | دالة |
| `جسون_5_توكينيزير_JSON_ليكسير_خطأ` | `json5.tokenizer.JSONLexer.error` | دالة |
| `جسون_5_توكينيزير_JSON_ليكسير_داوبل_QUOTE_نص` | `json5.tokenizer.JSONLexer.DOUBLE_QUOTE_STRING` | دالة |
| `جسون_5_توكينيزير_JSON_ليكسير_سينجل_QUOTE_نص` | `json5.tokenizer.JSONLexer.SINGLE_QUOTE_STRING` | دالة |
| `جسون_5_توكينيزير_JSON_ليكسير_وهيتيسباك` | `json5.tokenizer.JSONLexer.WHITESPACE` | دالة |
| `جسون_5_توكينيزير_توكينيز` | `json5.tokenizer.tokenize` | دالة |
| `جسون_5_توكينيزير_معكوس_ينوميرات` | `json5.tokenizer.reversed_enumerate` | دالة |
| `جسون_5_دومبير_أساس_دومبير` | `json5.dumper.BaseDumper` | دالة |
| `جسون_5_دومبير_أساس_دومبير_فرّغ` | `json5.dumper.BaseDumper.dump` | دالة |
| `جسون_5_دومبير_افتراضي_دومبير` | `json5.dumper.DefaultDumper` | دالة |
| `جسون_5_دومبير_افتراضي_دومبير_صحيح_إلى_جسون` | `json5.dumper.DefaultDumper.int_to_json` | دالة |
| `جسون_5_دومبير_افتراضي_دومبير_عشري_إلى_جسون` | `json5.dumper.DefaultDumper.float_to_json` | دالة |
| `جسون_5_دومبير_افتراضي_دومبير_فرّغ` | `json5.dumper.DefaultDumper.dump` | دالة |
| `جسون_5_دومبير_افتراضي_دومبير_قائمة_إلى_جسون` | `json5.dumper.DefaultDumper.list_to_json` | دالة |
| `جسون_5_دومبير_افتراضي_دومبير_قاموس_إلى_جسون` | `json5.dumper.DefaultDumper.dict_to_json` | دالة |
| `جسون_5_دومبير_افتراضي_دومبير_لاشيء_إلى_جسون` | `json5.dumper.DefaultDumper.none_to_json` | دالة |
| `جسون_5_دومبير_افتراضي_دومبير_منطقي_إلى_جسون` | `json5.dumper.DefaultDumper.bool_to_json` | دالة |
| `جسون_5_دومبير_افتراضي_دومبير_نص_إلى_جسون` | `json5.dumper.DefaultDumper.str_to_json` | دالة |
| `جسون_5_دومبير_افتراضي_دومبير_يدينتيفير_إلى_جسون` | `json5.dumper.DefaultDumper.identifier_to_json` | دالة |
| `جسون_5_دومبير_دومبس` | `json5.dumper.dumps` | دالة |
| `جسون_5_دومبير_فرّغ` | `json5.dumper.dump` | دالة |
| `جسون_5_دومبير_موديل_دومبير` | `json5.dumper.ModelDumper` | دالة |
| `جسون_5_دومبير_موديل_دومبير_بروسيس_ليدينج_وسك` | `json5.dumper.ModelDumper.process_leading_wsc` | دالة |
| `جسون_5_دومبير_موديل_دومبير_بروسيس_وسك_بعد` | `json5.dumper.ModelDumper.process_wsc_after` | دالة |
| `جسون_5_دومبير_موديل_دومبير_بروسيس_وسك_قبل` | `json5.dumper.ModelDumper.process_wsc_before` | دالة |
| `جسون_5_دومبير_موديل_دومبير_بلوك_كومينت_إلى_جسون` | `json5.dumper.ModelDumper.block_comment_to_json` | دالة |
| `جسون_5_دومبير_موديل_دومبير_بولين_إلى_جسون` | `json5.dumper.ModelDumper.boolean_to_json` | دالة |
| `جسون_5_دومبير_موديل_دومبير_تريلينج_فاصلة_إلى_جسون` | `json5.dumper.ModelDumper.trailing_comma_to_json` | دالة |
| `جسون_5_دومبير_موديل_دومبير_جسون_اري_إلى_جسون` | `json5.dumper.ModelDumper.json_array_to_json` | دالة |
| `جسون_5_دومبير_موديل_دومبير_جسون_موديل_إلى_جسون` | `json5.dumper.ModelDumper.json_model_to_json` | دالة |
| `جسون_5_دومبير_موديل_دومبير_جسون_وبجيكت_إلى_جسون` | `json5.dumper.ModelDumper.json_object_to_json` | دالة |
| `جسون_5_دومبير_موديل_دومبير_سطر_كومينت_إلى_جسون` | `json5.dumper.ModelDumper.line_comment_to_json` | دالة |
| `جسون_5_دومبير_موديل_دومبير_عشري_إلى_جسون` | `json5.dumper.ModelDumper.float_to_json` | دالة |
| `جسون_5_دومبير_موديل_دومبير_فرّغ` | `json5.dumper.ModelDumper.dump` | دالة |
| `جسون_5_دومبير_موديل_دومبير_نان_إلى_جسون` | `json5.dumper.ModelDumper.nan_to_json` | دالة |
| `جسون_5_دومبير_موديل_دومبير_نص_إلى_جسون` | `json5.dumper.ModelDumper.string_to_json` | دالة |
| `جسون_5_دومبير_موديل_دومبير_نول_إلى_جسون` | `json5.dumper.ModelDumper.null_to_json` | دالة |
| `جسون_5_دومبير_موديل_دومبير_وناري_إلى_جسون` | `json5.dumper.ModelDumper.unary_to_json` | دالة |
| `جسون_5_دومبير_موديل_دومبير_يدينتيفير_إلى_جسون` | `json5.dumper.ModelDumper.identifier_to_json` | دالة |
| `جسون_5_دومبير_موديل_دومبير_ينتيجير_إلى_جسون` | `json5.dumper.ModelDumper.integer_to_json` | دالة |
| `جسون_5_دومبير_موديل_دومبير_ينفينيتي_إلى_جسون` | `json5.dumper.ModelDumper.infinity_to_json` | دالة |
| `جسون_5_دومبير_موديليز` | `json5.dumper.modelize` | دالة |
| `جسون_5_دومبير_موديليزير` | `json5.dumper.Modelizer` | دالة |
| `جسون_5_دومبير_موديليزير_صحيح_إلى_موديل` | `json5.dumper.Modelizer.int_to_model` | دالة |
| `جسون_5_دومبير_موديليزير_عشري_إلى_موديل` | `json5.dumper.Modelizer.float_to_model` | دالة |
| `جسون_5_دومبير_موديليزير_قائمة_إلى_موديل` | `json5.dumper.Modelizer.list_to_model` | دالة |
| `جسون_5_دومبير_موديليزير_قاموس_إلى_موديل` | `json5.dumper.Modelizer.dict_to_model` | دالة |
| `جسون_5_دومبير_موديليزير_لاشيء_إلى_موديل` | `json5.dumper.Modelizer.none_to_model` | دالة |
| `جسون_5_دومبير_موديليزير_منطقي_إلى_موديل` | `json5.dumper.Modelizer.bool_to_model` | دالة |
| `جسون_5_دومبير_موديليزير_موديليز` | `json5.dumper.Modelizer.modelize` | دالة |
| `جسون_5_دومبير_موديليزير_نص_إلى_موديل` | `json5.dumper.Modelizer.str_to_model` | دالة |
| `جسون_5_دومبير_ينفيرونمينت` | `json5.dumper.Environment` | دالة |
| `جسون_5_دومبير_ينفيرونمينت_اكتب` | `json5.dumper.Environment.write` | دالة |
| `جسون_5_لودير_افتراضي_لودير` | `json5.loader.DefaultLoader` | دالة |
| `جسون_5_لودير_افتراضي_لودير_بولين_إلى_بيثون` | `json5.loader.DefaultLoader.boolean_to_python` | دالة |
| `جسون_5_لودير_افتراضي_لودير_جسون_اري_إلى_بيثون` | `json5.loader.DefaultLoader.json_array_to_python` | دالة |
| `جسون_5_لودير_افتراضي_لودير_جسون_موديل_إلى_بيثون` | `json5.loader.DefaultLoader.json_model_to_python` | دالة |
| `جسون_5_لودير_افتراضي_لودير_جسون_وبجيكت_إلى_بيثون` | `json5.loader.DefaultLoader.json_object_to_python` | دالة |
| `جسون_5_لودير_افتراضي_لودير_حمّل` | `json5.loader.DefaultLoader.load` | دالة |
| `جسون_5_لودير_افتراضي_لودير_عشري_إلى_بيثون` | `json5.loader.DefaultLoader.float_to_python` | دالة |
| `جسون_5_لودير_افتراضي_لودير_كومينت_ور_وهيتيسباك_إلى_بيثون` | `json5.loader.DefaultLoader.comment_or_whitespace_to_python` | دالة |
| `جسون_5_لودير_افتراضي_لودير_نان_إلى_بيثون` | `json5.loader.DefaultLoader.nan_to_python` | دالة |
| `جسون_5_لودير_افتراضي_لودير_نص_إلى_بيثون` | `json5.loader.DefaultLoader.string_to_python` | دالة |
| `جسون_5_لودير_افتراضي_لودير_نول_إلى_بيثون` | `json5.loader.DefaultLoader.null_to_python` | دالة |
| `جسون_5_لودير_افتراضي_لودير_وناري_إلى_بيثون` | `json5.loader.DefaultLoader.unary_to_python` | دالة |
| `جسون_5_لودير_افتراضي_لودير_يدينتيفير_إلى_بيثون` | `json5.loader.DefaultLoader.identifier_to_python` | دالة |
| `جسون_5_لودير_افتراضي_لودير_ينتيجير_إلى_بيثون` | `json5.loader.DefaultLoader.integer_to_python` | دالة |
| `جسون_5_لودير_افتراضي_لودير_ينف_إلى_بيثون` | `json5.loader.DefaultLoader.inf_to_python` | دالة |
| `جسون_5_لودير_جسون_يدينتيفير` | `json5.loader.JsonIdentifier` | دالة |
| `جسون_5_لودير_حمّل` | `json5.loader.load` | دالة |
| `جسون_5_لودير_لودس` | `json5.loader.loads` | دالة |
| `جسون_5_لودير_لودير_أساس` | `json5.loader.LoaderBase` | دالة |
| `جسون_5_لودير_لودير_أساس_حمّل` | `json5.loader.LoaderBase.load` | دالة |
| `جسون_5_لودير_موديل_لودير` | `json5.loader.ModelLoader` | دالة |
| `جسون_5_لودير_موديل_لودير_حمّل` | `json5.loader.ModelLoader.load` | دالة |
| `جسون_5_لودير_ينفيرونمينت` | `json5.loader.Environment` | دالة |
| `جسون_5_ليب_JSON_5_ينكودير` | `json5.lib.JSON5Encoder` | دالة |
| `جسون_5_ليب_JSON_5_ينكودير_افتراضي` | `json5.lib.JSON5Encoder.default` | دالة |
| `جسون_5_ليب_JSON_5_ينكودير_هل_ريسيرفيد_كلمة` | `json5.lib.JSON5Encoder.is_reserved_word` | دالة |
| `جسون_5_ليب_JSON_5_ينكودير_هل_يدينتيفير` | `json5.lib.JSON5Encoder.is_identifier` | دالة |
| `جسون_5_ليب_JSON_5_ينكودير_ينكود` | `json5.lib.JSON5Encoder.encode` | دالة |
| `جسون_5_ليب_بارس` | `json5.lib.parse` | دالة |
| `جسون_5_ليب_حمّل` | `json5.lib.load` | دالة |
| `جسون_5_ليب_دومبس` | `json5.lib.dumps` | دالة |
| `جسون_5_ليب_فرّغ` | `json5.lib.dump` | دالة |
| `جسون_5_ليب_كوت_ستيل` | `json5.lib.QuoteStyle` | دالة |
| `جسون_5_ليب_لودس` | `json5.lib.loads` | دالة |
| `جسون_5_موديل_JSON_اري` | `json5.model.JSONArray` | دالة |
| `جسون_5_موديل_JSON_نص` | `json5.model.JSONText` | دالة |
| `جسون_5_موديل_JSON_وبجيكت` | `json5.model.JSONObject` | دالة |
| `جسون_5_موديل_بلوك_كومينت` | `json5.model.BlockComment` | دالة |
| `جسون_5_موديل_بولين_ليتيرال` | `json5.model.BooleanLiteral` | دالة |
| `جسون_5_موديل_تريلينج_فاصلة` | `json5.model.TrailingComma` | دالة |
| `جسون_5_موديل_تكرار_تشيلد_نوديس` | `json5.model.iter_child_nodes` | دالة |
| `جسون_5_موديل_تكرار_فيلدس` | `json5.model.iter_fields` | دالة |
| `جسون_5_موديل_داوبل_كوتيد_نص` | `json5.model.DoubleQuotedString` | دالة |
| `جسون_5_موديل_رقم` | `json5.model.Number` | دالة |
| `جسون_5_موديل_سطر_كومينت` | `json5.model.LineComment` | دالة |
| `جسون_5_موديل_سينجل_كوتيد_نص` | `json5.model.SingleQuotedString` | دالة |
| `جسون_5_موديل_عشري` | `json5.model.Float` | دالة |
| `جسون_5_موديل_قيمة` | `json5.model.Value` | دالة |
| `جسون_5_موديل_كومينت` | `json5.model.Comment` | دالة |
| `جسون_5_موديل_مفتاح` | `json5.model.Key` | دالة |
| `جسون_5_موديل_مفتاح_قيمة_زوج` | `json5.model.KeyValuePair` | دالة |
| `جسون_5_موديل_نا_N` | `json5.model.NaN` | دالة |
| `جسون_5_موديل_نص` | `json5.model.String` | دالة |
| `جسون_5_موديل_نود` | `json5.model.Node` | دالة |
| `جسون_5_موديل_نول_ليتيرال` | `json5.model.NullLiteral` | دالة |
| `جسون_5_موديل_والك` | `json5.model.walk` | دالة |
| `جسون_5_موديل_وناري_وب` | `json5.model.UnaryOp` | دالة |
| `جسون_5_موديل_يدينتيفير` | `json5.model.Identifier` | دالة |
| `جسون_5_موديل_ينتيجير` | `json5.model.Integer` | دالة |
| `جسون_5_موديل_ينفينيتي` | `json5.model.Infinity` | دالة |
| `جسون_5_هوست_هوست` | `json5.host.Host` | دالة |
| `جسون_5_هوست_هوست_اربط` | `json5.host.Host.join` | دالة |
| `جسون_5_هوست_هوست_اقرأ_نص_ملف` | `json5.host.Host.read_text_file` | دالة |
| `جسون_5_هوست_هوست_اكتب_نص_ملف` | `json5.host.Host.write_text_file` | دالة |
| `جسون_5_هوست_هوست_برينت` | `json5.host.Host.print` | دالة |
| `جسون_5_هوست_هوست_تشدير` | `json5.host.Host.chdir` | دالة |
| `جسون_5_هوست_هوست_جيتكود` | `json5.host.Host.getcwd` | دالة |
| `جسون_5_هوست_هوست_رمتري` | `json5.host.Host.rmtree` | دالة |
| `جسون_5_هوست_هوست_مكدتيمب` | `json5.host.Host.mkdtemp` | دالة |
| `جسون_5_وتيلس_JSON_5_ديكود_خطأ` | `json5.utils.JSON5DecodeError` | دالة |
| `جسون_5_توكينيزير_JSON_ليكسير_COLON` | `json5.tokenizer.JSONLexer.COLON` | ثابت |
| `جسون_5_توكينيزير_JSON_ليكسير_COMMA` | `json5.tokenizer.JSONLexer.COMMA` | ثابت |
| `جسون_5_توكينيزير_JSON_ليكسير_FLOAT` | `json5.tokenizer.JSONLexer.FLOAT` | ثابت |
| `جسون_5_توكينيزير_JSON_ليكسير_LINE_كومينت` | `json5.tokenizer.JSONLexer.LINE_COMMENT` | ثابت |
| `جسون_5_توكينيزير_JSON_ليكسير_MINUS` | `json5.tokenizer.JSONLexer.MINUS` | ثابت |
| `جسون_5_توكينيزير_JSON_ليكسير_NAME` | `json5.tokenizer.JSONLexer.NAME` | ثابت |
| `جسون_5_توكينيزير_JSON_ليكسير_OCTAL` | `json5.tokenizer.JSONLexer.OCTAL` | ثابت |
| `جسون_5_توكينيزير_JSON_ليكسير_PLUS` | `json5.tokenizer.JSONLexer.PLUS` | ثابت |
| `جسون_5_توكينيزير_JSON_ليكسير_ربراك` | `json5.tokenizer.JSONLexer.RBRACE` | ثابت |
| `جسون_5_توكينيزير_JSON_ليكسير_ربراكيت` | `json5.tokenizer.JSONLexer.RBRACKET` | ثابت |
| `جسون_5_توكينيزير_JSON_ليكسير_لبراك` | `json5.tokenizer.JSONLexer.LBRACE` | ثابت |
| `جسون_5_توكينيزير_JSON_ليكسير_لبراكيت` | `json5.tokenizer.JSONLexer.LBRACKET` | ثابت |
| `جسون_5_توكينيزير_JSON_ليكسير_هيكساديسيمال` | `json5.tokenizer.JSONLexer.HEXADECIMAL` | ثابت |
| `جسون_5_توكينيزير_JSON_ليكسير_ونتيرميناتيد_داوبل_QUOTE_نص` | `json5.tokenizer.JSONLexer.UNTERMINATED_DOUBLE_QUOTE_STRING` | ثابت |
| `جسون_5_توكينيزير_JSON_ليكسير_ونتيرميناتيد_سينجل_QUOTE_نص` | `json5.tokenizer.JSONLexer.UNTERMINATED_SINGLE_QUOTE_STRING` | ثابت |
| `جسون_5_توكينيزير_JSON_ليكسير_يكسبونينت` | `json5.tokenizer.JSONLexer.EXPONENT` | ثابت |
| `جسون_5_توكينيزير_JSON_ليكسير_ينتيجير` | `json5.tokenizer.JSONLexer.INTEGER` | ثابت |
| `جسون_5_فيرسيون_فيرسيون` | `json5.version.VERSION` | ثابت |
