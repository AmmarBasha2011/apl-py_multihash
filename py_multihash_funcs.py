"""مولّد تلقائياً — مكتبة py_multihash لـ APL.

مكتبة multihash للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية multihash، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_MULTIHASH_FUNCS = {
    "مولتيهاش_أساس_58_ب_58_ديكود": "multihash.base58.b58decode",
    "مولتيهاش_أساس_58_ب_58_ديكود_تشيك": "multihash.base58.b58decode_check",
    "مولتيهاش_أساس_58_ب_58_ديكود_صحيح": "multihash.base58.b58decode_int",
    "مولتيهاش_أساس_58_ب_58_ينكود": "multihash.base58.b58encode",
    "مولتيهاش_أساس_58_ب_58_ينكود_تشيك": "multihash.base58.b58encode_check",
    "مولتيهاش_أساس_58_ب_58_ينكود_صحيح": "multihash.base58.b58encode_int",
    "مولتيهاش_أساس_58_سكروب_ينبوت": "multihash.base58.scrub_input",
    "مولتيهاش_فونكس_SHA2_256_ترونك_254_باديد_هاش": "multihash.funcs.SHA2_256_Trunc254_Padded_Hash",
    "مولتيهاش_فونكس_SHA2_256_ترونك_254_باديد_هاش_انسخ": "multihash.funcs.SHA2_256_Trunc254_Padded_Hash.copy",
    "مولتيهاش_فونكس_SHA2_256_ترونك_254_باديد_هاش_حدّث": "multihash.funcs.SHA2_256_Trunc254_Padded_Hash.update",
    "مولتيهاش_فونكس_SHA2_256_ترونك_254_باديد_هاش_ديجيست": "multihash.funcs.SHA2_256_Trunc254_Padded_Hash.digest",
    "مولتيهاش_فونكس_SHA2_256_ترونك_254_باديد_هاش_هيكسديجيست": "multihash.funcs.SHA2_256_Trunc254_Padded_Hash.hexdigest",
    "مولتيهاش_فونكس_بلاك_3_هاش": "multihash.funcs.Blake3Hash",
    "مولتيهاش_فونكس_بلاك_3_هاش_انسخ": "multihash.funcs.Blake3Hash.copy",
    "مولتيهاش_فونكس_بلاك_3_هاش_حدّث": "multihash.funcs.Blake3Hash.update",
    "مولتيهاش_فونكس_بلاك_3_هاش_ديجيست": "multihash.funcs.Blake3Hash.digest",
    "مولتيهاش_فونكس_بلاك_3_هاش_هيكسديجيست": "multihash.funcs.Blake3Hash.hexdigest",
    "مولتيهاش_فونكس_داوبل_SHA_256_هاش": "multihash.funcs.DoubleSHA256Hash",
    "مولتيهاش_فونكس_داوبل_SHA_256_هاش_انسخ": "multihash.funcs.DoubleSHA256Hash.copy",
    "مولتيهاش_فونكس_داوبل_SHA_256_هاش_حدّث": "multihash.funcs.DoubleSHA256Hash.update",
    "مولتيهاش_فونكس_داوبل_SHA_256_هاش_ديجيست": "multihash.funcs.DoubleSHA256Hash.digest",
    "مولتيهاش_فونكس_داوبل_SHA_256_هاش_هيكسديجيست": "multihash.funcs.DoubleSHA256Hash.hexdigest",
    "مولتيهاش_فونكس_شاك_هاش": "multihash.funcs.ShakeHash",
    "مولتيهاش_فونكس_شاك_هاش_انسخ": "multihash.funcs.ShakeHash.copy",
    "مولتيهاش_فونكس_شاك_هاش_حدّث": "multihash.funcs.ShakeHash.update",
    "مولتيهاش_فونكس_شاك_هاش_ديجيست": "multihash.funcs.ShakeHash.digest",
    "مولتيهاش_فونكس_شاك_هاش_هيكسديجيست": "multihash.funcs.ShakeHash.hexdigest",
    "مولتيهاش_فونكس_فونك": "multihash.funcs.Func",
    "مولتيهاش_فونكس_فونك_ريج": "multihash.funcs.FuncReg",
    "مولتيهاش_فونكس_فونك_ريج_جلب": "multihash.funcs.FuncReg.get",
    "مولتيهاش_فونكس_فونك_ريج_ريجيستير": "multihash.funcs.FuncReg.register",
    "مولتيهاش_فونكس_فونك_ريج_ريجيستير_فاريابل_حجم": "multihash.funcs.FuncReg.register_variable_size",
    "مولتيهاش_فونكس_فونك_ريج_ريسيت": "multihash.funcs.FuncReg.reset",
    "مولتيهاش_فونكس_فونك_ريج_فونك_فروم_هاش": "multihash.funcs.FuncReg.func_from_hash",
    "مولتيهاش_فونكس_فونك_ريج_هاش_فروم_فونك": "multihash.funcs.FuncReg.hash_from_func",
    "مولتيهاش_فونكس_فونك_ريج_هل_فاريابل_حجم": "multihash.funcs.FuncReg.is_variable_size",
    "مولتيهاش_فونكس_فونك_ريج_ونريجيستير": "multihash.funcs.FuncReg.unregister",
    "مولتيهاش_فونكس_مورمور_3_128_هاش": "multihash.funcs.Murmur3_128Hash",
    "مولتيهاش_فونكس_مورمور_3_128_هاش_انسخ": "multihash.funcs.Murmur3_128Hash.copy",
    "مولتيهاش_فونكس_مورمور_3_128_هاش_حدّث": "multihash.funcs.Murmur3_128Hash.update",
    "مولتيهاش_فونكس_مورمور_3_128_هاش_ديجيست": "multihash.funcs.Murmur3_128Hash.digest",
    "مولتيهاش_فونكس_مورمور_3_128_هاش_هيكسديجيست": "multihash.funcs.Murmur3_128Hash.hexdigest",
    "مولتيهاش_فونكس_مورمور_3_32_هاش": "multihash.funcs.Murmur3_32Hash",
    "مولتيهاش_فونكس_مورمور_3_32_هاش_انسخ": "multihash.funcs.Murmur3_32Hash.copy",
    "مولتيهاش_فونكس_مورمور_3_32_هاش_حدّث": "multihash.funcs.Murmur3_32Hash.update",
    "مولتيهاش_فونكس_مورمور_3_32_هاش_ديجيست": "multihash.funcs.Murmur3_32Hash.digest",
    "مولتيهاش_فونكس_مورمور_3_32_هاش_هيكسديجيست": "multihash.funcs.Murmur3_32Hash.hexdigest",
    "مولتيهاش_فونكس_يدينتيتي_هاش": "multihash.funcs.IdentityHash",
    "مولتيهاش_فونكس_يدينتيتي_هاش_انسخ": "multihash.funcs.IdentityHash.copy",
    "مولتيهاش_فونكس_يدينتيتي_هاش_حدّث": "multihash.funcs.IdentityHash.update",
    "مولتيهاش_فونكس_يدينتيتي_هاش_ديجيست": "multihash.funcs.IdentityHash.digest",
    "مولتيهاش_فونكس_يدينتيتي_هاش_هيكسديجيست": "multihash.funcs.IdentityHash.hexdigest",
    "مولتيهاش_مولتيهاش_إلى_ب_58_نص": "multihash.multihash.to_b58_string",
    "مولتيهاش_مولتيهاش_إلى_هيكس_نص": "multihash.multihash.to_hex_string",
    "مولتيهاش_مولتيهاش_جديد_ريدير": "multihash.multihash.new_reader",
    "مولتيهاش_مولتيهاش_جديد_وريتير": "multihash.multihash.new_writer",
    "مولتيهاش_مولتيهاش_جلب_بريفيكس": "multihash.multihash.get_prefix",
    "مولتيهاش_مولتيهاش_ديجيست": "multihash.multihash.digest",
    "مولتيهاش_مولتيهاش_ديكود": "multihash.multihash.decode",
    "مولتيهاش_مولتيهاش_فروم_ب_58_نص": "multihash.multihash.from_b58_string",
    "مولتيهاش_مولتيهاش_فروم_جسون": "multihash.multihash.from_json",
    "مولتيهاش_مولتيهاش_فروم_هيكس_نص": "multihash.multihash.from_hex_string",
    "مولتيهاش_مولتيهاش_كاست": "multihash.multihash.cast",
    "مولتيهاش_مولتيهاش_كويرك_كود": "multihash.multihash.coerce_code",
    "مولتيهاش_مولتيهاش_مجموع": "multihash.multihash.sum",
    "مولتيهاش_مولتيهاش_مجموع_تدفق": "multihash.multihash.sum_stream",
    "مولتيهاش_مولتيهاش_مه_فروم_بايتات": "multihash.multihash.mh_from_bytes",
    "مولتيهاش_مولتيهاش_مولتيهاش": "multihash.multihash.Multihash",
    "مولتيهاش_مولتيهاش_مولتيهاش_إلى_جسون": "multihash.multihash.Multihash.to_json",
    "مولتيهاش_مولتيهاش_مولتيهاش_اقرأ": "multihash.multihash.Multihash.read",
    "مولتيهاش_مولتيهاش_مولتيهاش_اكتب": "multihash.multihash.Multihash.write",
    "مولتيهاش_مولتيهاش_مولتيهاش_ريدير": "multihash.multihash.MultihashReader",
    "مولتيهاش_مولتيهاش_مولتيهاش_ريدير_اقرأ": "multihash.multihash.MultihashReader.read",
    "مولتيهاش_مولتيهاش_مولتيهاش_ريدير_اقرأ_مولتيهاش": "multihash.multihash.MultihashReader.ReadMultihash",
    "مولتيهاش_مولتيهاش_مولتيهاش_ريدير_اقرأ_مولتيهاش_2": "multihash.multihash.MultihashReader.read_multihash",
    "مولتيهاش_مولتيهاش_مولتيهاش_ضبط": "multihash.multihash.MultihashSet",
    "مولتيهاش_مولتيهاش_مولتيهاش_ضبط_أضف": "multihash.multihash.MultihashSet.Add",
    "مولتيهاش_مولتيهاش_مولتيهاش_ضبط_أضف_2": "multihash.multihash.MultihashSet.add",
    "مولتيهاش_مولتيهاش_مولتيهاش_ضبط_اتحاد": "multihash.multihash.MultihashSet.union",
    "مولتيهاش_مولتيهاش_مولتيهاش_ضبط_احذف": "multihash.multihash.MultihashSet.Remove",
    "مولتيهاش_مولتيهاش_مولتيهاش_ضبط_احذف_2": "multihash.multihash.MultihashSet.remove",
    "مولتيهاش_مولتيهاش_مولتيهاش_ضبط_امسح": "multihash.multihash.MultihashSet.clear",
    "مولتيهاش_مولتيهاش_مولتيهاش_ضبط_تجاهل": "multihash.multihash.MultihashSet.discard",
    "مولتيهاش_مولتيهاش_مولتيهاش_ضبط_تقاطع": "multihash.multihash.MultihashSet.intersection",
    "مولتيهاش_مولتيهاش_مولتيهاش_ضبط_فرق": "multihash.multihash.MultihashSet.difference",
    "مولتيهاش_مولتيهاش_مولتيهاش_ضبط_فور_يتش": "multihash.multihash.MultihashSet.ForEach",
    "مولتيهاش_مولتيهاش_مولتيهاش_ضبط_فور_يتش_2": "multihash.multihash.MultihashSet.for_each",
    "مولتيهاش_مولتيهاش_مولتيهاش_ضبط_فيسيت": "multihash.multihash.MultihashSet.Visit",
    "مولتيهاش_مولتيهاش_مولتيهاش_ضبط_فيسيت_2": "multihash.multihash.MultihashSet.visit",
    "مولتيهاش_مولتيهاش_مولتيهاش_ضبط_كل": "multihash.multihash.MultihashSet.All",
    "مولتيهاش_مولتيهاش_مولتيهاش_ضبط_متماثل_فرق": "multihash.multihash.MultihashSet.symmetric_difference",
    "مولتيهاش_مولتيهاش_مولتيهاش_ضبط_يملك": "multihash.multihash.MultihashSet.Has",
    "مولتيهاش_مولتيهاش_مولتيهاش_فيريفي": "multihash.multihash.Multihash.verify",
    "مولتيهاش_مولتيهاش_مولتيهاش_وريتير": "multihash.multihash.MultihashWriter",
    "مولتيهاش_مولتيهاش_مولتيهاش_وريتير_اكتب": "multihash.multihash.MultihashWriter.write",
    "مولتيهاش_مولتيهاش_مولتيهاش_وريتير_اكتب_مولتيهاش": "multihash.multihash.MultihashWriter.WriteMultihash",
    "مولتيهاش_مولتيهاش_مولتيهاش_وريتير_اكتب_مولتيهاش_2": "multihash.multihash.MultihashWriter.write_multihash",
    "مولتيهاش_مولتيهاش_مولتيهاش_ينكود": "multihash.multihash.Multihash.encode",
    "مولتيهاش_مولتيهاش_هل_اب_كود": "multihash.multihash.is_app_code",
    "مولتيهاش_مولتيهاش_هل_فاليد": "multihash.multihash.is_valid",
    "مولتيهاش_مولتيهاش_هل_فاليد_كود": "multihash.multihash.is_valid_code",
    "مولتيهاش_مولتيهاش_ينكود": "multihash.multihash.encode",
    "مولتيهاش_يكسيبتيونس_ترونكاتيون_خطأ": "multihash.exceptions.TruncationError",
    "مولتيهاش_يكسيبتيونس_مولتيهاش_خطأ": "multihash.exceptions.MultihashError",
    "مولتيهاش_يكسيبتيونس_هاش_كومبوتاتيون_خطأ": "multihash.exceptions.HashComputationError",
    "مولتيهاش_يكسيبتيونس_ونسوبورتيد_كود_خطأ": "multihash.exceptions.UnsupportedCodeError",
    "مولتيهاش_يكسيبتيونس_ينفاليد_مولتيهاش_خطأ": "multihash.exceptions.InvalidMultihashError",
}

PY_MULTIHASH_CONSTS = {
    "مولتيهاش_أساس_58_XRP_الفابيت": "multihash.base58.XRP_ALPHABET",
    "مولتيهاش_أساس_58_بيتكوين_الفابيت": "multihash.base58.BITCOIN_ALPHABET",
    "مولتيهاش_أساس_58_ريبل_الفابيت": "multihash.base58.RIPPLE_ALPHABET",
    "مولتيهاش_فونكس_بلاك_3_هاش_MAX_SIZE": "multihash.funcs.Blake3Hash.MAX_SIZE",
}

IMPORT_MODULES = ['multihash', 'multihash.base58', 'multihash.exceptions', 'multihash.funcs', 'multihash.multihash']
IMPORT_CHECK = r"(?<![\w.])(?:multihash)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_MULTIHASH_HELP = [
    "# py_multihash - مكتبة multihash للغة APL",
]

_PY_MULTIHASH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_multihash_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_MULTIHASH_CONSTS:
        return PY_MULTIHASH_CONSTS[word]
    if word in PY_MULTIHASH_FUNCS:
        return PY_MULTIHASH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_MULTIHASH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_MULTIHASH_TOKEN.sub(_py_multihash_replace, text)
