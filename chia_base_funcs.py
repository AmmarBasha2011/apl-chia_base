"""مولّد تلقائياً — مكتبة chia_base لـ APL.

مكتبة chia_base للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chia_base، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHIA_BASE_FUNCS = {
    "تشيا_أساس_اتومس_ستروكت_تدفق_ستروكت_تدفق": "chia_base.atoms.struct_stream.struct_stream",
    "تشيا_أساس_اتومس_ستروكت_تدفق_ستروكت_تدفق_بارس": "chia_base.atoms.struct_stream.struct_stream.parse",
    "تشيا_أساس_اتومس_سيزيد_بايتات_بايتات_32": "chia_base.atoms.sized_bytes.bytes32",
    "تشيا_أساس_اتومس_سيزيد_بايتات_سيزيد_بايتات": "chia_base.atoms.sized_bytes.SizedBytes",
    "تشيا_أساس_اتومس_سيزيد_بايتات_سيزيد_بايتات_بارس": "chia_base.atoms.sized_bytes.SizedBytes.parse",
    "تشيا_أساس_اتومس_ينتس_صحيح_16": "chia_base.atoms.ints.int16",
    "تشيا_أساس_اتومس_ينتس_صحيح_32": "chia_base.atoms.ints.int32",
    "تشيا_أساس_اتومس_ينتس_صحيح_64": "chia_base.atoms.ints.int64",
    "تشيا_أساس_اتومس_ينتس_صحيح_8": "chia_base.atoms.ints.int8",
    "تشيا_أساس_اتومس_ينتس_وينت_16": "chia_base.atoms.ints.uint16",
    "تشيا_أساس_اتومس_ينتس_وينت_32": "chia_base.atoms.ints.uint32",
    "تشيا_أساس_اتومس_ينتس_وينت_64": "chia_base.atoms.ints.uint64",
    "تشيا_أساس_اتومس_ينتس_وينت_8": "chia_base.atoms.ints.uint8",
    "تشيا_أساس_بلس_12_381_بلس_بوبليك_مفتاح_BLS_بوبليك_مفتاح": "chia_base.bls12_381.bls_public_key.BLSPublicKey",
    "تشيا_أساس_بلس_12_381_بلس_بوبليك_مفتاح_BLS_بوبليك_مفتاح_اس_بيتش_32_م": "chia_base.bls12_381.bls_public_key.BLSPublicKey.as_bech32m",
    "تشيا_أساس_بلس_12_381_بلس_بوبليك_مفتاح_BLS_بوبليك_مفتاح_بارس": "chia_base.bls12_381.bls_public_key.BLSPublicKey.parse",
    "تشيا_أساس_بلس_12_381_بلس_بوبليك_مفتاح_BLS_بوبليك_مفتاح_تدفق": "chia_base.bls12_381.bls_public_key.BLSPublicKey.stream",
    "تشيا_أساس_بلس_12_381_بلس_بوبليك_مفتاح_BLS_بوبليك_مفتاح_تشيلد": "chia_base.bls12_381.bls_public_key.BLSPublicKey.child",
    "تشيا_أساس_بلس_12_381_بلس_بوبليك_مفتاح_BLS_بوبليك_مفتاح_تشيلد_فور_مسار": "chia_base.bls12_381.bls_public_key.BLSPublicKey.child_for_path",
    "تشيا_أساس_بلس_12_381_بلس_بوبليك_مفتاح_BLS_بوبليك_مفتاح_جينيراتور": "chia_base.bls12_381.bls_public_key.BLSPublicKey.generator",
    "تشيا_أساس_بلس_12_381_بلس_بوبليك_مفتاح_BLS_بوبليك_مفتاح_زيرو": "chia_base.bls12_381.bls_public_key.BLSPublicKey.zero",
    "تشيا_أساس_بلس_12_381_بلس_بوبليك_مفتاح_BLS_بوبليك_مفتاح_فروم_بايتات": "chia_base.bls12_381.bls_public_key.BLSPublicKey.from_bytes",
    "تشيا_أساس_بلس_12_381_بلس_بوبليك_مفتاح_BLS_بوبليك_مفتاح_فروم_بيتش_32_م": "chia_base.bls12_381.bls_public_key.BLSPublicKey.from_bech32m",
    "تشيا_أساس_بلس_12_381_بلس_بوبليك_مفتاح_BLS_بوبليك_مفتاح_فينجيربرينت": "chia_base.bls12_381.bls_public_key.BLSPublicKey.fingerprint",
    "تشيا_أساس_بلس_12_381_بلس_سيجناتور_BLS_سيجناتور": "chia_base.bls12_381.bls_signature.BLSSignature",
    "تشيا_أساس_بلس_12_381_بلس_سيجناتور_BLS_سيجناتور_بارس": "chia_base.bls12_381.bls_signature.BLSSignature.parse",
    "تشيا_أساس_بلس_12_381_بلس_سيجناتور_BLS_سيجناتور_تدفق": "chia_base.bls12_381.bls_signature.BLSSignature.stream",
    "تشيا_أساس_بلس_12_381_بلس_سيجناتور_BLS_سيجناتور_جينيراتور": "chia_base.bls12_381.bls_signature.BLSSignature.generator",
    "تشيا_أساس_بلس_12_381_بلس_سيجناتور_BLS_سيجناتور_زيرو": "chia_base.bls12_381.bls_signature.BLSSignature.zero",
    "تشيا_أساس_بلس_12_381_بلس_سيجناتور_BLS_سيجناتور_فاليدات": "chia_base.bls12_381.bls_signature.BLSSignature.validate",
    "تشيا_أساس_بلس_12_381_بلس_سيجناتور_BLS_سيجناتور_فروم_بايتات": "chia_base.bls12_381.bls_signature.BLSSignature.from_bytes",
    "تشيا_أساس_بلس_12_381_بلس_سيجناتور_BLS_سيجناتور_فيريفي": "chia_base.bls12_381.bls_signature.BLSSignature.verify",
    "تشيا_أساس_بلس_12_381_بلس_سيكريت_يكسبونينت_BLS_سيكريت_يكسبونينت": "chia_base.bls12_381.bls_secret_exponent.BLSSecretExponent",
    "تشيا_أساس_بلس_12_381_بلس_سيكريت_يكسبونينت_BLS_سيكريت_يكسبونينت_اس_بيتش_32_م": "chia_base.bls12_381.bls_secret_exponent.BLSSecretExponent.as_bech32m",
    "تشيا_أساس_بلس_12_381_بلس_سيكريت_يكسبونينت_BLS_سيكريت_يكسبونينت_بارس": "chia_base.bls12_381.bls_secret_exponent.BLSSecretExponent.parse",
    "تشيا_أساس_بلس_12_381_بلس_سيكريت_يكسبونينت_BLS_سيكريت_يكسبونينت_بوبليك_مفتاح": "chia_base.bls12_381.bls_secret_exponent.BLSSecretExponent.public_key",
    "تشيا_أساس_بلس_12_381_بلس_سيكريت_يكسبونينت_BLS_سيكريت_يكسبونينت_تدفق": "chia_base.bls12_381.bls_secret_exponent.BLSSecretExponent.stream",
    "تشيا_أساس_بلس_12_381_بلس_سيكريت_يكسبونينت_BLS_سيكريت_يكسبونينت_تشيلد": "chia_base.bls12_381.bls_secret_exponent.BLSSecretExponent.child",
    "تشيا_أساس_بلس_12_381_بلس_سيكريت_يكسبونينت_BLS_سيكريت_يكسبونينت_تشيلد_فور_مسار": "chia_base.bls12_381.bls_secret_exponent.BLSSecretExponent.child_for_path",
    "تشيا_أساس_بلس_12_381_بلس_سيكريت_يكسبونينت_BLS_سيكريت_يكسبونينت_زيرو": "chia_base.bls12_381.bls_secret_exponent.BLSSecretExponent.zero",
    "تشيا_أساس_بلس_12_381_بلس_سيكريت_يكسبونينت_BLS_سيكريت_يكسبونينت_سيجن": "chia_base.bls12_381.bls_secret_exponent.BLSSecretExponent.sign",
    "تشيا_أساس_بلس_12_381_بلس_سيكريت_يكسبونينت_BLS_سيكريت_يكسبونينت_سيكريت_يكسبونينت": "chia_base.bls12_381.bls_secret_exponent.BLSSecretExponent.secret_exponent",
    "تشيا_أساس_بلس_12_381_بلس_سيكريت_يكسبونينت_BLS_سيكريت_يكسبونينت_فروم_بايتات": "chia_base.bls12_381.bls_secret_exponent.BLSSecretExponent.from_bytes",
    "تشيا_أساس_بلس_12_381_بلس_سيكريت_يكسبونينت_BLS_سيكريت_يكسبونينت_فروم_بيتش_32_م": "chia_base.bls12_381.bls_secret_exponent.BLSSecretExponent.from_bech32m",
    "تشيا_أساس_بلس_12_381_بلس_سيكريت_يكسبونينت_BLS_سيكريت_يكسبونينت_فروم_سيد": "chia_base.bls12_381.bls_secret_exponent.BLSSecretExponent.from_seed",
    "تشيا_أساس_بلس_12_381_بلس_سيكريت_يكسبونينت_BLS_سيكريت_يكسبونينت_فروم_صحيح": "chia_base.bls12_381.bls_secret_exponent.BLSSecretExponent.from_int",
    "تشيا_أساس_بلس_12_381_بلس_سيكريت_يكسبونينت_BLS_سيكريت_يكسبونينت_فينجيربرينت": "chia_base.bls12_381.bls_secret_exponent.BLSSecretExponent.fingerprint",
    "تشيا_أساس_بلس_12_381_بلس_سيكريت_يكسبونينت_BLS_سيكريت_يكسبونينت_هاردينيد_تشيلد": "chia_base.bls12_381.bls_secret_exponent.BLSSecretExponent.hardened_child",
    "تشيا_أساس_بلس_12_381_سيكريت_مفتاح_وتيلس_بريفات_مفتاح_فروم_صحيح": "chia_base.bls12_381.secret_key_utils.private_key_from_int",
    "تشيا_أساس_بلس_12_381_سيكريت_مفتاح_وتيلس_بوبليك_مفتاح_فروم_صحيح": "chia_base.bls12_381.secret_key_utils.public_key_from_int",
    "تشيا_أساس_كبينكود_بارسير_بارس_بايتات": "chia_base.cbincode.parser.parse_bytes",
    "تشيا_أساس_كبينكود_بارسير_بارس_نص": "chia_base.cbincode.parser.parse_str",
    "تشيا_أساس_كبينكود_بارسير_بارسير_فور_اتحاد": "chia_base.cbincode.parser.parser_for_union",
    "تشيا_أساس_كبينكود_بارسير_بارسير_فور_داتاكلاس": "chia_base.cbincode.parser.parser_for_dataclass",
    "تشيا_أساس_كبينكود_بارسير_بارسير_فور_صف": "chia_base.cbincode.parser.parser_for_tuple",
    "تشيا_أساس_كبينكود_بارسير_بارسير_فور_قائمة": "chia_base.cbincode.parser.parser_for_list",
    "تشيا_أساس_كبينكود_بارسير_بارسير_نوع_تري": "chia_base.cbincode.parser.parser_type_tree",
    "تشيا_أساس_كبينكود_بارسير_ماك_بارسير": "chia_base.cbincode.parser.make_parser",
    "تشيا_أساس_كبينكود_بارسير_يكسترا_بارسيرس": "chia_base.cbincode.parser.extra_parsers",
    "تشيا_أساس_كبينكود_ستريمير_تدفق_بايتات": "chia_base.cbincode.streamer.stream_bytes",
    "تشيا_أساس_كبينكود_ستريمير_تدفق_نص": "chia_base.cbincode.streamer.stream_str",
    "تشيا_أساس_كبينكود_ستريمير_ستريمير_فور_اتحاد": "chia_base.cbincode.streamer.streamer_for_union",
    "تشيا_أساس_كبينكود_ستريمير_ستريمير_فور_داتاكلاس": "chia_base.cbincode.streamer.streamer_for_dataclass",
    "تشيا_أساس_كبينكود_ستريمير_ستريمير_فور_صف": "chia_base.cbincode.streamer.streamer_for_tuple",
    "تشيا_أساس_كبينكود_ستريمير_ستريمير_فور_قائمة": "chia_base.cbincode.streamer.streamer_for_list",
    "تشيا_أساس_كبينكود_ستريمير_ستريمير_نوع_تري": "chia_base.cbincode.streamer.streamer_type_tree",
    "تشيا_أساس_كبينكود_ستريمير_سيلف_تدفق": "chia_base.cbincode.streamer.self_stream",
    "تشيا_أساس_كبينكود_ستريمير_ماك_ستريمير": "chia_base.cbincode.streamer.make_streamer",
    "تشيا_أساس_كبينكود_ستريمير_يكسترا_ستريميرس": "chia_base.cbincode.streamer.extra_streamers",
    "تشيا_أساس_كبينكود_وتيل_إلى_بايتات": "chia_base.cbincode.util.to_bytes",
    "تشيا_أساس_كبينكود_وتيل_إلى_هيكس": "chia_base.cbincode.util.to_hex",
    "تشيا_أساس_كبينكود_وتيل_فروم_بايتات": "chia_base.cbincode.util.from_bytes",
    "تشيا_أساس_كبينكود_وتيل_فروم_هيكس": "chia_base.cbincode.util.from_hex",
    "تشيا_أساس_كور_سبيند_بوندل_سبيند_بوندل": "chia_base.core.spend_bundle.SpendBundle",
    "تشيا_أساس_كور_كوين_سبيند_كوين_سبيند": "chia_base.core.coin_spend.CoinSpend",
    "تشيا_أساس_كور_كوين_كوين": "chia_base.core.coin.Coin",
    "تشيا_أساس_كور_كوين_كوين_اسم": "chia_base.core.coin.Coin.name",
    "تشيا_أساس_كونتريب_بيتش_32_م_بيتش_32_إنشاء_تشيكسوم": "chia_base.contrib.bech32m.bech32_create_checksum",
    "تشيا_أساس_كونتريب_بيتش_32_م_بيتش_32_بوليمود": "chia_base.contrib.bech32m.bech32_polymod",
    "تشيا_أساس_كونتريب_بيتش_32_م_بيتش_32_ديكود": "chia_base.contrib.bech32m.bech32_decode",
    "تشيا_أساس_كونتريب_بيتش_32_م_بيتش_32_فيريفي_تشيكسوم": "chia_base.contrib.bech32m.bech32_verify_checksum",
    "تشيا_أساس_كونتريب_بيتش_32_م_بيتش_32_هرب_يكسباند": "chia_base.contrib.bech32m.bech32_hrp_expand",
    "تشيا_أساس_كونتريب_بيتش_32_م_بيتش_32_ينكود": "chia_base.contrib.bech32m.bech32_encode",
    "تشيا_أساس_كونتريب_بيتش_32_م_ديكود": "chia_base.contrib.bech32m.decode",
    "تشيا_أساس_كونتريب_بيتش_32_م_كونفيرتبيتس": "chia_base.contrib.bech32m.convertbits",
    "تشيا_أساس_كونتريب_بيتش_32_م_ينكود": "chia_base.contrib.bech32m.encode",
    "تشيا_أساس_كونتريب_بيتش_32_م_ينكودينج": "chia_base.contrib.bech32m.Encoding",
    "تشيا_أساس_ميتا_نوع_تري_نوع_تري": "chia_base.meta.type_tree.TypeTree",
    "تشيا_أساس_ميتا_وبتيونال_وبتيونال_فروم_اتحاد": "chia_base.meta.optional.optional_from_union",
    "تشيا_أساس_وتيل_بيتش_32_بيتش_32_ديكود": "chia_base.util.bech32.bech32_decode",
    "تشيا_أساس_وتيل_بيتش_32_بيتش_32_ينكود": "chia_base.util.bech32.bech32_encode",
    "تشيا_أساس_وتيل_ستد_هاش_ستد_هاش": "chia_base.util.std_hash.std_hash",
}

CHIA_BASE_CONSTS = {
    "تشيا_أساس_اتومس_ينتس_صحيح_16_PACK": "chia_base.atoms.ints.int16.PACK",
    "تشيا_أساس_اتومس_ينتس_صحيح_32_PACK": "chia_base.atoms.ints.int32.PACK",
    "تشيا_أساس_اتومس_ينتس_صحيح_64_PACK": "chia_base.atoms.ints.int64.PACK",
    "تشيا_أساس_اتومس_ينتس_صحيح_8_PACK": "chia_base.atoms.ints.int8.PACK",
    "تشيا_أساس_اتومس_ينتس_وينت_16_PACK": "chia_base.atoms.ints.uint16.PACK",
    "تشيا_أساس_اتومس_ينتس_وينت_32_PACK": "chia_base.atoms.ints.uint32.PACK",
    "تشيا_أساس_اتومس_ينتس_وينت_64_PACK": "chia_base.atoms.ints.uint64.PACK",
    "تشيا_أساس_اتومس_ينتس_وينت_8_PACK": "chia_base.atoms.ints.uint8.PACK",
    "تشيا_أساس_بلس_12_381_بلس_بوبليك_مفتاح_بيتش32م_بوبليك_KEY_بريفيكس": "chia_base.bls12_381.bls_public_key.BECH32M_PUBLIC_KEY_PREFIX",
    "تشيا_أساس_بلس_12_381_بلس_سيجناتور_زيرو96": "chia_base.bls12_381.bls_signature.ZERO96",
    "تشيا_أساس_بلس_12_381_بلس_سيكريت_يكسبونينت_بيتش32م_سيكريت_يكسبونينت_بريفيكس": "chia_base.bls12_381.bls_secret_exponent.BECH32M_SECRET_EXPONENT_PREFIX",
    "تشيا_أساس_بلس_12_381_سيكريت_مفتاح_وتيلس_GROUP_ORDER": "chia_base.bls12_381.secret_key_utils.GROUP_ORDER",
    "تشيا_أساس_كور_كونلانج_AGG_SIG_ME": "chia_base.core.conlang.AGG_SIG_ME",
    "تشيا_أساس_كور_كونلانج_AGG_SIG_ونساف": "chia_base.core.conlang.AGG_SIG_UNSAFE",
    "تشيا_أساس_كور_كونلانج_إنشاء_COIN": "chia_base.core.conlang.CREATE_COIN",
    "تشيا_أساس_كور_كونلانج_إنشاء_COIN_اناونسيمينت": "chia_base.core.conlang.CREATE_COIN_ANNOUNCEMENT",
    "تشيا_أساس_كور_كونلانج_إنشاء_بوزل_اناونسيمينت": "chia_base.core.conlang.CREATE_PUZZLE_ANNOUNCEMENT",
    "تشيا_أساس_كور_كونلانج_اسيرت_COIN_اناونسيمينت": "chia_base.core.conlang.ASSERT_COIN_ANNOUNCEMENT",
    "تشيا_أساس_كور_كونلانج_اسيرت_MY_COIN_ID": "chia_base.core.conlang.ASSERT_MY_COIN_ID",
    "تشيا_أساس_كور_كونلانج_اسيرت_MY_اماونت": "chia_base.core.conlang.ASSERT_MY_AMOUNT",
    "تشيا_أساس_كور_كونلانج_اسيرت_MY_بارينت_ID": "chia_base.core.conlang.ASSERT_MY_PARENT_ID",
    "تشيا_أساس_كور_كونلانج_اسيرت_MY_بوزليهاش": "chia_base.core.conlang.ASSERT_MY_PUZZLEHASH",
    "تشيا_أساس_كور_كونلانج_اسيرت_بوزل_اناونسيمينت": "chia_base.core.conlang.ASSERT_PUZZLE_ANNOUNCEMENT",
    "تشيا_أساس_كور_كونلانج_اسيرت_ثوانٍ_ابسولوت": "chia_base.core.conlang.ASSERT_SECONDS_ABSOLUTE",
    "تشيا_أساس_كور_كونلانج_اسيرت_ثوانٍ_ريلاتيف": "chia_base.core.conlang.ASSERT_SECONDS_RELATIVE",
    "تشيا_أساس_كور_كونلانج_اسيرت_هيغت_ابسولوت": "chia_base.core.conlang.ASSERT_HEIGHT_ABSOLUTE",
    "تشيا_أساس_كور_كونلانج_اسيرت_هيغت_ريلاتيف": "chia_base.core.conlang.ASSERT_HEIGHT_RELATIVE",
    "تشيا_أساس_كور_كونلانج_ريسيرف_FEE": "chia_base.core.conlang.RESERVE_FEE",
    "تشيا_أساس_كونتريب_بيتش_32_م_بيتش32م_CONST": "chia_base.contrib.bech32m.BECH32M_CONST",
    "تشيا_أساس_كونتريب_بيتش_32_م_تشارسيت": "chia_base.contrib.bech32m.CHARSET",
    "تشيا_أساس_كونتريب_بيتش_32_م_ينكودينج_بيتش32": "chia_base.contrib.bech32m.Encoding.BECH32",
    "تشيا_أساس_كونتريب_بيتش_32_م_ينكودينج_بيتش32م": "chia_base.contrib.bech32m.Encoding.BECH32M",
}

IMPORT_MODULES = ['chia_base', 'chia_base.atoms.hexbytes', 'chia_base.atoms.ints', 'chia_base.atoms.sized_bytes', 'chia_base.atoms.struct_stream', 'chia_base.bls12_381.bls_public_key', 'chia_base.bls12_381.bls_secret_exponent', 'chia_base.bls12_381.bls_signature', 'chia_base.bls12_381.secret_key_utils', 'chia_base.cbincode.parser', 'chia_base.cbincode.streamer', 'chia_base.cbincode.util', 'chia_base.contrib.bech32m', 'chia_base.core.coin', 'chia_base.core.coin_spend', 'chia_base.core.conlang', 'chia_base.core.spend_bundle', 'chia_base.meta.optional', 'chia_base.meta.type_tree', 'chia_base.util.bech32', 'chia_base.util.std_hash']
IMPORT_CHECK = r"(?<![\w.])(?:chia_base)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHIA_BASE_HELP = [
    "# chia_base - مكتبة chia_base للغة APL",
]

_CHIA_BASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chia_base_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHIA_BASE_CONSTS:
        return CHIA_BASE_CONSTS[word]
    if word in CHIA_BASE_FUNCS:
        return CHIA_BASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHIA_BASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHIA_BASE_TOKEN.sub(_chia_base_replace, text)
