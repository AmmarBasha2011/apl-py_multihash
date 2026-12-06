# مكتبة py_multihash للغة APL

مكتبة multihash للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `multihash`.

## التثبيت

```
عمار مكتبة تحميل py_multihash
```

أو من داخل مشروعك:

```apl
استورد multihash
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `multihash`، فلازم تكون متسطبة:

```
pip install py-multihash
```

## الكلمات اللي بتضيفها

**111 عنصراً عربياً** (الدوال: 107، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مولتيهاش_أساس_58_ب_58_ديكود` | `multihash.base58.b58decode` | دالة |
| `مولتيهاش_أساس_58_ب_58_ديكود_تشيك` | `multihash.base58.b58decode_check` | دالة |
| `مولتيهاش_أساس_58_ب_58_ديكود_صحيح` | `multihash.base58.b58decode_int` | دالة |
| `مولتيهاش_أساس_58_ب_58_ينكود` | `multihash.base58.b58encode` | دالة |
| `مولتيهاش_أساس_58_ب_58_ينكود_تشيك` | `multihash.base58.b58encode_check` | دالة |
| `مولتيهاش_أساس_58_ب_58_ينكود_صحيح` | `multihash.base58.b58encode_int` | دالة |
| `مولتيهاش_أساس_58_سكروب_ينبوت` | `multihash.base58.scrub_input` | دالة |
| `مولتيهاش_فونكس_SHA2_256_ترونك_254_باديد_هاش` | `multihash.funcs.SHA2_256_Trunc254_Padded_Hash` | دالة |
| `مولتيهاش_فونكس_SHA2_256_ترونك_254_باديد_هاش_انسخ` | `multihash.funcs.SHA2_256_Trunc254_Padded_Hash.copy` | دالة |
| `مولتيهاش_فونكس_SHA2_256_ترونك_254_باديد_هاش_حدّث` | `multihash.funcs.SHA2_256_Trunc254_Padded_Hash.update` | دالة |
| `مولتيهاش_فونكس_SHA2_256_ترونك_254_باديد_هاش_ديجيست` | `multihash.funcs.SHA2_256_Trunc254_Padded_Hash.digest` | دالة |
| `مولتيهاش_فونكس_SHA2_256_ترونك_254_باديد_هاش_هيكسديجيست` | `multihash.funcs.SHA2_256_Trunc254_Padded_Hash.hexdigest` | دالة |
| `مولتيهاش_فونكس_بلاك_3_هاش` | `multihash.funcs.Blake3Hash` | دالة |
| `مولتيهاش_فونكس_بلاك_3_هاش_انسخ` | `multihash.funcs.Blake3Hash.copy` | دالة |
| `مولتيهاش_فونكس_بلاك_3_هاش_حدّث` | `multihash.funcs.Blake3Hash.update` | دالة |
| `مولتيهاش_فونكس_بلاك_3_هاش_ديجيست` | `multihash.funcs.Blake3Hash.digest` | دالة |
| `مولتيهاش_فونكس_بلاك_3_هاش_هيكسديجيست` | `multihash.funcs.Blake3Hash.hexdigest` | دالة |
| `مولتيهاش_فونكس_داوبل_SHA_256_هاش` | `multihash.funcs.DoubleSHA256Hash` | دالة |
| `مولتيهاش_فونكس_داوبل_SHA_256_هاش_انسخ` | `multihash.funcs.DoubleSHA256Hash.copy` | دالة |
| `مولتيهاش_فونكس_داوبل_SHA_256_هاش_حدّث` | `multihash.funcs.DoubleSHA256Hash.update` | دالة |
| `مولتيهاش_فونكس_داوبل_SHA_256_هاش_ديجيست` | `multihash.funcs.DoubleSHA256Hash.digest` | دالة |
| `مولتيهاش_فونكس_داوبل_SHA_256_هاش_هيكسديجيست` | `multihash.funcs.DoubleSHA256Hash.hexdigest` | دالة |
| `مولتيهاش_فونكس_شاك_هاش` | `multihash.funcs.ShakeHash` | دالة |
| `مولتيهاش_فونكس_شاك_هاش_انسخ` | `multihash.funcs.ShakeHash.copy` | دالة |
| `مولتيهاش_فونكس_شاك_هاش_حدّث` | `multihash.funcs.ShakeHash.update` | دالة |
| `مولتيهاش_فونكس_شاك_هاش_ديجيست` | `multihash.funcs.ShakeHash.digest` | دالة |
| `مولتيهاش_فونكس_شاك_هاش_هيكسديجيست` | `multihash.funcs.ShakeHash.hexdigest` | دالة |
| `مولتيهاش_فونكس_فونك` | `multihash.funcs.Func` | دالة |
| `مولتيهاش_فونكس_فونك_ريج` | `multihash.funcs.FuncReg` | دالة |
| `مولتيهاش_فونكس_فونك_ريج_جلب` | `multihash.funcs.FuncReg.get` | دالة |
| `مولتيهاش_فونكس_فونك_ريج_ريجيستير` | `multihash.funcs.FuncReg.register` | دالة |
| `مولتيهاش_فونكس_فونك_ريج_ريجيستير_فاريابل_حجم` | `multihash.funcs.FuncReg.register_variable_size` | دالة |
| `مولتيهاش_فونكس_فونك_ريج_ريسيت` | `multihash.funcs.FuncReg.reset` | دالة |
| `مولتيهاش_فونكس_فونك_ريج_فونك_فروم_هاش` | `multihash.funcs.FuncReg.func_from_hash` | دالة |
| `مولتيهاش_فونكس_فونك_ريج_هاش_فروم_فونك` | `multihash.funcs.FuncReg.hash_from_func` | دالة |
| `مولتيهاش_فونكس_فونك_ريج_هل_فاريابل_حجم` | `multihash.funcs.FuncReg.is_variable_size` | دالة |
| `مولتيهاش_فونكس_فونك_ريج_ونريجيستير` | `multihash.funcs.FuncReg.unregister` | دالة |
| `مولتيهاش_فونكس_مورمور_3_128_هاش` | `multihash.funcs.Murmur3_128Hash` | دالة |
| `مولتيهاش_فونكس_مورمور_3_128_هاش_انسخ` | `multihash.funcs.Murmur3_128Hash.copy` | دالة |
| `مولتيهاش_فونكس_مورمور_3_128_هاش_حدّث` | `multihash.funcs.Murmur3_128Hash.update` | دالة |
| `مولتيهاش_فونكس_مورمور_3_128_هاش_ديجيست` | `multihash.funcs.Murmur3_128Hash.digest` | دالة |
| `مولتيهاش_فونكس_مورمور_3_128_هاش_هيكسديجيست` | `multihash.funcs.Murmur3_128Hash.hexdigest` | دالة |
| `مولتيهاش_فونكس_مورمور_3_32_هاش` | `multihash.funcs.Murmur3_32Hash` | دالة |
| `مولتيهاش_فونكس_مورمور_3_32_هاش_انسخ` | `multihash.funcs.Murmur3_32Hash.copy` | دالة |
| `مولتيهاش_فونكس_مورمور_3_32_هاش_حدّث` | `multihash.funcs.Murmur3_32Hash.update` | دالة |
| `مولتيهاش_فونكس_مورمور_3_32_هاش_ديجيست` | `multihash.funcs.Murmur3_32Hash.digest` | دالة |
| `مولتيهاش_فونكس_مورمور_3_32_هاش_هيكسديجيست` | `multihash.funcs.Murmur3_32Hash.hexdigest` | دالة |
| `مولتيهاش_فونكس_يدينتيتي_هاش` | `multihash.funcs.IdentityHash` | دالة |
| `مولتيهاش_فونكس_يدينتيتي_هاش_انسخ` | `multihash.funcs.IdentityHash.copy` | دالة |
| `مولتيهاش_فونكس_يدينتيتي_هاش_حدّث` | `multihash.funcs.IdentityHash.update` | دالة |
| `مولتيهاش_فونكس_يدينتيتي_هاش_ديجيست` | `multihash.funcs.IdentityHash.digest` | دالة |
| `مولتيهاش_فونكس_يدينتيتي_هاش_هيكسديجيست` | `multihash.funcs.IdentityHash.hexdigest` | دالة |
| `مولتيهاش_مولتيهاش_إلى_ب_58_نص` | `multihash.multihash.to_b58_string` | دالة |
| `مولتيهاش_مولتيهاش_إلى_هيكس_نص` | `multihash.multihash.to_hex_string` | دالة |
| `مولتيهاش_مولتيهاش_جديد_ريدير` | `multihash.multihash.new_reader` | دالة |
| `مولتيهاش_مولتيهاش_جديد_وريتير` | `multihash.multihash.new_writer` | دالة |
| `مولتيهاش_مولتيهاش_جلب_بريفيكس` | `multihash.multihash.get_prefix` | دالة |
| `مولتيهاش_مولتيهاش_ديجيست` | `multihash.multihash.digest` | دالة |
| `مولتيهاش_مولتيهاش_ديكود` | `multihash.multihash.decode` | دالة |
| `مولتيهاش_مولتيهاش_فروم_ب_58_نص` | `multihash.multihash.from_b58_string` | دالة |
| `مولتيهاش_مولتيهاش_فروم_جسون` | `multihash.multihash.from_json` | دالة |
| `مولتيهاش_مولتيهاش_فروم_هيكس_نص` | `multihash.multihash.from_hex_string` | دالة |
| `مولتيهاش_مولتيهاش_كاست` | `multihash.multihash.cast` | دالة |
| `مولتيهاش_مولتيهاش_كويرك_كود` | `multihash.multihash.coerce_code` | دالة |
| `مولتيهاش_مولتيهاش_مجموع` | `multihash.multihash.sum` | دالة |
| `مولتيهاش_مولتيهاش_مجموع_تدفق` | `multihash.multihash.sum_stream` | دالة |
| `مولتيهاش_مولتيهاش_مه_فروم_بايتات` | `multihash.multihash.mh_from_bytes` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش` | `multihash.multihash.Multihash` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_إلى_جسون` | `multihash.multihash.Multihash.to_json` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_اقرأ` | `multihash.multihash.Multihash.read` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_اكتب` | `multihash.multihash.Multihash.write` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ريدير` | `multihash.multihash.MultihashReader` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ريدير_اقرأ` | `multihash.multihash.MultihashReader.read` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ريدير_اقرأ_مولتيهاش` | `multihash.multihash.MultihashReader.ReadMultihash` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ريدير_اقرأ_مولتيهاش_2` | `multihash.multihash.MultihashReader.read_multihash` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ضبط` | `multihash.multihash.MultihashSet` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ضبط_أضف` | `multihash.multihash.MultihashSet.Add` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ضبط_أضف_2` | `multihash.multihash.MultihashSet.add` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ضبط_اتحاد` | `multihash.multihash.MultihashSet.union` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ضبط_احذف` | `multihash.multihash.MultihashSet.Remove` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ضبط_احذف_2` | `multihash.multihash.MultihashSet.remove` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ضبط_امسح` | `multihash.multihash.MultihashSet.clear` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ضبط_تجاهل` | `multihash.multihash.MultihashSet.discard` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ضبط_تقاطع` | `multihash.multihash.MultihashSet.intersection` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ضبط_فرق` | `multihash.multihash.MultihashSet.difference` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ضبط_فور_يتش` | `multihash.multihash.MultihashSet.ForEach` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ضبط_فور_يتش_2` | `multihash.multihash.MultihashSet.for_each` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ضبط_فيسيت` | `multihash.multihash.MultihashSet.Visit` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ضبط_فيسيت_2` | `multihash.multihash.MultihashSet.visit` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ضبط_كل` | `multihash.multihash.MultihashSet.All` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ضبط_متماثل_فرق` | `multihash.multihash.MultihashSet.symmetric_difference` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ضبط_يملك` | `multihash.multihash.MultihashSet.Has` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_فيريفي` | `multihash.multihash.Multihash.verify` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_وريتير` | `multihash.multihash.MultihashWriter` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_وريتير_اكتب` | `multihash.multihash.MultihashWriter.write` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_وريتير_اكتب_مولتيهاش` | `multihash.multihash.MultihashWriter.WriteMultihash` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_وريتير_اكتب_مولتيهاش_2` | `multihash.multihash.MultihashWriter.write_multihash` | دالة |
| `مولتيهاش_مولتيهاش_مولتيهاش_ينكود` | `multihash.multihash.Multihash.encode` | دالة |
| `مولتيهاش_مولتيهاش_هل_اب_كود` | `multihash.multihash.is_app_code` | دالة |
| `مولتيهاش_مولتيهاش_هل_فاليد` | `multihash.multihash.is_valid` | دالة |
| `مولتيهاش_مولتيهاش_هل_فاليد_كود` | `multihash.multihash.is_valid_code` | دالة |
| `مولتيهاش_مولتيهاش_ينكود` | `multihash.multihash.encode` | دالة |
| `مولتيهاش_يكسيبتيونس_ترونكاتيون_خطأ` | `multihash.exceptions.TruncationError` | دالة |
| `مولتيهاش_يكسيبتيونس_مولتيهاش_خطأ` | `multihash.exceptions.MultihashError` | دالة |
| `مولتيهاش_يكسيبتيونس_هاش_كومبوتاتيون_خطأ` | `multihash.exceptions.HashComputationError` | دالة |
| `مولتيهاش_يكسيبتيونس_ونسوبورتيد_كود_خطأ` | `multihash.exceptions.UnsupportedCodeError` | دالة |
| `مولتيهاش_يكسيبتيونس_ينفاليد_مولتيهاش_خطأ` | `multihash.exceptions.InvalidMultihashError` | دالة |
| `مولتيهاش_أساس_58_XRP_الفابيت` | `multihash.base58.XRP_ALPHABET` | ثابت |
| `مولتيهاش_أساس_58_بيتكوين_الفابيت` | `multihash.base58.BITCOIN_ALPHABET` | ثابت |
| `مولتيهاش_أساس_58_ريبل_الفابيت` | `multihash.base58.RIPPLE_ALPHABET` | ثابت |
| `مولتيهاش_فونكس_بلاك_3_هاش_MAX_SIZE` | `multihash.funcs.Blake3Hash.MAX_SIZE` | ثابت |
