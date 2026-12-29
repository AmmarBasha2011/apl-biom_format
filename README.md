Last updated: 2026-12-05

# مكتبة biom_format للغة APL

مكتبة biom للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `biom`.

## التثبيت

```
عمار مكتبة تحميل biom_format
```

أو من داخل مشروعك:

```apl
استورد biom
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `biom`، فلازم تكون متسطبة:

```
pip install biom_format
```

## الكلمات اللي بتضيفها

**132 عنصراً عربياً** (الدوال: 124، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيوم_استثناء_بيوم_استثناء` | `biom.exception.BiomException` | دالة |
| `بيوم_استثناء_بيوم_بارس_استثناء` | `biom.exception.BiomParseException` | دالة |
| `بيوم_استثناء_تابل_استثناء` | `biom.exception.TableException` | دالة |
| `بيوم_استثناء_ديسجوينت_ID_خطأ` | `biom.exception.DisjointIDError` | دالة |
| `بيوم_استثناء_ونكنون_ID_خطأ` | `biom.exception.UnknownIDError` | دالة |
| `بيوم_استثناء_ونكنون_اكسيس_خطأ` | `biom.exception.UnknownAxisError` | دالة |
| `بيوم_استثناء_ينفاليد_سبارس_باكيند_استثناء` | `biom.exception.InvalidSparseBackendException` | دالة |
| `بيوم_بارس_بارس_بيوم_تابل` | `biom.parse.parse_biom_table` | دالة |
| `بيوم_بارس_بارس_وك` | `biom.parse.parse_uc` | دالة |
| `بيوم_بارس_بيوم_ميتا_إلى_نص` | `biom.parse.biom_meta_to_string` | دالة |
| `بيوم_بارس_جلب_اكسيس_ينديسيس` | `biom.parse.get_axis_indices` | دالة |
| `بيوم_بارس_جينيراتيدبي` | `biom.parse.generatedby` | دالة |
| `بيوم_بارس_حمّل_تابل` | `biom.parse.load_table` | دالة |
| `بيوم_بارس_ديريكت_بارس_مفتاح` | `biom.parse.direct_parse_key` | دالة |
| `بيوم_بارس_ديريكت_شريحة_بيانات` | `biom.parse.direct_slice_data` | دالة |
| `بيوم_بارس_ساف_تابل` | `biom.parse.save_table` | دالة |
| `بيوم_بارس_ستريب_ف` | `biom.parse.strip_f` | دالة |
| `بيوم_بارس_سك_بيب_سيباراتيد` | `biom.parse.sc_pipe_separated` | دالة |
| `بيوم_بارس_كونفيرت_بيوم_إلى_تابل` | `biom.parse.convert_biom_to_table` | دالة |
| `بيوم_بارس_كونفيرت_تابل_إلى_بيوم` | `biom.parse.convert_table_to_biom` | دالة |
| `بيوم_بارس_ميتاداتا_طبّق` | `biom.parse.MetadataMap` | دالة |
| `بيوم_بارس_ميتاداتا_طبّق_فروم_ملف` | `biom.parse.MetadataMap.from_file` | دالة |
| `بيوم_تابل_تابل` | `biom.table.Table` | دالة |
| `بيوم_تابل_تابل_أدنى` | `biom.table.Table.min` | دالة |
| `بيوم_تابل_تابل_أضف_جمّع_ميتاداتا` | `biom.table.Table.add_group_metadata` | دالة |
| `بيوم_تابل_تابل_أضف_ميتاداتا` | `biom.table.Table.add_metadata` | دالة |
| `بيوم_تابل_تابل_أقصى` | `biom.table.Table.max` | دالة |
| `بيوم_تابل_تابل_إلى_انداتا` | `biom.table.Table.to_anndata` | دالة |
| `بيوم_تابل_تابل_إلى_تسف` | `biom.table.Table.to_tsv` | دالة |
| `بيوم_تابل_تابل_إلى_جسون` | `biom.table.Table.to_json` | دالة |
| `بيوم_تابل_تابل_إلى_داتافرام` | `biom.table.Table.to_dataframe` | دالة |
| `بيوم_تابل_تابل_إلى_هدف_5` | `biom.table.Table.to_hdf5` | دالة |
| `بيوم_تابل_تابل_احذف_يمبتي` | `biom.table.Table.remove_empty` | دالة |
| `بيوم_تابل_تابل_اطوِ` | `biom.table.Table.collapse` | دالة |
| `بيوم_تابل_تابل_اليجن_إلى` | `biom.table.Table.align_to` | دالة |
| `بيوم_تابل_تابل_اليجن_إلى_داتافرام` | `biom.table.Table.align_to_dataframe` | دالة |
| `بيوم_تابل_تابل_اليجن_تري` | `biom.table.Table.align_tree` | دالة |
| `بيوم_تابل_تابل_انسخ` | `biom.table.Table.copy` | دالة |
| `بيوم_تابل_تابل_با` | `biom.table.Table.pa` | دالة |
| `بيوم_تابل_تابل_بدّل` | `biom.table.Table.transpose` | دالة |
| `بيوم_تابل_تابل_بيانات` | `biom.table.Table.data` | دالة |
| `بيوم_تابل_تابل_ترانسفورم` | `biom.table.Table.transform` | دالة |
| `بيوم_تابل_تابل_تكرار` | `biom.table.Table.iter` | دالة |
| `بيوم_تابل_تابل_تكرار_بيانات` | `biom.table.Table.iter_data` | دالة |
| `بيوم_تابل_تابل_تكرار_بيرويس` | `biom.table.Table.iter_pairwise` | دالة |
| `بيوم_تابل_تابل_جلب_تابل_دينسيتي` | `biom.table.Table.get_table_density` | دالة |
| `بيوم_تابل_تابل_جلب_قيمة_حسب_يدس` | `biom.table.Table.get_value_by_ids` | دالة |
| `بيوم_تابل_تابل_جمّع_ميتاداتا` | `biom.table.Table.group_metadata` | دالة |
| `بيوم_تابل_تابل_حدّث_يدس` | `biom.table.Table.update_ids` | دالة |
| `بيوم_تابل_تابل_ديسكريبتيف_يكواليتي` | `biom.table.Table.descriptive_equality` | دالة |
| `بيوم_تابل_تابل_ديل_ميتاداتا` | `biom.table.Table.del_metadata` | دالة |
| `بيوم_تابل_تابل_ديليميتيد_سيلف` | `biom.table.Table.delimited_self` | دالة |
| `بيوم_تابل_تابل_رأس` | `biom.table.Table.head` | دالة |
| `بيوم_تابل_تابل_رانكداتا` | `biom.table.Table.rankdata` | دالة |
| `بيوم_تابل_تابل_رتّب` | `biom.table.Table.sort` | دالة |
| `بيوم_تابل_تابل_رتّب_وردير` | `biom.table.Table.sort_order` | دالة |
| `بيوم_تابل_تابل_ريدوك` | `biom.table.Table.reduce` | دالة |
| `بيوم_تابل_تابل_سوبسامبل` | `biom.table.Table.subsample` | دالة |
| `بيوم_تابل_تابل_صفّي` | `biom.table.Table.filter` | دالة |
| `بيوم_تابل_تابل_طول` | `biom.table.Table.length` | دالة |
| `بيوم_تابل_تابل_فروم_ادجاسينسي` | `biom.table.Table.from_adjacency` | دالة |
| `بيوم_تابل_تابل_فروم_تسف` | `biom.table.Table.from_tsv` | دالة |
| `بيوم_تابل_تابل_فروم_جسون` | `biom.table.Table.from_json` | دالة |
| `بيوم_تابل_تابل_فروم_هدف_5` | `biom.table.Table.from_hdf5` | دالة |
| `بيوم_تابل_تابل_فهرس` | `biom.table.Table.index` | دالة |
| `بيوم_تابل_تابل_قسّم` | `biom.table.Table.partition` | دالة |
| `بيوم_تابل_تابل_كونكات` | `biom.table.Table.concat` | دالة |
| `بيوم_تابل_تابل_مجموع` | `biom.table.Table.sum` | دالة |
| `بيوم_تابل_تابل_ميتاداتا` | `biom.table.Table.metadata` | دالة |
| `بيوم_تابل_تابل_ميتاداتا_إلى_داتافرام` | `biom.table.Table.metadata_to_dataframe` | دالة |
| `بيوم_تابل_تابل_ميرج` | `biom.table.Table.merge` | دالة |
| `بيوم_تابل_تابل_نورم` | `biom.table.Table.norm` | دالة |
| `بيوم_تابل_تابل_نونزيرو` | `biom.table.Table.nonzero` | دالة |
| `بيوم_تابل_تابل_نونزيرو_كاونتس` | `biom.table.Table.nonzero_counts` | دالة |
| `بيوم_تابل_تابل_هل_يمبتي` | `biom.table.Table.is_empty` | دالة |
| `بيوم_تابل_تابل_يدس` | `biom.table.Table.ids` | دالة |
| `بيوم_تابل_تابل_يكسيستس` | `biom.table.Table.exists` | دالة |
| `بيوم_تابل_جينيرال_بارسير` | `biom.table.general_parser` | دالة |
| `بيوم_تابل_جينيرال_فورماتير` | `biom.table.general_formatter` | دالة |
| `بيوم_تابل_فلين_قائمة_من_نص_بارسير` | `biom.table.vlen_list_of_str_parser` | دالة |
| `بيوم_تابل_فلين_قائمة_من_نص_فورماتير` | `biom.table.vlen_list_of_str_formatter` | دالة |
| `بيوم_تابل_قائمة_سبارس_إلى_سبارس` | `biom.table.list_sparse_to_sparse` | دالة |
| `بيوم_تابل_قائمة_قائمة_إلى_سبارس` | `biom.table.list_list_to_sparse` | دالة |
| `بيوم_تابل_قائمة_قاموس_إلى_سبارس` | `biom.table.list_dict_to_sparse` | دالة |
| `بيوم_تابل_قائمة_نباري_إلى_سبارس` | `biom.table.list_nparray_to_sparse` | دالة |
| `بيوم_تابل_قاموس_إلى_سبارس` | `biom.table.dict_to_sparse` | دالة |
| `بيوم_تابل_كو_اريس_إلى_سبارس` | `biom.table.coo_arrays_to_sparse` | دالة |
| `بيوم_تابل_نب_ينكودير` | `biom.table.NpEncoder` | دالة |
| `بيوم_تابل_نب_ينكودير_افتراضي` | `biom.table.NpEncoder.default` | دالة |
| `بيوم_تابل_نباري_إلى_سبارس` | `biom.table.nparray_to_sparse` | دالة |
| `بيوم_كلي_تابل_فاليداتور_تابل_فاليداتور` | `biom.cli.table_validator.TableValidator` | دالة |
| `بيوم_كلي_تابل_فاليداتور_تابل_فاليداتور_شغّل` | `biom.cli.table_validator.TableValidator.run` | دالة |
| `بيوم_كلي_وتيل_اكتب_بيوم_تابل` | `biom.cli.util.write_biom_table` | دالة |
| `بيوم_كونكات` | `biom.concat` | دالة |
| `بيوم_وتيل_بارس_بيوم_إعداد_فيليس` | `biom.util.parse_biom_config_files` | دالة |
| `بيوم_وتيل_بارس_بيوم_إعداد_ملف` | `biom.util.parse_biom_config_file` | دالة |
| `بيوم_وتيل_بريفير_سيلف` | `biom.util.prefer_self` | دالة |
| `بيوم_وتيل_بيوم_افتح` | `biom.util.biom_open` | دالة |
| `بيوم_وتيل_جلب_بيانات_مسار` | `biom.util.get_data_path` | دالة |
| `بيوم_وتيل_جلب_بيوم_بروجيكت_دير` | `biom.util.get_biom_project_dir` | دالة |
| `بيوم_وتيل_جلب_بيوم_فورمات_فيرسيون_نص` | `biom.util.get_biom_format_version_string` | دالة |
| `بيوم_وتيل_جلب_بيوم_فورمات_ورل_نص` | `biom.util.get_biom_format_url_string` | دالة |
| `بيوم_وتيل_جينيرات_سوبسامبليس` | `biom.util.generate_subsamples` | دالة |
| `بيوم_وتيل_حمّل_بيوم_إعداد` | `biom.util.load_biom_config` | دالة |
| `بيوم_وتيل_ساف_مد_5` | `biom.util.safe_md5` | دالة |
| `بيوم_وتيل_سطّح` | `biom.util.flatten` | دالة |
| `بيوم_وتيل_فك_الضم` | `biom.util.unzip` | دالة |
| `بيوم_وتيل_فهرس_قائمة` | `biom.util.index_list` | دالة |
| `بيوم_وتيل_كومبوت_كاونتس_بير_عينة_إحصاءات` | `biom.util.compute_counts_per_sample_stats` | دالة |
| `بيوم_وتيل_ناتسورت` | `biom.util.natsort` | دالة |
| `بيوم_وتيل_هل_جزيب` | `biom.util.is_gzip` | دالة |
| `بيوم_وتيل_هل_هدف_5_ملف` | `biom.util.is_hdf5_file` | دالة |
| `بيوم_ير_جيتير` | `biom.err.geterr` | دالة |
| `بيوم_ير_جيتيركال` | `biom.err.geterrcall` | دالة |
| `بيوم_ير_خطأ_بروفيل` | `biom.err.ErrorProfile` | دالة |
| `بيوم_ير_خطأ_بروفيل_تيست` | `biom.err.ErrorProfile.test` | دالة |
| `بيوم_ير_خطأ_بروفيل_جيتكال` | `biom.err.ErrorProfile.getcall` | دالة |
| `بيوم_ير_خطأ_بروفيل_ريجيستير` | `biom.err.ErrorProfile.register` | دالة |
| `بيوم_ير_خطأ_بروفيل_سيتكال` | `biom.err.ErrorProfile.setcall` | دالة |
| `بيوم_ير_خطأ_بروفيل_ونريجيستير` | `biom.err.ErrorProfile.unregister` | دالة |
| `بيوم_ير_سيتير` | `biom.err.seterr` | دالة |
| `بيوم_ير_سيتيركال` | `biom.err.seterrcall` | دالة |
| `بيوم_ير_يرتشيك` | `biom.err.errcheck` | دالة |
| `بيوم_ير_يرستات` | `biom.err.errstate` | دالة |
| `بيوم_بارس_QUOTE` | `biom.parse.QUOTE` | ثابت |
| `بيوم_ير_EMPTY` | `biom.err.EMPTY` | ثابت |
| `بيوم_ير_سامبدوب` | `biom.err.SAMPDUP` | ثابت |
| `بيوم_ير_سامبسيز` | `biom.err.SAMPSIZE` | ثابت |
| `بيوم_ير_سامبمدسيز` | `biom.err.SAMPMDSIZE` | ثابت |
| `بيوم_ير_وبسدوب` | `biom.err.OBSDUP` | ثابت |
| `بيوم_ير_وبسمدسيز` | `biom.err.OBSMDSIZE` | ثابت |
| `بيوم_ير_وبسيز` | `biom.err.OBSSIZE` | ثابت |
