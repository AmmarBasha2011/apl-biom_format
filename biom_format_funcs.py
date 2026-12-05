"""مولّد تلقائياً — مكتبة biom_format لـ APL.

مكتبة biom للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية biom، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BIOM_FORMAT_FUNCS = {
    "بيوم_استثناء_بيوم_استثناء": "biom.exception.BiomException",
    "بيوم_استثناء_بيوم_بارس_استثناء": "biom.exception.BiomParseException",
    "بيوم_استثناء_تابل_استثناء": "biom.exception.TableException",
    "بيوم_استثناء_ديسجوينت_ID_خطأ": "biom.exception.DisjointIDError",
    "بيوم_استثناء_ونكنون_ID_خطأ": "biom.exception.UnknownIDError",
    "بيوم_استثناء_ونكنون_اكسيس_خطأ": "biom.exception.UnknownAxisError",
    "بيوم_استثناء_ينفاليد_سبارس_باكيند_استثناء": "biom.exception.InvalidSparseBackendException",
    "بيوم_بارس_بارس_بيوم_تابل": "biom.parse.parse_biom_table",
    "بيوم_بارس_بارس_وك": "biom.parse.parse_uc",
    "بيوم_بارس_بيوم_ميتا_إلى_نص": "biom.parse.biom_meta_to_string",
    "بيوم_بارس_جلب_اكسيس_ينديسيس": "biom.parse.get_axis_indices",
    "بيوم_بارس_جينيراتيدبي": "biom.parse.generatedby",
    "بيوم_بارس_حمّل_تابل": "biom.parse.load_table",
    "بيوم_بارس_ديريكت_بارس_مفتاح": "biom.parse.direct_parse_key",
    "بيوم_بارس_ديريكت_شريحة_بيانات": "biom.parse.direct_slice_data",
    "بيوم_بارس_ساف_تابل": "biom.parse.save_table",
    "بيوم_بارس_ستريب_ف": "biom.parse.strip_f",
    "بيوم_بارس_سك_بيب_سيباراتيد": "biom.parse.sc_pipe_separated",
    "بيوم_بارس_كونفيرت_بيوم_إلى_تابل": "biom.parse.convert_biom_to_table",
    "بيوم_بارس_كونفيرت_تابل_إلى_بيوم": "biom.parse.convert_table_to_biom",
    "بيوم_بارس_ميتاداتا_طبّق": "biom.parse.MetadataMap",
    "بيوم_بارس_ميتاداتا_طبّق_فروم_ملف": "biom.parse.MetadataMap.from_file",
    "بيوم_تابل_تابل": "biom.table.Table",
    "بيوم_تابل_تابل_أدنى": "biom.table.Table.min",
    "بيوم_تابل_تابل_أضف_جمّع_ميتاداتا": "biom.table.Table.add_group_metadata",
    "بيوم_تابل_تابل_أضف_ميتاداتا": "biom.table.Table.add_metadata",
    "بيوم_تابل_تابل_أقصى": "biom.table.Table.max",
    "بيوم_تابل_تابل_إلى_انداتا": "biom.table.Table.to_anndata",
    "بيوم_تابل_تابل_إلى_تسف": "biom.table.Table.to_tsv",
    "بيوم_تابل_تابل_إلى_جسون": "biom.table.Table.to_json",
    "بيوم_تابل_تابل_إلى_داتافرام": "biom.table.Table.to_dataframe",
    "بيوم_تابل_تابل_إلى_هدف_5": "biom.table.Table.to_hdf5",
    "بيوم_تابل_تابل_احذف_يمبتي": "biom.table.Table.remove_empty",
    "بيوم_تابل_تابل_اطوِ": "biom.table.Table.collapse",
    "بيوم_تابل_تابل_اليجن_إلى": "biom.table.Table.align_to",
    "بيوم_تابل_تابل_اليجن_إلى_داتافرام": "biom.table.Table.align_to_dataframe",
    "بيوم_تابل_تابل_اليجن_تري": "biom.table.Table.align_tree",
    "بيوم_تابل_تابل_انسخ": "biom.table.Table.copy",
    "بيوم_تابل_تابل_با": "biom.table.Table.pa",
    "بيوم_تابل_تابل_بدّل": "biom.table.Table.transpose",
    "بيوم_تابل_تابل_بيانات": "biom.table.Table.data",
    "بيوم_تابل_تابل_ترانسفورم": "biom.table.Table.transform",
    "بيوم_تابل_تابل_تكرار": "biom.table.Table.iter",
    "بيوم_تابل_تابل_تكرار_بيانات": "biom.table.Table.iter_data",
    "بيوم_تابل_تابل_تكرار_بيرويس": "biom.table.Table.iter_pairwise",
    "بيوم_تابل_تابل_جلب_تابل_دينسيتي": "biom.table.Table.get_table_density",
    "بيوم_تابل_تابل_جلب_قيمة_حسب_يدس": "biom.table.Table.get_value_by_ids",
    "بيوم_تابل_تابل_جمّع_ميتاداتا": "biom.table.Table.group_metadata",
    "بيوم_تابل_تابل_حدّث_يدس": "biom.table.Table.update_ids",
    "بيوم_تابل_تابل_ديسكريبتيف_يكواليتي": "biom.table.Table.descriptive_equality",
    "بيوم_تابل_تابل_ديل_ميتاداتا": "biom.table.Table.del_metadata",
    "بيوم_تابل_تابل_ديليميتيد_سيلف": "biom.table.Table.delimited_self",
    "بيوم_تابل_تابل_رأس": "biom.table.Table.head",
    "بيوم_تابل_تابل_رانكداتا": "biom.table.Table.rankdata",
    "بيوم_تابل_تابل_رتّب": "biom.table.Table.sort",
    "بيوم_تابل_تابل_رتّب_وردير": "biom.table.Table.sort_order",
    "بيوم_تابل_تابل_ريدوك": "biom.table.Table.reduce",
    "بيوم_تابل_تابل_سوبسامبل": "biom.table.Table.subsample",
    "بيوم_تابل_تابل_صفّي": "biom.table.Table.filter",
    "بيوم_تابل_تابل_طول": "biom.table.Table.length",
    "بيوم_تابل_تابل_فروم_ادجاسينسي": "biom.table.Table.from_adjacency",
    "بيوم_تابل_تابل_فروم_تسف": "biom.table.Table.from_tsv",
    "بيوم_تابل_تابل_فروم_جسون": "biom.table.Table.from_json",
    "بيوم_تابل_تابل_فروم_هدف_5": "biom.table.Table.from_hdf5",
    "بيوم_تابل_تابل_فهرس": "biom.table.Table.index",
    "بيوم_تابل_تابل_قسّم": "biom.table.Table.partition",
    "بيوم_تابل_تابل_كونكات": "biom.table.Table.concat",
    "بيوم_تابل_تابل_مجموع": "biom.table.Table.sum",
    "بيوم_تابل_تابل_ميتاداتا": "biom.table.Table.metadata",
    "بيوم_تابل_تابل_ميتاداتا_إلى_داتافرام": "biom.table.Table.metadata_to_dataframe",
    "بيوم_تابل_تابل_ميرج": "biom.table.Table.merge",
    "بيوم_تابل_تابل_نورم": "biom.table.Table.norm",
    "بيوم_تابل_تابل_نونزيرو": "biom.table.Table.nonzero",
    "بيوم_تابل_تابل_نونزيرو_كاونتس": "biom.table.Table.nonzero_counts",
    "بيوم_تابل_تابل_هل_يمبتي": "biom.table.Table.is_empty",
    "بيوم_تابل_تابل_يدس": "biom.table.Table.ids",
    "بيوم_تابل_تابل_يكسيستس": "biom.table.Table.exists",
    "بيوم_تابل_جينيرال_بارسير": "biom.table.general_parser",
    "بيوم_تابل_جينيرال_فورماتير": "biom.table.general_formatter",
    "بيوم_تابل_فلين_قائمة_من_نص_بارسير": "biom.table.vlen_list_of_str_parser",
    "بيوم_تابل_فلين_قائمة_من_نص_فورماتير": "biom.table.vlen_list_of_str_formatter",
    "بيوم_تابل_قائمة_سبارس_إلى_سبارس": "biom.table.list_sparse_to_sparse",
    "بيوم_تابل_قائمة_قائمة_إلى_سبارس": "biom.table.list_list_to_sparse",
    "بيوم_تابل_قائمة_قاموس_إلى_سبارس": "biom.table.list_dict_to_sparse",
    "بيوم_تابل_قائمة_نباري_إلى_سبارس": "biom.table.list_nparray_to_sparse",
    "بيوم_تابل_قاموس_إلى_سبارس": "biom.table.dict_to_sparse",
    "بيوم_تابل_كو_اريس_إلى_سبارس": "biom.table.coo_arrays_to_sparse",
    "بيوم_تابل_نب_ينكودير": "biom.table.NpEncoder",
    "بيوم_تابل_نب_ينكودير_افتراضي": "biom.table.NpEncoder.default",
    "بيوم_تابل_نباري_إلى_سبارس": "biom.table.nparray_to_sparse",
    "بيوم_كلي_تابل_فاليداتور_تابل_فاليداتور": "biom.cli.table_validator.TableValidator",
    "بيوم_كلي_تابل_فاليداتور_تابل_فاليداتور_شغّل": "biom.cli.table_validator.TableValidator.run",
    "بيوم_كلي_وتيل_اكتب_بيوم_تابل": "biom.cli.util.write_biom_table",
    "بيوم_كونكات": "biom.concat",
    "بيوم_وتيل_بارس_بيوم_إعداد_فيليس": "biom.util.parse_biom_config_files",
    "بيوم_وتيل_بارس_بيوم_إعداد_ملف": "biom.util.parse_biom_config_file",
    "بيوم_وتيل_بريفير_سيلف": "biom.util.prefer_self",
    "بيوم_وتيل_بيوم_افتح": "biom.util.biom_open",
    "بيوم_وتيل_جلب_بيانات_مسار": "biom.util.get_data_path",
    "بيوم_وتيل_جلب_بيوم_بروجيكت_دير": "biom.util.get_biom_project_dir",
    "بيوم_وتيل_جلب_بيوم_فورمات_فيرسيون_نص": "biom.util.get_biom_format_version_string",
    "بيوم_وتيل_جلب_بيوم_فورمات_ورل_نص": "biom.util.get_biom_format_url_string",
    "بيوم_وتيل_جينيرات_سوبسامبليس": "biom.util.generate_subsamples",
    "بيوم_وتيل_حمّل_بيوم_إعداد": "biom.util.load_biom_config",
    "بيوم_وتيل_ساف_مد_5": "biom.util.safe_md5",
    "بيوم_وتيل_سطّح": "biom.util.flatten",
    "بيوم_وتيل_فك_الضم": "biom.util.unzip",
    "بيوم_وتيل_فهرس_قائمة": "biom.util.index_list",
    "بيوم_وتيل_كومبوت_كاونتس_بير_عينة_إحصاءات": "biom.util.compute_counts_per_sample_stats",
    "بيوم_وتيل_ناتسورت": "biom.util.natsort",
    "بيوم_وتيل_هل_جزيب": "biom.util.is_gzip",
    "بيوم_وتيل_هل_هدف_5_ملف": "biom.util.is_hdf5_file",
    "بيوم_ير_جيتير": "biom.err.geterr",
    "بيوم_ير_جيتيركال": "biom.err.geterrcall",
    "بيوم_ير_خطأ_بروفيل": "biom.err.ErrorProfile",
    "بيوم_ير_خطأ_بروفيل_تيست": "biom.err.ErrorProfile.test",
    "بيوم_ير_خطأ_بروفيل_جيتكال": "biom.err.ErrorProfile.getcall",
    "بيوم_ير_خطأ_بروفيل_ريجيستير": "biom.err.ErrorProfile.register",
    "بيوم_ير_خطأ_بروفيل_سيتكال": "biom.err.ErrorProfile.setcall",
    "بيوم_ير_خطأ_بروفيل_ونريجيستير": "biom.err.ErrorProfile.unregister",
    "بيوم_ير_سيتير": "biom.err.seterr",
    "بيوم_ير_سيتيركال": "biom.err.seterrcall",
    "بيوم_ير_يرتشيك": "biom.err.errcheck",
    "بيوم_ير_يرستات": "biom.err.errstate",
}

BIOM_FORMAT_CONSTS = {
    "بيوم_بارس_QUOTE": "biom.parse.QUOTE",
    "بيوم_ير_EMPTY": "biom.err.EMPTY",
    "بيوم_ير_سامبدوب": "biom.err.SAMPDUP",
    "بيوم_ير_سامبسيز": "biom.err.SAMPSIZE",
    "بيوم_ير_سامبمدسيز": "biom.err.SAMPMDSIZE",
    "بيوم_ير_وبسدوب": "biom.err.OBSDUP",
    "بيوم_ير_وبسمدسيز": "biom.err.OBSMDSIZE",
    "بيوم_ير_وبسيز": "biom.err.OBSSIZE",
}

IMPORT_MODULES = ['biom', 'biom.cli.table_validator', 'biom.cli.util', 'biom.err', 'biom.exception', 'biom.parse', 'biom.table', 'biom.util']
IMPORT_CHECK = r"(?<![\w.])(?:biom)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BIOM_FORMAT_HELP = [
    "# biom_format - مكتبة biom للغة APL",
]

_BIOM_FORMAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _biom_format_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BIOM_FORMAT_CONSTS:
        return BIOM_FORMAT_CONSTS[word]
    if word in BIOM_FORMAT_FUNCS:
        return BIOM_FORMAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BIOM_FORMAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BIOM_FORMAT_TOKEN.sub(_biom_format_replace, text)
