"""مولّد تلقائياً — مكتبة mail_parser لـ APL.

مكتبة mailparser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mailparser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAIL_PARSER_FUNCS = {
    "ميلبارسير_ادريسيس_بارس_ادريس_هيدير": "mailparser.addresses.parse_address_header",
    "ميلبارسير_ادريسيس_هل_بونيكود": "mailparser.addresses.is_punycode",
    "ميلبارسير_ادريسيس_هل_تشارسيت_اسم": "mailparser.addresses.is_charset_name",
    "ميلبارسير_ادريسيس_هل_ديليميتيد": "mailparser.addresses.is_delimited",
    "ميلبارسير_ادريسيس_يملك_سباسيد_ينكوديد_نص": "mailparser.addresses.has_spaced_encoded_text",
    "ميلبارسير_ادريسيس_يملك_كونترول_تشاراكتيرس": "mailparser.addresses.has_control_characters",
    "ميلبارسير_ادريسيس_يملك_ينفاليد_ينكوديد_نص": "mailparser.addresses.has_invalid_encoded_text",
    "ميلبارسير_ادريسيس_ينكوديد_كلمة_تشارسيت": "mailparser.addresses.encoded_word_charset",
    "ميلبارسير_داتيس_بارس_ميل_تاريخ": "mailparser.dates.parse_mail_date",
    "ميلبارسير_داتيس_تاريخ_دياجنوستيكس": "mailparser.dates.date_diagnostics",
    "ميلبارسير_داتيس_تاريخ_نتيجة": "mailparser.dates.DateResult",
    "ميلبارسير_ريسيفيد_قسّم_ريسيفيد": "mailparser.received.split_received",
    "ميلبارسير_ريسيفيد_هيلو_ارجومينت_سبانس": "mailparser.received.helo_argument_spans",
    "ميلبارسير_ريسيفيد_يكستراكت_ينفيلوب_ادريس": "mailparser.received.extract_envelope_address",
    "ميلبارسير_ستروكتور_برينتابل_جسون": "mailparser.structure.printable_json",
    "ميلبارسير_ستروكتور_برينتابل_نص": "mailparser.structure.printable_text",
    "ميلبارسير_ستروكتور_ريندير_ستروكتور": "mailparser.structure.render_structure",
    "ميلبارسير_سيرياليزاتيون_باونديد_سطّح": "mailparser.serialization.bounded_flatten",
    "ميلبارسير_سيرياليزاتيون_ستوريد_نص": "mailparser.serialization.stored_text",
    "ميلبارسير_سيرياليزاتيون_سيرياليزاتيون_بودجيت": "mailparser.serialization.SerializationBudget",
    "ميلبارسير_سيرياليزاتيون_سيرياليزاتيون_بودجيت_تشيك": "mailparser.serialization.SerializationBudget.check",
    "ميلبارسير_سيرياليزاتيون_سيرياليزاتيون_بودجيت_سبيند": "mailparser.serialization.SerializationBudget.spend",
    "ميلبارسير_سيرياليزاتيون_سيرياليزاتيون_حد_خطأ": "mailparser.serialization.SerializationLimitError",
    "ميلبارسير_كور_بارس_فروم_بايتات": "mailparser.core.parse_from_bytes",
    "ميلبارسير_كور_بارس_فروم_ملف": "mailparser.core.parse_from_file",
    "ميلبارسير_كور_بارس_فروم_ملف_مسج": "mailparser.core.parse_from_file_msg",
    "ميلبارسير_كور_بارس_فروم_ملف_وبج": "mailparser.core.parse_from_file_obj",
    "ميلبارسير_كور_بارس_فروم_نص": "mailparser.core.parse_from_string",
    "ميلبارسير_كور_ميل_بارسير": "mailparser.core.MailParser",
    "ميلبارسير_كور_ميل_بارسير_اكتب_اتاتشمينتس": "mailparser.core.MailParser.write_attachments",
    "ميلبارسير_كور_ميل_بارسير_بارس": "mailparser.core.MailParser.parse",
    "ميلبارسير_كور_ميل_بارسير_جلب_سيرفير_يبادريس": "mailparser.core.MailParser.get_server_ipaddress",
    "ميلبارسير_كور_ميل_بارسير_فروم_بايتات": "mailparser.core.MailParser.from_bytes",
    "ميلبارسير_كور_ميل_بارسير_فروم_ملف": "mailparser.core.MailParser.from_file",
    "ميلبارسير_كور_ميل_بارسير_فروم_ملف_مسج": "mailparser.core.MailParser.from_file_msg",
    "ميلبارسير_كور_ميل_بارسير_فروم_ملف_وبج": "mailparser.core.MailParser.from_file_obj",
    "ميلبارسير_كور_ميل_بارسير_فروم_نص": "mailparser.core.MailParser.from_string",
    "ميلبارسير_وتيلس_اس_نص_ساف": "mailparser.utils.as_string_safe",
    "ميلبارسير_وتيلس_اكتب_اتاتشمينتس": "mailparser.utils.write_attachments",
    "ميلبارسير_وتيلس_اكتب_عينة": "mailparser.utils.write_sample",
    "ميلبارسير_وتيلس_بارس_ريسيفيد": "mailparser.utils.parse_received",
    "ميلبارسير_وتيلس_باونداري_كوديك": "mailparser.utils.boundary_codec",
    "ميلبارسير_وتيلس_باونديد_أسطر": "mailparser.utils.bounded_lines",
    "ميلبارسير_وتيلس_باونديد_نص": "mailparser.utils.BoundedText",
    "ميلبارسير_وتيلس_بايتات_ميساج": "mailparser.utils.BytesMessage",
    "ميلبارسير_وتيلس_بايتات_ميساج_جلب_باونداري": "mailparser.utils.BytesMessage.get_boundary",
    "ميلبارسير_وتيلس_برينت_اتاتشمينتس": "mailparser.utils.print_attachments",
    "ميلبارسير_وتيلس_برينت_ميل_فينجيربرينتس": "mailparser.utils.print_mail_fingerprints",
    "ميلبارسير_وتيلس_بورتيد_افتح": "mailparser.utils.ported_open",
    "ميلبارسير_وتيلس_بورتيد_نص": "mailparser.utils.ported_string",
    "ميلبارسير_وتيلس_بونيكود_تشارسيت": "mailparser.utils.PunycodeCharset",
    "ميلبارسير_وتيلس_تشيكيد_تشارسيت": "mailparser.utils.checked_charset",
    "ميلبارسير_وتيلس_جد_بيتوين": "mailparser.utils.find_between",
    "ميلبارسير_وتيلس_جلب_إلى_دومينس": "mailparser.utils.get_to_domains",
    "ميلبارسير_وتيلس_جلب_ادريسيس": "mailparser.utils.get_addresses",
    "ميلبارسير_وتيلس_جلب_فروم_كلاوس": "mailparser.utils.get_from_clause",
    "ميلبارسير_وتيلس_جلب_ميل_مفاتيح": "mailparser.utils.get_mail_keys",
    "ميلبارسير_وتيلس_جلب_هيدير": "mailparser.utils.get_header",
    "ميلبارسير_وتيلس_جمّع_سبانس": "mailparser.utils.group_spans",
    "ميلبارسير_وتيلس_ديكود_أساس_64_بيلود": "mailparser.utils.decode_base64_payload",
    "ميلبارسير_وتيلس_ديكود_هيدير_جزء": "mailparser.utils.decode_header_part",
    "ميلبارسير_وتيلس_ديكود_هيديرس": "mailparser.utils.decode_headers",
    "ميلبارسير_وتيلس_راو_بيلود": "mailparser.utils.raw_payload",
    "ميلبارسير_وتيلس_راو_هيدير_نص": "mailparser.utils.raw_header_text",
    "ميلبارسير_وتيلس_ريسيفيدس_بارسينج": "mailparser.utils.receiveds_parsing",
    "ميلبارسير_وتيلس_ريسيفيدس_فورمات": "mailparser.utils.receiveds_format",
    "ميلبارسير_وتيلس_ريسيفيدس_نوت_بارسيد": "mailparser.utils.receiveds_not_parsed",
    "ميلبارسير_وتيلس_ريكوفيرينج_بوليسي": "mailparser.utils.RecoveringPolicy",
    "ميلبارسير_وتيلس_ريكوفيرينج_بوليسي_فولد": "mailparser.utils.RecoveringPolicy.fold",
    "ميلبارسير_وتيلس_ريكوفيرينج_بوليسي_فولد_بيناري": "mailparser.utils.RecoveringPolicy.fold_binary",
    "ميلبارسير_وتيلس_ريكوفيرينج_بوليسي_هيدير_فيتش_بارس": "mailparser.utils.RecoveringPolicy.header_fetch_parse",
    "ميلبارسير_وتيلس_ريكوفيرينج_ميساج": "mailparser.utils.RecoveringMessage",
    "ميلبارسير_وتيلس_ريكوفيرينج_ميساج_جلب_باونداري": "mailparser.utils.RecoveringMessage.get_boundary",
    "ميلبارسير_وتيلس_ريكوفيرينج_ميساج_جلب_بيلود": "mailparser.utils.RecoveringMessage.get_payload",
    "ميلبارسير_وتيلس_ريكوفيرينج_ميساج_جلب_فيلينام": "mailparser.utils.RecoveringMessage.get_filename",
    "ميلبارسير_وتيلس_ريكوفيرينج_ميساج_جلب_كونتينت_تشارسيت": "mailparser.utils.RecoveringMessage.get_content_charset",
    "ميلبارسير_وتيلس_ريكوفيرينج_ميساج_ريدينج": "mailparser.utils.RecoveringMessage.reading",
    "ميلبارسير_وتيلس_ريكوفيرينج_ميساج_ضبط_بيلود": "mailparser.utils.RecoveringMessage.set_payload",
    "ميلبارسير_وتيلس_ريكوفيرينج_ميساج_فلاتينينج_انسخ": "mailparser.utils.RecoveringMessage.flattening_copy",
    "ميلبارسير_وتيلس_ساف_برينت": "mailparser.utils.safe_print",
    "ميلبارسير_وتيلس_سانيتيز": "mailparser.utils.sanitize",
    "ميلبارسير_وتيلس_عشوائي_نص": "mailparser.utils.random_string",
    "ميلبارسير_وتيلس_فيتش_هيدير": "mailparser.utils.fetch_header",
    "ميلبارسير_وتيلس_فينجيربرينتس": "mailparser.utils.fingerprints",
    "ميلبارسير_وتيلس_كوستوم_سجل": "mailparser.utils.custom_log",
    "ميلبارسير_وتيلس_كونفيرت_ميل_تاريخ": "mailparser.utils.convert_mail_date",
    "ميلبارسير_وتيلس_ليتيرال_نص": "mailparser.utils.literal_text",
    "ميلبارسير_وتيلس_مسجكونفيرت": "mailparser.utils.msgconvert",
    "ميلبارسير_وتيلس_ميم_باونداري": "mailparser.utils.mime_boundary",
    "ميلبارسير_وتيلس_ميم_تشارسيت": "mailparser.utils.mime_charset",
    "ميلبارسير_وتيلس_ميم_فيلينام": "mailparser.utils.mime_filename",
    "ميلبارسير_وتيلس_ميم_هيدير_عرض": "mailparser.utils.mime_header_view",
    "ميلبارسير_وتيلس_نص_عناصر": "mailparser.utils.text_items",
    "ميلبارسير_وتيلس_هيدير_دياجنوستيك": "mailparser.utils.HeaderDiagnostic",
    "ميلبارسير_وتيلس_ونيت_جوارد": "mailparser.utils.UnitGuard",
    "ميلبارسير_وتيلس_يكستراكت_مسج_كونفيرت": "mailparser.utils.extract_msg_convert",
    "ميلبارسير_وتيلس_ين_سبانس": "mailparser.utils.in_spans",
    "ميلبارسير_وتيلس_ينفاليد_تشارسيت_اسم": "mailparser.utils.InvalidCharsetName",
    "ميلبارسير_يكسيبتيونس_ميل_بارسير_OS_خطأ": "mailparser.exceptions.MailParserOSError",
    "ميلبارسير_يكسيبتيونس_ميل_بارسير_اوتلوك_خطأ": "mailparser.exceptions.MailParserOutlookError",
    "ميلبارسير_يكسيبتيونس_ميل_بارسير_خطأ": "mailparser.exceptions.MailParserError",
    "ميلبارسير_يكسيبتيونس_ميل_بارسير_ريسيفيد_بارسينج_خطأ": "mailparser.exceptions.MailParserReceivedParsingError",
    "ميلبارسير_يكسيبتيونس_ميل_بارسير_ريكورسيون_خطأ": "mailparser.exceptions.MailParserRecursionError",
    "ميلبارسير_يكسيبتيونس_ميل_بارسير_مسار_خطأ": "mailparser.exceptions.MailParserPathError",
    "ميلبارسير_يكسيبتيونس_ميل_بارسير_ونيكسبيكتيد_خطأ": "mailparser.exceptions.MailParserUnexpectedError",
    "ميلبارسير_يكسيبتيونس_ميل_بارسير_ينفيرونمينت_خطأ": "mailparser.exceptions.MailParserEnvironmentError",
}

MAIL_PARSER_CONSTS = {
    "ميلبارسير_ستروكتور_MAX_DRAWN_DEPTH": "mailparser.structure.MAX_DRAWN_DEPTH",
    "ميلبارسير_كور_بارسير_ERROR_RAW_LIMIT": "mailparser.core.PARSER_ERROR_RAW_LIMIT",
    "ميلبارسير_كور_بارسير_ERROR_ديتيل_LIMIT": "mailparser.core.PARSER_ERROR_DETAIL_LIMIT",
    "ميلبارسير_وتيلس_بارسير_ERROR_RAW_LIMIT": "mailparser.utils.PARSER_ERROR_RAW_LIMIT",
    "ميلبارسير_وتيلس_بارسير_ERROR_ديتيل_LIMIT": "mailparser.utils.PARSER_ERROR_DETAIL_LIMIT",
}

IMPORT_MODULES = ['mailparser', 'mailparser.addresses', 'mailparser.core', 'mailparser.dates', 'mailparser.exceptions', 'mailparser.received', 'mailparser.serialization', 'mailparser.structure', 'mailparser.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mailparser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAIL_PARSER_HELP = [
    "# mail_parser - مكتبة mailparser للغة APL",
]

_MAIL_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mail_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAIL_PARSER_CONSTS:
        return MAIL_PARSER_CONSTS[word]
    if word in MAIL_PARSER_FUNCS:
        return MAIL_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAIL_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAIL_PARSER_TOKEN.sub(_mail_parser_replace, text)
