"""مولّد تلقائياً — مكتبة mkdoxy لـ APL.

مكتبة mkdoxy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdoxy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOXY_FUNCS = {
    "مكدوكسي_بروبيرتي_بروبيرتي": "mkdoxy.property.Property",
    "مكدوكسي_بروجيكت_بروجيكت_كونتيكست": "mkdoxy.project.ProjectContext",
    "مكدوكسي_بلوجين_مك_دوكسي": "mkdoxy.plugin.MkDoxy",
    "مكدوكسي_بلوجين_مك_دوكسي_عند_باج_ماركدون": "mkdoxy.plugin.MkDoxy.on_page_markdown",
    "مكدوكسي_بلوجين_مك_دوكسي_عند_فيليس": "mkdoxy.plugin.MkDoxy.on_files",
    "مكدوكسي_بلوجين_مك_دوكسي_هل_ينابليد": "mkdoxy.plugin.MkDoxy.is_enabled",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس": "mkdoxy.generatorBase.GeneratorBase",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_انوتاتيد": "mkdoxy.generatorBase.GeneratorBase.annotated",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_باج": "mkdoxy.generatorBase.GeneratorBase.page",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_بروجرامليستينج": "mkdoxy.generatorBase.GeneratorBase.programlisting",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_حمّل_إعداد_اند_تيمبلات": "mkdoxy.generatorBase.GeneratorBase.loadConfigAndTemplate",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_خطأ": "mkdoxy.generatorBase.GeneratorBase.error",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_ريلاتيدباجيس": "mkdoxy.generatorBase.GeneratorBase.relatedpages",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_ريندير": "mkdoxy.generatorBase.GeneratorBase.render",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_شيفت_يتش_سطر": "mkdoxy.generatorBase.GeneratorBase.shift_each_line",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_فهرس": "mkdoxy.generatorBase.GeneratorBase.index",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_فونكتيون": "mkdoxy.generatorBase.GeneratorBase.function",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_فيلينديكس": "mkdoxy.generatorBase.GeneratorBase.fileindex",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_كلاسيس": "mkdoxy.generatorBase.GeneratorBase.classes",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_كود": "mkdoxy.generatorBase.GeneratorBase.code",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_ملف": "mkdoxy.generatorBase.GeneratorBase.file",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_مودوليس": "mkdoxy.generatorBase.GeneratorBase.modules",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_ميمبير": "mkdoxy.generatorBase.GeneratorBase.member",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_ناميسباسيس": "mkdoxy.generatorBase.GeneratorBase.namespaces",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_هيرارتشي": "mkdoxy.generatorBase.GeneratorBase.hierarchy",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_يكسامبل": "mkdoxy.generatorBase.GeneratorBase.example",
    "مكدوكسي_جينيراتور_أساس_جينيراتور_أساس_يكسامبليس": "mkdoxy.generatorBase.GeneratorBase.examples",
    "مكدوكسي_جينيراتور_اوتو_جينيرات_لينك": "mkdoxy.generatorAuto.generate_link",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو": "mkdoxy.generatorAuto.GeneratorAuto",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_انوتاتيد": "mkdoxy.generatorAuto.GeneratorAuto.annotated",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_باج": "mkdoxy.generatorAuto.GeneratorAuto.page",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_باجيس": "mkdoxy.generatorAuto.GeneratorAuto.pages",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_بروجرامليستينج": "mkdoxy.generatorAuto.GeneratorAuto.programlisting",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_ريلاتيدباجيس": "mkdoxy.generatorAuto.GeneratorAuto.relatedpages",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_ساف": "mkdoxy.generatorAuto.GeneratorAuto.save",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_سوماري": "mkdoxy.generatorAuto.GeneratorAuto.summary",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_فهرس": "mkdoxy.generatorAuto.GeneratorAuto.index",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_فول_دوك": "mkdoxy.generatorAuto.GeneratorAuto.fullDoc",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_فيليس": "mkdoxy.generatorAuto.GeneratorAuto.files",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_فيلينديكس": "mkdoxy.generatorAuto.GeneratorAuto.fileindex",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_كلاسيس": "mkdoxy.generatorAuto.GeneratorAuto.classes",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_ملف": "mkdoxy.generatorAuto.GeneratorAuto.file",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_مودوليس": "mkdoxy.generatorAuto.GeneratorAuto.modules",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_ميمبير": "mkdoxy.generatorAuto.GeneratorAuto.member",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_ميمبيرس": "mkdoxy.generatorAuto.GeneratorAuto.members",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_ناميسباسيس": "mkdoxy.generatorAuto.GeneratorAuto.namespaces",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_هيرارتشي": "mkdoxy.generatorAuto.GeneratorAuto.hierarchy",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_يكسامبل": "mkdoxy.generatorAuto.GeneratorAuto.example",
    "مكدوكسي_جينيراتور_اوتو_جينيراتور_اوتو_يكسامبليس": "mkdoxy.generatorAuto.GeneratorAuto.examples",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس": "mkdoxy.generatorSnippets.GeneratorSnippets",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_استدعاء_دوكسي_حسب_اسم": "mkdoxy.generatorSnippets.GeneratorSnippets.call_doxy_by_name",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_تري_حمّل_يامل": "mkdoxy.generatorSnippets.GeneratorSnippets.try_load_yaml",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_تشيك_إعداد": "mkdoxy.generatorSnippets.GeneratorSnippets.checkConfig",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_جينيرات": "mkdoxy.generatorSnippets.GeneratorSnippets.generate",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_دوكسي_خطأ": "mkdoxy.generatorSnippets.GeneratorSnippets.doxyError",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_دوكسي_فونكتيون": "mkdoxy.generatorSnippets.GeneratorSnippets.doxyFunction",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_دوكسي_كلاس": "mkdoxy.generatorSnippets.GeneratorSnippets.doxyClass",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_دوكسي_كلاس_فهرس": "mkdoxy.generatorSnippets.GeneratorSnippets.doxyClassIndex",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_دوكسي_كلاس_قائمة": "mkdoxy.generatorSnippets.GeneratorSnippets.doxyClassList",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_دوكسي_كلاس_ميثود": "mkdoxy.generatorSnippets.GeneratorSnippets.doxyClassMethod",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_دوكسي_كلاس_هيرارتشي": "mkdoxy.generatorSnippets.GeneratorSnippets.doxyClassHierarchy",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_دوكسي_كود": "mkdoxy.generatorSnippets.GeneratorSnippets.doxyCode",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_دوكسي_ملف_قائمة": "mkdoxy.generatorSnippets.GeneratorSnippets.doxyFileList",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_دوكسي_ناميسباك_فونكتيون": "mkdoxy.generatorSnippets.GeneratorSnippets.doxyNamespaceFunction",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_دوكسي_ناميسباك_قائمة": "mkdoxy.generatorSnippets.GeneratorSnippets.doxyNamespaceList",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_دوكسي_نود_هل_لاشيء": "mkdoxy.generatorSnippets.GeneratorSnippets.doxyNodeIsNone",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_ريبلاك_ماركدون": "mkdoxy.generatorSnippets.GeneratorSnippets.replace_markdown",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_كود_ستريب": "mkdoxy.generatorSnippets.GeneratorSnippets.codeStrip",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_هل_بروجيكت_يكسيست": "mkdoxy.generatorSnippets.GeneratorSnippets.is_project_exist",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_هل_دوكسي_يناكتيف": "mkdoxy.generatorSnippets.GeneratorSnippets.is_doxy_inactive",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_ينكوريكت_ارجومينت": "mkdoxy.generatorSnippets.GeneratorSnippets.incorrect_argument",
    "مكدوكسي_جينيراتور_سنيبيتس_جينيراتور_سنيبيتس_ينكوريكت_بروجيكت": "mkdoxy.generatorSnippets.GeneratorSnippets.incorrect_project",
    "مكدوكسي_جينيراتور_سنيبيتس_سنيبيت_كلاس": "mkdoxy.generatorSnippets.SnippetClass",
    "مكدوكسي_جينيراتور_سنيبيتس_سنيبيت_كلاس_افتراضي": "mkdoxy.generatorSnippets.SnippetClass.default",
    "مكدوكسي_دوكسي_تاج_بارسير_دوكسي_تاج_بارسير": "mkdoxy.DoxyTagParser.DoxyTagParser",
    "مكدوكسي_دوكسي_تاج_بارسير_دوكسي_تاج_بارسير_بارس_بروجيكت": "mkdoxy.DoxyTagParser.DoxyTagParser.parseProject",
    "مكدوكسي_دوكسي_تاج_بارسير_دوكسي_تاج_بارسير_بارس_بروجيكت_تاج_سينجل": "mkdoxy.DoxyTagParser.DoxyTagParser.parseProjectTagSingle",
    "مكدوكسي_دوكسي_تاج_بارسير_دوكسي_تاج_بارسير_بارس_بروجيكت_تاج_مولتي": "mkdoxy.DoxyTagParser.DoxyTagParser.parseProjectTagMulti",
    "مكدوكسي_دوكسي_تاج_بارسير_دوكسي_تاج_بارسير_بارس_يمبتي_تاج": "mkdoxy.DoxyTagParser.DoxyTagParser.parseEmptyTag",
    "مكدوكسي_دوكسي_تاج_بارسير_دوكسي_تاج_بارسير_ريبلاك_ماركدون": "mkdoxy.DoxyTagParser.DoxyTagParser.replaceMarkdown",
    "مكدوكسي_دوكسي_تاج_بارسير_دوكسي_تاج_بارسير_ريتورن_ماركدون": "mkdoxy.DoxyTagParser.DoxyTagParser.returnMarkdown",
    "مكدوكسي_دوكسيجين_دوكسيجين": "mkdoxy.doxygen.Doxygen",
    "مكدوكسي_دوكسيجين_دوكسيجين_برينت_ستروكتور": "mkdoxy.doxygen.Doxygen.printStructure",
    "مكدوكسي_دوكسيجين_دوكسيجين_برينت_نود": "mkdoxy.doxygen.Doxygen.print_node",
    "مكدوكسي_دوكسيرون_دوكسيجين_بين_مسار_نوت_فاليد": "mkdoxy.doxyrun.DoxygenBinPathNotValid",
    "مكدوكسي_دوكسيرون_دوكسيجين_شغّل": "mkdoxy.doxyrun.DoxygenRun",
    "مكدوكسي_دوكسيرون_دوكسيجين_شغّل_تشيك_اند_شغّل": "mkdoxy.doxyrun.DoxygenRun.checkAndRun",
    "مكدوكسي_دوكسيرون_دوكسيجين_شغّل_جلب_اوتبوت_فولدير": "mkdoxy.doxyrun.DoxygenRun.getOutputFolder",
    "مكدوكسي_دوكسيرون_دوكسيجين_شغّل_دوكس_قاموس_2_نص": "mkdoxy.doxyrun.DoxygenRun.dox_dict2str",
    "مكدوكسي_دوكسيرون_دوكسيجين_شغّل_شغّل": "mkdoxy.doxyrun.DoxygenRun.run",
    "مكدوكسي_دوكسيرون_دوكسيجين_شغّل_ضبط_دوكسي_كفج": "mkdoxy.doxyrun.DoxygenRun.setDoxyCfg",
    "مكدوكسي_دوكسيرون_دوكسيجين_شغّل_نص_2_دوكس_قاموس": "mkdoxy.doxyrun.DoxygenRun.str2dox_dict",
    "مكدوكسي_دوكسيرون_دوكسيجين_شغّل_هل_دوكسيجين_فاليد_مسار": "mkdoxy.doxyrun.DoxygenRun.is_doxygen_valid_path",
    "مكدوكسي_دوكسيرون_دوكسيجين_شغّل_يملك_تشانجيد": "mkdoxy.doxyrun.DoxygenRun.hasChanged",
    "مكدوكسي_دوكسيرون_دوكسيجين_كوستوم_إعداد_نوت_فاليد": "mkdoxy.doxyrun.DoxygenCustomConfigNotValid",
    "مكدوكسي_دوكسيرون_دوكسيجين_كوستوم_إعداد_نوت_فاوند": "mkdoxy.doxyrun.DoxygenCustomConfigNotFound",
    "مكدوكسي_ذاكرة_مؤقتة_ذاكرة_مؤقتة": "mkdoxy.cache.Cache",
    "مكدوكسي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_أضف": "mkdoxy.cache.Cache.add",
    "مكدوكسي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب": "mkdoxy.cache.Cache.get",
    "مكدوكسي_فيلتيرس_وس_كود_لانجواج": "mkdoxy.filters.use_code_language",
    "مكدوكسي_فيندير_فيندير": "mkdoxy.finder.Finder",
    "مكدوكسي_فيندير_فيندير_دوكسي_فونكتيون": "mkdoxy.finder.Finder.doxyFunction",
    "مكدوكسي_فيندير_فيندير_دوكسي_كلاس": "mkdoxy.finder.Finder.doxyClass",
    "مكدوكسي_فيندير_فيندير_دوكسي_كلاس_ميثود": "mkdoxy.finder.Finder.doxyClassMethod",
    "مكدوكسي_فيندير_فيندير_دوكسي_كود": "mkdoxy.finder.Finder.doxyCode",
    "مكدوكسي_فيندير_فيندير_دوكسي_ناميسباك": "mkdoxy.finder.Finder.doxyNamespace",
    "مكدوكسي_فيندير_فيندير_دوكسي_ناميسباك_فونكتيون": "mkdoxy.finder.Finder.doxyNamespaceFunction",
    "مكدوكسي_فيندير_فيندير_قائمة_إلى_ناميس": "mkdoxy.finder.Finder.listToNames",
    "مكدوكسي_كسمل_بارسير_كسمل_بارسير": "mkdoxy.xml_parser.XmlParser",
    "مكدوكسي_كسمل_بارسير_كسمل_بارسير_انتشور": "mkdoxy.xml_parser.XmlParser.anchor",
    "مكدوكسي_كسمل_بارسير_كسمل_بارسير_باراس": "mkdoxy.xml_parser.XmlParser.paras",
    "مكدوكسي_كسمل_بارسير_كسمل_بارسير_باراس_اس_نص": "mkdoxy.xml_parser.XmlParser.paras_as_str",
    "مكدوكسي_كسمل_بارسير_كسمل_بارسير_بروجرامليستينج": "mkdoxy.xml_parser.XmlParser.programlisting",
    "مكدوكسي_كسمل_بارسير_كسمل_بارسير_بروجرامليستينج_اس_نص": "mkdoxy.xml_parser.XmlParser.programlisting_as_str",
    "مكدوكسي_كسمل_بارسير_كسمل_بارسير_بلين": "mkdoxy.xml_parser.XmlParser.plain",
    "مكدوكسي_كسمل_بارسير_كسمل_بارسير_بلين_اس_نص": "mkdoxy.xml_parser.XmlParser.plain_as_str",
    "مكدوكسي_كسمل_بارسير_كسمل_بارسير_ريفيرينك_اس_نص": "mkdoxy.xml_parser.XmlParser.reference_as_str",
    "مكدوكسي_كونستانتس_فيسيبيليتي": "mkdoxy.constants.Visibility",
    "مكدوكسي_كونستانتس_كيند": "mkdoxy.constants.Kind",
    "مكدوكسي_كونستانتس_كيند_فروم_نص": "mkdoxy.constants.Kind.from_str",
    "مكدوكسي_كونستانتس_كيند_هل_اتحاد": "mkdoxy.constants.Kind.is_union",
    "مكدوكسي_كونستانتس_كيند_هل_باج": "mkdoxy.constants.Kind.is_page",
    "مكدوكسي_كونستانتس_كيند_هل_بارينت": "mkdoxy.constants.Kind.is_parent",
    "مكدوكسي_كونستانتس_كيند_هل_تيبيديف": "mkdoxy.constants.Kind.is_typedef",
    "مكدوكسي_كونستانتس_كيند_هل_جمّع": "mkdoxy.constants.Kind.is_group",
    "مكدوكسي_كونستانتس_كيند_هل_دير": "mkdoxy.constants.Kind.is_dir",
    "مكدوكسي_كونستانتس_كيند_هل_ديفين": "mkdoxy.constants.Kind.is_define",
    "مكدوكسي_كونستانتس_كيند_هل_روت": "mkdoxy.constants.Kind.is_root",
    "مكدوكسي_كونستانتس_كيند_هل_ستروكت": "mkdoxy.constants.Kind.is_struct",
    "مكدوكسي_كونستانتس_كيند_هل_فاريابل": "mkdoxy.constants.Kind.is_variable",
    "مكدوكسي_كونستانتس_كيند_هل_فريند": "mkdoxy.constants.Kind.is_friend",
    "مكدوكسي_كونستانتس_كيند_هل_فونكتيون": "mkdoxy.constants.Kind.is_function",
    "مكدوكسي_كونستانتس_كيند_هل_كلاس": "mkdoxy.constants.Kind.is_class",
    "مكدوكسي_كونستانتس_كيند_هل_كلاس_ور_ستروكت": "mkdoxy.constants.Kind.is_class_or_struct",
    "مكدوكسي_كونستانتس_كيند_هل_لانجواج": "mkdoxy.constants.Kind.is_language",
    "مكدوكسي_كونستانتس_كيند_هل_ملف": "mkdoxy.constants.Kind.is_file",
    "مكدوكسي_كونستانتس_كيند_هل_ميمبير": "mkdoxy.constants.Kind.is_member",
    "مكدوكسي_كونستانتس_كيند_هل_ناميسباك": "mkdoxy.constants.Kind.is_namespace",
    "مكدوكسي_كونستانتس_كيند_هل_يكسامبل": "mkdoxy.constants.Kind.is_example",
    "مكدوكسي_كونستانتس_كيند_هل_ينتيرفاك": "mkdoxy.constants.Kind.is_interface",
    "مكدوكسي_كونستانتس_كيند_هل_ينوم": "mkdoxy.constants.Kind.is_enum",
    "مكدوكسي_ماركدون_بر": "mkdoxy.markdown.Br",
    "مكدوكسي_ماركدون_بر_ريندير": "mkdoxy.markdown.Br.render",
    "مكدوكسي_ماركدون_كود": "mkdoxy.markdown.Code",
    "مكدوكسي_ماركدون_كود_ريندير": "mkdoxy.markdown.Code.render",
    "مكدوكسي_ماركدون_مد": "mkdoxy.markdown.Md",
    "مكدوكسي_ماركدون_مد_ألحق": "mkdoxy.markdown.Md.append",
    "مكدوكسي_ماركدون_مد_باراجراف": "mkdoxy.markdown.MdParagraph",
    "مكدوكسي_ماركدون_مد_باراجراف_ريندير": "mkdoxy.markdown.MdParagraph.render",
    "مكدوكسي_ماركدون_مد_بلوك_كوت": "mkdoxy.markdown.MdBlockQuote",
    "مكدوكسي_ماركدون_مد_بلوك_كوت_ريندير": "mkdoxy.markdown.MdBlockQuote.render",
    "مكدوكسي_ماركدون_مد_بلوك_يكواتيون": "mkdoxy.markdown.MdBlockEquation",
    "مكدوكسي_ماركدون_مد_بلوك_يكواتيون_ريندير": "mkdoxy.markdown.MdBlockEquation.render",
    "مكدوكسي_ماركدون_مد_بولد": "mkdoxy.markdown.MdBold",
    "مكدوكسي_ماركدون_مد_بولد_ريندير": "mkdoxy.markdown.MdBold.render",
    "مكدوكسي_ماركدون_مد_تابل": "mkdoxy.markdown.MdTable",
    "مكدوكسي_ماركدون_مد_تابل_رو": "mkdoxy.markdown.MdTableRow",
    "مكدوكسي_ماركدون_مد_تابل_رو_ريندير": "mkdoxy.markdown.MdTableRow.render",
    "مكدوكسي_ماركدون_مد_تابل_ريندير": "mkdoxy.markdown.MdTable.render",
    "مكدوكسي_ماركدون_مد_تابل_سيل": "mkdoxy.markdown.MdTableCell",
    "مكدوكسي_ماركدون_مد_تابل_سيل_ريندير": "mkdoxy.markdown.MdTableCell.render",
    "مكدوكسي_ماركدون_مد_رينديرير": "mkdoxy.markdown.MdRenderer",
    "مكدوكسي_ماركدون_مد_رينديرير_اكتب": "mkdoxy.markdown.MdRenderer.write",
    "مكدوكسي_ماركدون_مد_رينديرير_يول": "mkdoxy.markdown.MdRenderer.eol",
    "مكدوكسي_ماركدون_مد_سطر": "mkdoxy.markdown.MdLine",
    "مكدوكسي_ماركدون_مد_سطر_ريندير": "mkdoxy.markdown.MdLine.render",
    "مكدوكسي_ماركدون_مد_قائمة": "mkdoxy.markdown.MdList",
    "مكدوكسي_ماركدون_مد_قائمة_ريندير": "mkdoxy.markdown.MdList.render",
    "مكدوكسي_ماركدون_مد_كود_بلوك": "mkdoxy.markdown.MdCodeBlock",
    "مكدوكسي_ماركدون_مد_كود_بلوك_ألحق": "mkdoxy.markdown.MdCodeBlock.append",
    "مكدوكسي_ماركدون_مد_كود_بلوك_ريندير": "mkdoxy.markdown.MdCodeBlock.render",
    "مكدوكسي_ماركدون_مد_لينك": "mkdoxy.markdown.MdLink",
    "مكدوكسي_ماركدون_مد_لينك_ريندير": "mkdoxy.markdown.MdLink.render",
    "مكدوكسي_ماركدون_مد_مدّد": "mkdoxy.markdown.Md.extend",
    "مكدوكسي_ماركدون_مد_هيدير": "mkdoxy.markdown.MdHeader",
    "مكدوكسي_ماركدون_مد_هيدير_ريندير": "mkdoxy.markdown.MdHeader.render",
    "مكدوكسي_ماركدون_مد_هينت": "mkdoxy.markdown.MdHint",
    "مكدوكسي_ماركدون_مد_هينت_ريندير": "mkdoxy.markdown.MdHint.render",
    "مكدوكسي_ماركدون_مد_يتاليك": "mkdoxy.markdown.MdItalic",
    "مكدوكسي_ماركدون_مد_يتاليك_ريندير": "mkdoxy.markdown.MdItalic.render",
    "مكدوكسي_ماركدون_مد_يماج": "mkdoxy.markdown.MdImage",
    "مكدوكسي_ماركدون_مد_يماج_ريندير": "mkdoxy.markdown.MdImage.render",
    "مكدوكسي_ماركدون_مد_ينلين_يكواتيون": "mkdoxy.markdown.MdInlineEquation",
    "مكدوكسي_ماركدون_مد_ينلين_يكواتيون_ريندير": "mkdoxy.markdown.MdInlineEquation.render",
    "مكدوكسي_ماركدون_نص": "mkdoxy.markdown.Text",
    "مكدوكسي_ماركدون_نص_ريندير": "mkdoxy.markdown.Text.render",
    "مكدوكسي_ماركدون_يسكاب": "mkdoxy.markdown.escape",
    "مكدوكسي_نود_دومي_نود": "mkdoxy.node.DummyNode",
    "مكدوكسي_نود_نود": "mkdoxy.node.Node",
    "مكدوكسي_نود_نود_أضف_تشيلد": "mkdoxy.node.Node.add_child",
    "مكدوكسي_نود_نود_رتّب_تشيلدرين": "mkdoxy.node.Node.sort_children",
    "مكدوكسي_نود_نود_كويري": "mkdoxy.node.Node.query",
    "مكدوكسي_نود_نود_يملك": "mkdoxy.node.Node.has",
    "مكدوكسي_وتيلس_بارس_تيمبلات_ملف": "mkdoxy.utils.parseTemplateFile",
    "مكدوكسي_وتيلس_تشيك_ينابليد_ماركدون_يكستينسيونس": "mkdoxy.utils.check_enabled_markdown_extensions",
    "مكدوكسي_وتيلس_ريكورسيف_جد": "mkdoxy.utils.recursive_find",
    "مكدوكسي_وتيلس_ريكورسيف_جد_ويث_بارينت": "mkdoxy.utils.recursive_find_with_parent",
    "مكدوكسي_وتيلس_قسّم_ساف": "mkdoxy.utils.split_safe",
    "مكدوكسي_وتيلس_لوكاهيد": "mkdoxy.utils.lookahead",
    "مكدوكسي_وتيلس_ميرج_تو_ديكتس": "mkdoxy.utils.merge_two_dicts",
    "مكدوكسي_وتيلس_يحتوي": "mkdoxy.utils.contains",
}

MKDOXY_CONSTS = {
    "مكدوكسي_جينيراتور_أساس_ليتيرس": "mkdoxy.generatorBase.LETTERS",
    "مكدوكسي_دوكسيرون_PIPE": "mkdoxy.doxyrun.PIPE",
}

IMPORT_MODULES = ['mkdoxy', 'mkdoxy.DoxyTagParser', 'mkdoxy.cache', 'mkdoxy.constants', 'mkdoxy.doxygen', 'mkdoxy.doxyrun', 'mkdoxy.filters', 'mkdoxy.finder', 'mkdoxy.generatorAuto', 'mkdoxy.generatorBase', 'mkdoxy.generatorSnippets', 'mkdoxy.markdown', 'mkdoxy.node', 'mkdoxy.plugin', 'mkdoxy.project', 'mkdoxy.property', 'mkdoxy.utils', 'mkdoxy.xml_parser']
IMPORT_CHECK = r"(?<![\w.])(?:mkdoxy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOXY_HELP = [
    "# mkdoxy - مكتبة mkdoxy للغة APL",
]

_MKDOXY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdoxy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOXY_CONSTS:
        return MKDOXY_CONSTS[word]
    if word in MKDOXY_FUNCS:
        return MKDOXY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOXY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOXY_TOKEN.sub(_mkdoxy_replace, text)
