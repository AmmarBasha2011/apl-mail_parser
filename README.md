Last updated: 2026-12-04

# مكتبة mail_parser للغة APL

مكتبة mailparser للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mailparser`.

## التثبيت

```
عمار مكتبة تحميل mail_parser
```

أو من داخل مشروعك:

```apl
استورد mailparser
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mailparser`، فلازم تكون متسطبة:

```
pip install mail-parser
```

## الكلمات اللي بتضيفها

**111 عنصراً عربياً** (الدوال: 106، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميلبارسير_ادريسيس_بارس_ادريس_هيدير` | `mailparser.addresses.parse_address_header` | دالة |
| `ميلبارسير_ادريسيس_هل_بونيكود` | `mailparser.addresses.is_punycode` | دالة |
| `ميلبارسير_ادريسيس_هل_تشارسيت_اسم` | `mailparser.addresses.is_charset_name` | دالة |
| `ميلبارسير_ادريسيس_هل_ديليميتيد` | `mailparser.addresses.is_delimited` | دالة |
| `ميلبارسير_ادريسيس_يملك_سباسيد_ينكوديد_نص` | `mailparser.addresses.has_spaced_encoded_text` | دالة |
| `ميلبارسير_ادريسيس_يملك_كونترول_تشاراكتيرس` | `mailparser.addresses.has_control_characters` | دالة |
| `ميلبارسير_ادريسيس_يملك_ينفاليد_ينكوديد_نص` | `mailparser.addresses.has_invalid_encoded_text` | دالة |
| `ميلبارسير_ادريسيس_ينكوديد_كلمة_تشارسيت` | `mailparser.addresses.encoded_word_charset` | دالة |
| `ميلبارسير_داتيس_بارس_ميل_تاريخ` | `mailparser.dates.parse_mail_date` | دالة |
| `ميلبارسير_داتيس_تاريخ_دياجنوستيكس` | `mailparser.dates.date_diagnostics` | دالة |
| `ميلبارسير_داتيس_تاريخ_نتيجة` | `mailparser.dates.DateResult` | دالة |
| `ميلبارسير_ريسيفيد_قسّم_ريسيفيد` | `mailparser.received.split_received` | دالة |
| `ميلبارسير_ريسيفيد_هيلو_ارجومينت_سبانس` | `mailparser.received.helo_argument_spans` | دالة |
| `ميلبارسير_ريسيفيد_يكستراكت_ينفيلوب_ادريس` | `mailparser.received.extract_envelope_address` | دالة |
| `ميلبارسير_ستروكتور_برينتابل_جسون` | `mailparser.structure.printable_json` | دالة |
| `ميلبارسير_ستروكتور_برينتابل_نص` | `mailparser.structure.printable_text` | دالة |
| `ميلبارسير_ستروكتور_ريندير_ستروكتور` | `mailparser.structure.render_structure` | دالة |
| `ميلبارسير_سيرياليزاتيون_باونديد_سطّح` | `mailparser.serialization.bounded_flatten` | دالة |
| `ميلبارسير_سيرياليزاتيون_ستوريد_نص` | `mailparser.serialization.stored_text` | دالة |
| `ميلبارسير_سيرياليزاتيون_سيرياليزاتيون_بودجيت` | `mailparser.serialization.SerializationBudget` | دالة |
| `ميلبارسير_سيرياليزاتيون_سيرياليزاتيون_بودجيت_تشيك` | `mailparser.serialization.SerializationBudget.check` | دالة |
| `ميلبارسير_سيرياليزاتيون_سيرياليزاتيون_بودجيت_سبيند` | `mailparser.serialization.SerializationBudget.spend` | دالة |
| `ميلبارسير_سيرياليزاتيون_سيرياليزاتيون_حد_خطأ` | `mailparser.serialization.SerializationLimitError` | دالة |
| `ميلبارسير_كور_بارس_فروم_بايتات` | `mailparser.core.parse_from_bytes` | دالة |
| `ميلبارسير_كور_بارس_فروم_ملف` | `mailparser.core.parse_from_file` | دالة |
| `ميلبارسير_كور_بارس_فروم_ملف_مسج` | `mailparser.core.parse_from_file_msg` | دالة |
| `ميلبارسير_كور_بارس_فروم_ملف_وبج` | `mailparser.core.parse_from_file_obj` | دالة |
| `ميلبارسير_كور_بارس_فروم_نص` | `mailparser.core.parse_from_string` | دالة |
| `ميلبارسير_كور_ميل_بارسير` | `mailparser.core.MailParser` | دالة |
| `ميلبارسير_كور_ميل_بارسير_اكتب_اتاتشمينتس` | `mailparser.core.MailParser.write_attachments` | دالة |
| `ميلبارسير_كور_ميل_بارسير_بارس` | `mailparser.core.MailParser.parse` | دالة |
| `ميلبارسير_كور_ميل_بارسير_جلب_سيرفير_يبادريس` | `mailparser.core.MailParser.get_server_ipaddress` | دالة |
| `ميلبارسير_كور_ميل_بارسير_فروم_بايتات` | `mailparser.core.MailParser.from_bytes` | دالة |
| `ميلبارسير_كور_ميل_بارسير_فروم_ملف` | `mailparser.core.MailParser.from_file` | دالة |
| `ميلبارسير_كور_ميل_بارسير_فروم_ملف_مسج` | `mailparser.core.MailParser.from_file_msg` | دالة |
| `ميلبارسير_كور_ميل_بارسير_فروم_ملف_وبج` | `mailparser.core.MailParser.from_file_obj` | دالة |
| `ميلبارسير_كور_ميل_بارسير_فروم_نص` | `mailparser.core.MailParser.from_string` | دالة |
| `ميلبارسير_وتيلس_اس_نص_ساف` | `mailparser.utils.as_string_safe` | دالة |
| `ميلبارسير_وتيلس_اكتب_اتاتشمينتس` | `mailparser.utils.write_attachments` | دالة |
| `ميلبارسير_وتيلس_اكتب_عينة` | `mailparser.utils.write_sample` | دالة |
| `ميلبارسير_وتيلس_بارس_ريسيفيد` | `mailparser.utils.parse_received` | دالة |
| `ميلبارسير_وتيلس_باونداري_كوديك` | `mailparser.utils.boundary_codec` | دالة |
| `ميلبارسير_وتيلس_باونديد_أسطر` | `mailparser.utils.bounded_lines` | دالة |
| `ميلبارسير_وتيلس_باونديد_نص` | `mailparser.utils.BoundedText` | دالة |
| `ميلبارسير_وتيلس_بايتات_ميساج` | `mailparser.utils.BytesMessage` | دالة |
| `ميلبارسير_وتيلس_بايتات_ميساج_جلب_باونداري` | `mailparser.utils.BytesMessage.get_boundary` | دالة |
| `ميلبارسير_وتيلس_برينت_اتاتشمينتس` | `mailparser.utils.print_attachments` | دالة |
| `ميلبارسير_وتيلس_برينت_ميل_فينجيربرينتس` | `mailparser.utils.print_mail_fingerprints` | دالة |
| `ميلبارسير_وتيلس_بورتيد_افتح` | `mailparser.utils.ported_open` | دالة |
| `ميلبارسير_وتيلس_بورتيد_نص` | `mailparser.utils.ported_string` | دالة |
| `ميلبارسير_وتيلس_بونيكود_تشارسيت` | `mailparser.utils.PunycodeCharset` | دالة |
| `ميلبارسير_وتيلس_تشيكيد_تشارسيت` | `mailparser.utils.checked_charset` | دالة |
| `ميلبارسير_وتيلس_جد_بيتوين` | `mailparser.utils.find_between` | دالة |
| `ميلبارسير_وتيلس_جلب_إلى_دومينس` | `mailparser.utils.get_to_domains` | دالة |
| `ميلبارسير_وتيلس_جلب_ادريسيس` | `mailparser.utils.get_addresses` | دالة |
| `ميلبارسير_وتيلس_جلب_فروم_كلاوس` | `mailparser.utils.get_from_clause` | دالة |
| `ميلبارسير_وتيلس_جلب_ميل_مفاتيح` | `mailparser.utils.get_mail_keys` | دالة |
| `ميلبارسير_وتيلس_جلب_هيدير` | `mailparser.utils.get_header` | دالة |
| `ميلبارسير_وتيلس_جمّع_سبانس` | `mailparser.utils.group_spans` | دالة |
| `ميلبارسير_وتيلس_ديكود_أساس_64_بيلود` | `mailparser.utils.decode_base64_payload` | دالة |
| `ميلبارسير_وتيلس_ديكود_هيدير_جزء` | `mailparser.utils.decode_header_part` | دالة |
| `ميلبارسير_وتيلس_ديكود_هيديرس` | `mailparser.utils.decode_headers` | دالة |
| `ميلبارسير_وتيلس_راو_بيلود` | `mailparser.utils.raw_payload` | دالة |
| `ميلبارسير_وتيلس_راو_هيدير_نص` | `mailparser.utils.raw_header_text` | دالة |
| `ميلبارسير_وتيلس_ريسيفيدس_بارسينج` | `mailparser.utils.receiveds_parsing` | دالة |
| `ميلبارسير_وتيلس_ريسيفيدس_فورمات` | `mailparser.utils.receiveds_format` | دالة |
| `ميلبارسير_وتيلس_ريسيفيدس_نوت_بارسيد` | `mailparser.utils.receiveds_not_parsed` | دالة |
| `ميلبارسير_وتيلس_ريكوفيرينج_بوليسي` | `mailparser.utils.RecoveringPolicy` | دالة |
| `ميلبارسير_وتيلس_ريكوفيرينج_بوليسي_فولد` | `mailparser.utils.RecoveringPolicy.fold` | دالة |
| `ميلبارسير_وتيلس_ريكوفيرينج_بوليسي_فولد_بيناري` | `mailparser.utils.RecoveringPolicy.fold_binary` | دالة |
| `ميلبارسير_وتيلس_ريكوفيرينج_بوليسي_هيدير_فيتش_بارس` | `mailparser.utils.RecoveringPolicy.header_fetch_parse` | دالة |
| `ميلبارسير_وتيلس_ريكوفيرينج_ميساج` | `mailparser.utils.RecoveringMessage` | دالة |
| `ميلبارسير_وتيلس_ريكوفيرينج_ميساج_جلب_باونداري` | `mailparser.utils.RecoveringMessage.get_boundary` | دالة |
| `ميلبارسير_وتيلس_ريكوفيرينج_ميساج_جلب_بيلود` | `mailparser.utils.RecoveringMessage.get_payload` | دالة |
| `ميلبارسير_وتيلس_ريكوفيرينج_ميساج_جلب_فيلينام` | `mailparser.utils.RecoveringMessage.get_filename` | دالة |
| `ميلبارسير_وتيلس_ريكوفيرينج_ميساج_جلب_كونتينت_تشارسيت` | `mailparser.utils.RecoveringMessage.get_content_charset` | دالة |
| `ميلبارسير_وتيلس_ريكوفيرينج_ميساج_ريدينج` | `mailparser.utils.RecoveringMessage.reading` | دالة |
| `ميلبارسير_وتيلس_ريكوفيرينج_ميساج_ضبط_بيلود` | `mailparser.utils.RecoveringMessage.set_payload` | دالة |
| `ميلبارسير_وتيلس_ريكوفيرينج_ميساج_فلاتينينج_انسخ` | `mailparser.utils.RecoveringMessage.flattening_copy` | دالة |
| `ميلبارسير_وتيلس_ساف_برينت` | `mailparser.utils.safe_print` | دالة |
| `ميلبارسير_وتيلس_سانيتيز` | `mailparser.utils.sanitize` | دالة |
| `ميلبارسير_وتيلس_عشوائي_نص` | `mailparser.utils.random_string` | دالة |
| `ميلبارسير_وتيلس_فيتش_هيدير` | `mailparser.utils.fetch_header` | دالة |
| `ميلبارسير_وتيلس_فينجيربرينتس` | `mailparser.utils.fingerprints` | دالة |
| `ميلبارسير_وتيلس_كوستوم_سجل` | `mailparser.utils.custom_log` | دالة |
| `ميلبارسير_وتيلس_كونفيرت_ميل_تاريخ` | `mailparser.utils.convert_mail_date` | دالة |
| `ميلبارسير_وتيلس_ليتيرال_نص` | `mailparser.utils.literal_text` | دالة |
| `ميلبارسير_وتيلس_مسجكونفيرت` | `mailparser.utils.msgconvert` | دالة |
| `ميلبارسير_وتيلس_ميم_باونداري` | `mailparser.utils.mime_boundary` | دالة |
| `ميلبارسير_وتيلس_ميم_تشارسيت` | `mailparser.utils.mime_charset` | دالة |
| `ميلبارسير_وتيلس_ميم_فيلينام` | `mailparser.utils.mime_filename` | دالة |
| `ميلبارسير_وتيلس_ميم_هيدير_عرض` | `mailparser.utils.mime_header_view` | دالة |
| `ميلبارسير_وتيلس_نص_عناصر` | `mailparser.utils.text_items` | دالة |
| `ميلبارسير_وتيلس_هيدير_دياجنوستيك` | `mailparser.utils.HeaderDiagnostic` | دالة |
| `ميلبارسير_وتيلس_ونيت_جوارد` | `mailparser.utils.UnitGuard` | دالة |
| `ميلبارسير_وتيلس_يكستراكت_مسج_كونفيرت` | `mailparser.utils.extract_msg_convert` | دالة |
| `ميلبارسير_وتيلس_ين_سبانس` | `mailparser.utils.in_spans` | دالة |
| `ميلبارسير_وتيلس_ينفاليد_تشارسيت_اسم` | `mailparser.utils.InvalidCharsetName` | دالة |
| `ميلبارسير_يكسيبتيونس_ميل_بارسير_OS_خطأ` | `mailparser.exceptions.MailParserOSError` | دالة |
| `ميلبارسير_يكسيبتيونس_ميل_بارسير_اوتلوك_خطأ` | `mailparser.exceptions.MailParserOutlookError` | دالة |
| `ميلبارسير_يكسيبتيونس_ميل_بارسير_خطأ` | `mailparser.exceptions.MailParserError` | دالة |
| `ميلبارسير_يكسيبتيونس_ميل_بارسير_ريسيفيد_بارسينج_خطأ` | `mailparser.exceptions.MailParserReceivedParsingError` | دالة |
| `ميلبارسير_يكسيبتيونس_ميل_بارسير_ريكورسيون_خطأ` | `mailparser.exceptions.MailParserRecursionError` | دالة |
| `ميلبارسير_يكسيبتيونس_ميل_بارسير_مسار_خطأ` | `mailparser.exceptions.MailParserPathError` | دالة |
| `ميلبارسير_يكسيبتيونس_ميل_بارسير_ونيكسبيكتيد_خطأ` | `mailparser.exceptions.MailParserUnexpectedError` | دالة |
| `ميلبارسير_يكسيبتيونس_ميل_بارسير_ينفيرونمينت_خطأ` | `mailparser.exceptions.MailParserEnvironmentError` | دالة |
| `ميلبارسير_ستروكتور_MAX_DRAWN_DEPTH` | `mailparser.structure.MAX_DRAWN_DEPTH` | ثابت |
| `ميلبارسير_كور_بارسير_ERROR_RAW_LIMIT` | `mailparser.core.PARSER_ERROR_RAW_LIMIT` | ثابت |
| `ميلبارسير_كور_بارسير_ERROR_ديتيل_LIMIT` | `mailparser.core.PARSER_ERROR_DETAIL_LIMIT` | ثابت |
| `ميلبارسير_وتيلس_بارسير_ERROR_RAW_LIMIT` | `mailparser.utils.PARSER_ERROR_RAW_LIMIT` | ثابت |
| `ميلبارسير_وتيلس_بارسير_ERROR_ديتيل_LIMIT` | `mailparser.utils.PARSER_ERROR_DETAIL_LIMIT` | ثابت |
