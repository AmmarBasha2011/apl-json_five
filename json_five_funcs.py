"""مولّد تلقائياً — مكتبة json_five لـ APL.

مكتبة json5 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json5، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSON_FIVE_FUNCS = {
    "جسون_5_بارسير_JSON_بارسير": "json5.parser.JSONParser",
    "جسون_5_بارسير_JSON_بارسير_أول_اري_قيمة": "json5.parser.JSONParser.first_array_value",
    "جسون_5_بارسير_JSON_بارسير_أول_مفتاح_قيمة_زوج": "json5.parser.JSONParser.first_key_value_pair",
    "جسون_5_بارسير_JSON_بارسير_اري_ديليميتير_سين": "json5.parser.JSONParser.array_delimiter_seen",
    "جسون_5_بارسير_JSON_بارسير_اري_قيم": "json5.parser.JSONParser.array_values",
    "جسون_5_بارسير_JSON_بارسير_اري_قيمة_سين": "json5.parser.JSONParser.array_value_seen",
    "جسون_5_بارسير_JSON_بارسير_بارس": "json5.parser.JSONParser.parse",
    "جسون_5_بارسير_JSON_بارسير_بولين": "json5.parser.JSONParser.boolean",
    "جسون_5_بارسير_JSON_بارسير_جسون_اري": "json5.parser.JSONParser.json_array",
    "جسون_5_بارسير_JSON_بارسير_جسون_وبجيكت": "json5.parser.JSONParser.json_object",
    "جسون_5_بارسير_JSON_بارسير_خطأ": "json5.parser.JSONParser.error",
    "جسون_5_بارسير_JSON_بارسير_داوبل_كوتيد_نص": "json5.parser.JSONParser.double_quoted_string",
    "جسون_5_بارسير_JSON_بارسير_رقم": "json5.parser.JSONParser.number",
    "جسون_5_بارسير_JSON_بارسير_سوبسيكوينت_اري_قيمة": "json5.parser.JSONParser.subsequent_array_value",
    "جسون_5_بارسير_JSON_بارسير_سوبسيكوينت_مفتاح_قيمة_زوج": "json5.parser.JSONParser.subsequent_key_value_pair",
    "جسون_5_بارسير_JSON_بارسير_سين_ربراك": "json5.parser.JSONParser.seen_RBRACE",
    "جسون_5_بارسير_JSON_بارسير_سين_ربراكيت": "json5.parser.JSONParser.seen_RBRACKET",
    "جسون_5_بارسير_JSON_بارسير_سين_كولون": "json5.parser.JSONParser.seen_colon",
    "جسون_5_بارسير_JSON_بارسير_سين_لبراك": "json5.parser.JSONParser.seen_LBRACE",
    "جسون_5_بارسير_JSON_بارسير_سين_لبراكيت": "json5.parser.JSONParser.seen_LBRACKET",
    "جسون_5_بارسير_JSON_بارسير_سين_مفتاح": "json5.parser.JSONParser.seen_key",
    "جسون_5_بارسير_JSON_بارسير_سينجل_كوتيد_نص": "json5.parser.JSONParser.single_quoted_string",
    "جسون_5_بارسير_JSON_بارسير_قيمة": "json5.parser.JSONParser.value",
    "جسون_5_بارسير_JSON_بارسير_كومينت": "json5.parser.JSONParser.comment",
    "جسون_5_بارسير_JSON_بارسير_مفتاح": "json5.parser.JSONParser.key",
    "جسون_5_بارسير_JSON_بارسير_مفتاح_قيمة_أزواج": "json5.parser.JSONParser.key_value_pairs",
    "جسون_5_بارسير_JSON_بارسير_نص": "json5.parser.JSONParser.string",
    "جسون_5_بارسير_JSON_بارسير_نص_2": "json5.parser.JSONParser.text",
    "جسون_5_بارسير_JSON_بارسير_نول": "json5.parser.JSONParser.null",
    "جسون_5_بارسير_JSON_بارسير_وبجيكت_ديليميتير_سين": "json5.parser.JSONParser.object_delimiter_seen",
    "جسون_5_بارسير_JSON_بارسير_وبجيكت_قيمة_سين": "json5.parser.JSONParser.object_value_seen",
    "جسون_5_بارسير_JSON_بارسير_وسك": "json5.parser.JSONParser.wsc",
    "جسون_5_بارسير_JSON_بارسير_يدينتيفير": "json5.parser.JSONParser.identifier",
    "جسون_5_بارسير_T_WSC_برودوكتيون": "json5.parser.T_WSCProduction",
    "جسون_5_بارسير_T_أول_اري_قيمة_برودوكتيون": "json5.parser.T_FirstArrayValueProduction",
    "جسون_5_بارسير_T_أول_مفتاح_قيمة_زوج_برودوكتيون": "json5.parser.T_FirstKeyValuePairProduction",
    "جسون_5_بارسير_T_أي_برودوكتيون": "json5.parser.T_AnyProduction",
    "جسون_5_بارسير_T_اري_قيم_برودوكتيون": "json5.parser.T_ArrayValuesProduction",
    "جسون_5_بارسير_T_توكين_شريحة": "json5.parser.T_TokenSlice",
    "جسون_5_بارسير_T_جسون_اري_برودوكتيون": "json5.parser.T_JsonArrayProduction",
    "جسون_5_بارسير_T_جسون_وبجيكت_برودوكتيون": "json5.parser.T_JsonObjectProduction",
    "جسون_5_بارسير_T_رقم_برودوكتيون": "json5.parser.T_NumberProduction",
    "جسون_5_بارسير_T_سوبسيكوينت_اري_قيمة_برودوكتيون": "json5.parser.T_SubsequentArrayValueProduction",
    "جسون_5_بارسير_T_قيمة_برودوكتيون": "json5.parser.T_ValueProduction",
    "جسون_5_بارسير_T_قيمة_رقم_برودوكتيون": "json5.parser.T_ValueNumberProduction",
    "جسون_5_بارسير_T_كومينت_برودوكتيون": "json5.parser.T_CommentProduction",
    "جسون_5_بارسير_T_مفتاح_برودوكتيون": "json5.parser.T_KeyProduction",
    "جسون_5_بارسير_T_مفتاح_قيمة_أزواج_برودوكتيون": "json5.parser.T_KeyValuePairsProduction",
    "جسون_5_بارسير_T_نص_برودوكتيون": "json5.parser.T_StringProduction",
    "جسون_5_بارسير_T_نص_برودوكتيون_2": "json5.parser.T_TextProduction",
    "جسون_5_بارسير_T_نص_توكين_برودوكتيون": "json5.parser.T_StringTokenProduction",
    "جسون_5_بارسير_T_يدينتيفير_برودوكتيون": "json5.parser.T_IdentifierProduction",
    "جسون_5_بارسير_T_يكسبونينت_نوتاتيون_برودوكتيون": "json5.parser.T_ExponentNotationProduction",
    "جسون_5_بارسير_بارس_توكينس": "json5.parser.parse_tokens",
    "جسون_5_بارسير_بارس_ساورك": "json5.parser.parse_source",
    "جسون_5_بارسير_ريبلاك_يسكاب_ليتيرالس": "json5.parser.replace_escape_literals",
    "جسون_5_بارسير_سوبسيكوينت_مفتاح_قيمة_زوج_برودوكتيون": "json5.parser.SubsequentKeyValuePairProduction",
    "جسون_5_بارسير_كويت_سلي_لوجير": "json5.parser.QuietSlyLogger",
    "جسون_5_بارسير_كويت_سلي_لوجير_ديبوج": "json5.parser.QuietSlyLogger.debug",
    "جسون_5_بارسير_كويت_سلي_لوجير_معلومات": "json5.parser.QuietSlyLogger.info",
    "جسون_5_بارسير_كويت_سلي_لوجير_وارنينج": "json5.parser.QuietSlyLogger.warning",
    "جسون_5_بارسير_لاتين_ونيكود_يسكاب_ريبلاك": "json5.parser.latin_unicode_escape_replace",
    "جسون_5_بارسير_ونيكود_يسكاب_ريبلاك": "json5.parser.unicode_escape_replace",
    "جسون_5_توكينيزير_JSON_5_توكين": "json5.tokenizer.JSON5Token",
    "جسون_5_توكينيزير_JSON_ليكسير": "json5.tokenizer.JSONLexer",
    "جسون_5_توكينيزير_JSON_ليكسير_BLOCK_كومينت": "json5.tokenizer.JSONLexer.BLOCK_COMMENT",
    "جسون_5_توكينيزير_JSON_ليكسير_توكينيز": "json5.tokenizer.JSONLexer.tokenize",
    "جسون_5_توكينيزير_JSON_ليكسير_خطأ": "json5.tokenizer.JSONLexer.error",
    "جسون_5_توكينيزير_JSON_ليكسير_داوبل_QUOTE_نص": "json5.tokenizer.JSONLexer.DOUBLE_QUOTE_STRING",
    "جسون_5_توكينيزير_JSON_ليكسير_سينجل_QUOTE_نص": "json5.tokenizer.JSONLexer.SINGLE_QUOTE_STRING",
    "جسون_5_توكينيزير_JSON_ليكسير_وهيتيسباك": "json5.tokenizer.JSONLexer.WHITESPACE",
    "جسون_5_توكينيزير_توكينيز": "json5.tokenizer.tokenize",
    "جسون_5_توكينيزير_معكوس_ينوميرات": "json5.tokenizer.reversed_enumerate",
    "جسون_5_دومبير_أساس_دومبير": "json5.dumper.BaseDumper",
    "جسون_5_دومبير_أساس_دومبير_فرّغ": "json5.dumper.BaseDumper.dump",
    "جسون_5_دومبير_افتراضي_دومبير": "json5.dumper.DefaultDumper",
    "جسون_5_دومبير_افتراضي_دومبير_صحيح_إلى_جسون": "json5.dumper.DefaultDumper.int_to_json",
    "جسون_5_دومبير_افتراضي_دومبير_عشري_إلى_جسون": "json5.dumper.DefaultDumper.float_to_json",
    "جسون_5_دومبير_افتراضي_دومبير_فرّغ": "json5.dumper.DefaultDumper.dump",
    "جسون_5_دومبير_افتراضي_دومبير_قائمة_إلى_جسون": "json5.dumper.DefaultDumper.list_to_json",
    "جسون_5_دومبير_افتراضي_دومبير_قاموس_إلى_جسون": "json5.dumper.DefaultDumper.dict_to_json",
    "جسون_5_دومبير_افتراضي_دومبير_لاشيء_إلى_جسون": "json5.dumper.DefaultDumper.none_to_json",
    "جسون_5_دومبير_افتراضي_دومبير_منطقي_إلى_جسون": "json5.dumper.DefaultDumper.bool_to_json",
    "جسون_5_دومبير_افتراضي_دومبير_نص_إلى_جسون": "json5.dumper.DefaultDumper.str_to_json",
    "جسون_5_دومبير_افتراضي_دومبير_يدينتيفير_إلى_جسون": "json5.dumper.DefaultDumper.identifier_to_json",
    "جسون_5_دومبير_دومبس": "json5.dumper.dumps",
    "جسون_5_دومبير_فرّغ": "json5.dumper.dump",
    "جسون_5_دومبير_موديل_دومبير": "json5.dumper.ModelDumper",
    "جسون_5_دومبير_موديل_دومبير_بروسيس_ليدينج_وسك": "json5.dumper.ModelDumper.process_leading_wsc",
    "جسون_5_دومبير_موديل_دومبير_بروسيس_وسك_بعد": "json5.dumper.ModelDumper.process_wsc_after",
    "جسون_5_دومبير_موديل_دومبير_بروسيس_وسك_قبل": "json5.dumper.ModelDumper.process_wsc_before",
    "جسون_5_دومبير_موديل_دومبير_بلوك_كومينت_إلى_جسون": "json5.dumper.ModelDumper.block_comment_to_json",
    "جسون_5_دومبير_موديل_دومبير_بولين_إلى_جسون": "json5.dumper.ModelDumper.boolean_to_json",
    "جسون_5_دومبير_موديل_دومبير_تريلينج_فاصلة_إلى_جسون": "json5.dumper.ModelDumper.trailing_comma_to_json",
    "جسون_5_دومبير_موديل_دومبير_جسون_اري_إلى_جسون": "json5.dumper.ModelDumper.json_array_to_json",
    "جسون_5_دومبير_موديل_دومبير_جسون_موديل_إلى_جسون": "json5.dumper.ModelDumper.json_model_to_json",
    "جسون_5_دومبير_موديل_دومبير_جسون_وبجيكت_إلى_جسون": "json5.dumper.ModelDumper.json_object_to_json",
    "جسون_5_دومبير_موديل_دومبير_سطر_كومينت_إلى_جسون": "json5.dumper.ModelDumper.line_comment_to_json",
    "جسون_5_دومبير_موديل_دومبير_عشري_إلى_جسون": "json5.dumper.ModelDumper.float_to_json",
    "جسون_5_دومبير_موديل_دومبير_فرّغ": "json5.dumper.ModelDumper.dump",
    "جسون_5_دومبير_موديل_دومبير_نان_إلى_جسون": "json5.dumper.ModelDumper.nan_to_json",
    "جسون_5_دومبير_موديل_دومبير_نص_إلى_جسون": "json5.dumper.ModelDumper.string_to_json",
    "جسون_5_دومبير_موديل_دومبير_نول_إلى_جسون": "json5.dumper.ModelDumper.null_to_json",
    "جسون_5_دومبير_موديل_دومبير_وناري_إلى_جسون": "json5.dumper.ModelDumper.unary_to_json",
    "جسون_5_دومبير_موديل_دومبير_يدينتيفير_إلى_جسون": "json5.dumper.ModelDumper.identifier_to_json",
    "جسون_5_دومبير_موديل_دومبير_ينتيجير_إلى_جسون": "json5.dumper.ModelDumper.integer_to_json",
    "جسون_5_دومبير_موديل_دومبير_ينفينيتي_إلى_جسون": "json5.dumper.ModelDumper.infinity_to_json",
    "جسون_5_دومبير_موديليز": "json5.dumper.modelize",
    "جسون_5_دومبير_موديليزير": "json5.dumper.Modelizer",
    "جسون_5_دومبير_موديليزير_صحيح_إلى_موديل": "json5.dumper.Modelizer.int_to_model",
    "جسون_5_دومبير_موديليزير_عشري_إلى_موديل": "json5.dumper.Modelizer.float_to_model",
    "جسون_5_دومبير_موديليزير_قائمة_إلى_موديل": "json5.dumper.Modelizer.list_to_model",
    "جسون_5_دومبير_موديليزير_قاموس_إلى_موديل": "json5.dumper.Modelizer.dict_to_model",
    "جسون_5_دومبير_موديليزير_لاشيء_إلى_موديل": "json5.dumper.Modelizer.none_to_model",
    "جسون_5_دومبير_موديليزير_منطقي_إلى_موديل": "json5.dumper.Modelizer.bool_to_model",
    "جسون_5_دومبير_موديليزير_موديليز": "json5.dumper.Modelizer.modelize",
    "جسون_5_دومبير_موديليزير_نص_إلى_موديل": "json5.dumper.Modelizer.str_to_model",
    "جسون_5_دومبير_ينفيرونمينت": "json5.dumper.Environment",
    "جسون_5_دومبير_ينفيرونمينت_اكتب": "json5.dumper.Environment.write",
    "جسون_5_لودير_افتراضي_لودير": "json5.loader.DefaultLoader",
    "جسون_5_لودير_افتراضي_لودير_بولين_إلى_بيثون": "json5.loader.DefaultLoader.boolean_to_python",
    "جسون_5_لودير_افتراضي_لودير_جسون_اري_إلى_بيثون": "json5.loader.DefaultLoader.json_array_to_python",
    "جسون_5_لودير_افتراضي_لودير_جسون_موديل_إلى_بيثون": "json5.loader.DefaultLoader.json_model_to_python",
    "جسون_5_لودير_افتراضي_لودير_جسون_وبجيكت_إلى_بيثون": "json5.loader.DefaultLoader.json_object_to_python",
    "جسون_5_لودير_افتراضي_لودير_حمّل": "json5.loader.DefaultLoader.load",
    "جسون_5_لودير_افتراضي_لودير_عشري_إلى_بيثون": "json5.loader.DefaultLoader.float_to_python",
    "جسون_5_لودير_افتراضي_لودير_كومينت_ور_وهيتيسباك_إلى_بيثون": "json5.loader.DefaultLoader.comment_or_whitespace_to_python",
    "جسون_5_لودير_افتراضي_لودير_نان_إلى_بيثون": "json5.loader.DefaultLoader.nan_to_python",
    "جسون_5_لودير_افتراضي_لودير_نص_إلى_بيثون": "json5.loader.DefaultLoader.string_to_python",
    "جسون_5_لودير_افتراضي_لودير_نول_إلى_بيثون": "json5.loader.DefaultLoader.null_to_python",
    "جسون_5_لودير_افتراضي_لودير_وناري_إلى_بيثون": "json5.loader.DefaultLoader.unary_to_python",
    "جسون_5_لودير_افتراضي_لودير_يدينتيفير_إلى_بيثون": "json5.loader.DefaultLoader.identifier_to_python",
    "جسون_5_لودير_افتراضي_لودير_ينتيجير_إلى_بيثون": "json5.loader.DefaultLoader.integer_to_python",
    "جسون_5_لودير_افتراضي_لودير_ينف_إلى_بيثون": "json5.loader.DefaultLoader.inf_to_python",
    "جسون_5_لودير_جسون_يدينتيفير": "json5.loader.JsonIdentifier",
    "جسون_5_لودير_حمّل": "json5.loader.load",
    "جسون_5_لودير_لودس": "json5.loader.loads",
    "جسون_5_لودير_لودير_أساس": "json5.loader.LoaderBase",
    "جسون_5_لودير_لودير_أساس_حمّل": "json5.loader.LoaderBase.load",
    "جسون_5_لودير_موديل_لودير": "json5.loader.ModelLoader",
    "جسون_5_لودير_موديل_لودير_حمّل": "json5.loader.ModelLoader.load",
    "جسون_5_لودير_ينفيرونمينت": "json5.loader.Environment",
    "جسون_5_ليب_JSON_5_ينكودير": "json5.lib.JSON5Encoder",
    "جسون_5_ليب_JSON_5_ينكودير_افتراضي": "json5.lib.JSON5Encoder.default",
    "جسون_5_ليب_JSON_5_ينكودير_هل_ريسيرفيد_كلمة": "json5.lib.JSON5Encoder.is_reserved_word",
    "جسون_5_ليب_JSON_5_ينكودير_هل_يدينتيفير": "json5.lib.JSON5Encoder.is_identifier",
    "جسون_5_ليب_JSON_5_ينكودير_ينكود": "json5.lib.JSON5Encoder.encode",
    "جسون_5_ليب_بارس": "json5.lib.parse",
    "جسون_5_ليب_حمّل": "json5.lib.load",
    "جسون_5_ليب_دومبس": "json5.lib.dumps",
    "جسون_5_ليب_فرّغ": "json5.lib.dump",
    "جسون_5_ليب_كوت_ستيل": "json5.lib.QuoteStyle",
    "جسون_5_ليب_لودس": "json5.lib.loads",
    "جسون_5_موديل_JSON_اري": "json5.model.JSONArray",
    "جسون_5_موديل_JSON_نص": "json5.model.JSONText",
    "جسون_5_موديل_JSON_وبجيكت": "json5.model.JSONObject",
    "جسون_5_موديل_بلوك_كومينت": "json5.model.BlockComment",
    "جسون_5_موديل_بولين_ليتيرال": "json5.model.BooleanLiteral",
    "جسون_5_موديل_تريلينج_فاصلة": "json5.model.TrailingComma",
    "جسون_5_موديل_تكرار_تشيلد_نوديس": "json5.model.iter_child_nodes",
    "جسون_5_موديل_تكرار_فيلدس": "json5.model.iter_fields",
    "جسون_5_موديل_داوبل_كوتيد_نص": "json5.model.DoubleQuotedString",
    "جسون_5_موديل_رقم": "json5.model.Number",
    "جسون_5_موديل_سطر_كومينت": "json5.model.LineComment",
    "جسون_5_موديل_سينجل_كوتيد_نص": "json5.model.SingleQuotedString",
    "جسون_5_موديل_عشري": "json5.model.Float",
    "جسون_5_موديل_قيمة": "json5.model.Value",
    "جسون_5_موديل_كومينت": "json5.model.Comment",
    "جسون_5_موديل_مفتاح": "json5.model.Key",
    "جسون_5_موديل_مفتاح_قيمة_زوج": "json5.model.KeyValuePair",
    "جسون_5_موديل_نا_N": "json5.model.NaN",
    "جسون_5_موديل_نص": "json5.model.String",
    "جسون_5_موديل_نود": "json5.model.Node",
    "جسون_5_موديل_نول_ليتيرال": "json5.model.NullLiteral",
    "جسون_5_موديل_والك": "json5.model.walk",
    "جسون_5_موديل_وناري_وب": "json5.model.UnaryOp",
    "جسون_5_موديل_يدينتيفير": "json5.model.Identifier",
    "جسون_5_موديل_ينتيجير": "json5.model.Integer",
    "جسون_5_موديل_ينفينيتي": "json5.model.Infinity",
    "جسون_5_هوست_هوست": "json5.host.Host",
    "جسون_5_هوست_هوست_اربط": "json5.host.Host.join",
    "جسون_5_هوست_هوست_اقرأ_نص_ملف": "json5.host.Host.read_text_file",
    "جسون_5_هوست_هوست_اكتب_نص_ملف": "json5.host.Host.write_text_file",
    "جسون_5_هوست_هوست_برينت": "json5.host.Host.print",
    "جسون_5_هوست_هوست_تشدير": "json5.host.Host.chdir",
    "جسون_5_هوست_هوست_جيتكود": "json5.host.Host.getcwd",
    "جسون_5_هوست_هوست_رمتري": "json5.host.Host.rmtree",
    "جسون_5_هوست_هوست_مكدتيمب": "json5.host.Host.mkdtemp",
    "جسون_5_وتيلس_JSON_5_ديكود_خطأ": "json5.utils.JSON5DecodeError",
}

JSON_FIVE_CONSTS = {
    "جسون_5_توكينيزير_JSON_ليكسير_COLON": "json5.tokenizer.JSONLexer.COLON",
    "جسون_5_توكينيزير_JSON_ليكسير_COMMA": "json5.tokenizer.JSONLexer.COMMA",
    "جسون_5_توكينيزير_JSON_ليكسير_FLOAT": "json5.tokenizer.JSONLexer.FLOAT",
    "جسون_5_توكينيزير_JSON_ليكسير_LINE_كومينت": "json5.tokenizer.JSONLexer.LINE_COMMENT",
    "جسون_5_توكينيزير_JSON_ليكسير_MINUS": "json5.tokenizer.JSONLexer.MINUS",
    "جسون_5_توكينيزير_JSON_ليكسير_NAME": "json5.tokenizer.JSONLexer.NAME",
    "جسون_5_توكينيزير_JSON_ليكسير_OCTAL": "json5.tokenizer.JSONLexer.OCTAL",
    "جسون_5_توكينيزير_JSON_ليكسير_PLUS": "json5.tokenizer.JSONLexer.PLUS",
    "جسون_5_توكينيزير_JSON_ليكسير_ربراك": "json5.tokenizer.JSONLexer.RBRACE",
    "جسون_5_توكينيزير_JSON_ليكسير_ربراكيت": "json5.tokenizer.JSONLexer.RBRACKET",
    "جسون_5_توكينيزير_JSON_ليكسير_لبراك": "json5.tokenizer.JSONLexer.LBRACE",
    "جسون_5_توكينيزير_JSON_ليكسير_لبراكيت": "json5.tokenizer.JSONLexer.LBRACKET",
    "جسون_5_توكينيزير_JSON_ليكسير_هيكساديسيمال": "json5.tokenizer.JSONLexer.HEXADECIMAL",
    "جسون_5_توكينيزير_JSON_ليكسير_ونتيرميناتيد_داوبل_QUOTE_نص": "json5.tokenizer.JSONLexer.UNTERMINATED_DOUBLE_QUOTE_STRING",
    "جسون_5_توكينيزير_JSON_ليكسير_ونتيرميناتيد_سينجل_QUOTE_نص": "json5.tokenizer.JSONLexer.UNTERMINATED_SINGLE_QUOTE_STRING",
    "جسون_5_توكينيزير_JSON_ليكسير_يكسبونينت": "json5.tokenizer.JSONLexer.EXPONENT",
    "جسون_5_توكينيزير_JSON_ليكسير_ينتيجير": "json5.tokenizer.JSONLexer.INTEGER",
    "جسون_5_فيرسيون_فيرسيون": "json5.version.VERSION",
}

IMPORT_MODULES = ['json5', 'json5.dumper', 'json5.host', 'json5.lib', 'json5.loader', 'json5.model', 'json5.parser', 'json5.tokenizer', 'json5.utils', 'json5.version']
IMPORT_CHECK = r"(?<![\w.])(?:json5)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSON_FIVE_HELP = [
    "# json_five - مكتبة json5 للغة APL",
]

_JSON_FIVE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _json_five_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSON_FIVE_CONSTS:
        return JSON_FIVE_CONSTS[word]
    if word in JSON_FIVE_FUNCS:
        return JSON_FIVE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSON_FIVE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSON_FIVE_TOKEN.sub(_json_five_replace, text)
