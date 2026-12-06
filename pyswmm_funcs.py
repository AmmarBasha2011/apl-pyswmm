"""مولّد تلقائياً — مكتبة pyswmm لـ APL.

مكتبة pyswmm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyswmm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSWMM_FUNCS = {
    "بيسوم_اوتبوت_اوت_اتريبوت_أساس": "pyswmm.output.OutAttributeBase",
    "بيسوم_اوتبوت_اوتبوت": "pyswmm.output.Output",
    "بيسوم_اوتبوت_اوتبوت_أغلق": "pyswmm.output.Output.close",
    "بيسوم_اوتبوت_اوتبوت_افتح": "pyswmm.output.Output.open",
    "بيسوم_اوتبوت_اوتبوت_افتح_هاندلير": "pyswmm.output.output_open_handler",
    "بيسوم_اوتبوت_اوتبوت_سوبكاتش_اتريبوت": "pyswmm.output.Output.subcatch_attribute",
    "بيسوم_اوتبوت_اوتبوت_سوبكاتش_سيريس": "pyswmm.output.Output.subcatch_series",
    "بيسوم_اوتبوت_اوتبوت_سوبكاتش_نتيجة": "pyswmm.output.Output.subcatch_result",
    "بيسوم_اوتبوت_اوتبوت_سيستيم_سيريس": "pyswmm.output.Output.system_series",
    "بيسوم_اوتبوت_اوتبوت_سيستيم_نتيجة": "pyswmm.output.Output.system_result",
    "بيسوم_اوتبوت_اوتبوت_فيريفي_فهرس": "pyswmm.output.Output.verify_index",
    "بيسوم_اوتبوت_اوتبوت_فيريفي_وقت": "pyswmm.output.Output.verify_time",
    "بيسوم_اوتبوت_اوتبوت_لينك_اتريبوت": "pyswmm.output.Output.link_attribute",
    "بيسوم_اوتبوت_اوتبوت_لينك_سيريس": "pyswmm.output.Output.link_series",
    "بيسوم_اوتبوت_اوتبوت_لينك_نتيجة": "pyswmm.output.Output.link_result",
    "بيسوم_اوتبوت_اوتبوت_نود_اتريبوت": "pyswmm.output.Output.node_attribute",
    "بيسوم_اوتبوت_اوتبوت_نود_سيريس": "pyswmm.output.Output.node_series",
    "بيسوم_اوتبوت_اوتبوت_نود_نتيجة": "pyswmm.output.Output.node_result",
    "بيسوم_اوتبوت_اوتبوت_وبجيكت_اسم": "pyswmm.output.Output.object_name",
    "بيسوم_اوتبوت_سوبكاتش_سيريس": "pyswmm.output.SubcatchSeries",
    "بيسوم_اوتبوت_سيستيم_سيريس": "pyswmm.output.SystemSeries",
    "بيسوم_اوتبوت_لينك_سيريس": "pyswmm.output.LinkSeries",
    "بيسوم_اوتبوت_نود_سيريس": "pyswmm.output.NodeSeries",
    "بيسوم_تولكيتابي_SMO_ابي_فونكتيون": "pyswmm.toolkitapi.SMO_apiFunction",
    "بيسوم_تولكيتابي_SMO_سوبكاتش_اتريبوت": "pyswmm.toolkitapi.SMO_subcatchAttribute",
    "بيسوم_تولكيتابي_SMO_سيستيم_اتريبوت": "pyswmm.toolkitapi.SMO_systemAttribute",
    "بيسوم_تولكيتابي_SMO_لينك_اتريبوت": "pyswmm.toolkitapi.SMO_linkAttribute",
    "بيسوم_تولكيتابي_SMO_نود_اتريبوت": "pyswmm.toolkitapi.SMO_nodeAttribute",
    "بيسوم_تولكيتابي_SMO_وقت": "pyswmm.toolkitapi.SMO_time",
    "بيسوم_تولكيتابي_SMO_ونيت": "pyswmm.toolkitapi.SMO_unit",
    "بيسوم_تولكيتابي_SMO_يليمينت_عدد": "pyswmm.toolkitapi.SMO_elementCount",
    "بيسوم_تولكيتابي_SMO_يليمينت_نوع": "pyswmm.toolkitapi.SMO_elementType",
    "بيسوم_تولكيتابي_اوتفال_إحصاءات": "pyswmm.toolkitapi.OutfallStats",
    "بيسوم_تولكيتابي_بومب_إحصاءات": "pyswmm.toolkitapi.PumpStats",
    "بيسوم_تولكيتابي_راوتينج_توتالس": "pyswmm.toolkitapi.RoutingTotals",
    "بيسوم_تولكيتابي_رونوف_توتالس": "pyswmm.toolkitapi.RunoffTotals",
    "بيسوم_تولكيتابي_رين_جاج_ريسولتس": "pyswmm.toolkitapi.RainGageResults",
    "بيسوم_تولكيتابي_ستوراج_إحصاءات": "pyswmm.toolkitapi.StorageStats",
    "بيسوم_تولكيتابي_سوبك_إحصاءات": "pyswmm.toolkitapi.SubcStats",
    "بيسوم_تولكيتابي_سوبك_بارامس": "pyswmm.toolkitapi.SubcParams",
    "بيسوم_تولكيتابي_سوبك_بولوت": "pyswmm.toolkitapi.SubcPollut",
    "بيسوم_تولكيتابي_سوبك_ريسولتس": "pyswmm.toolkitapi.SubcResults",
    "بيسوم_تولكيتابي_سيم_اناليسيس_سيتينجس": "pyswmm.toolkitapi.SimAnalysisSettings",
    "بيسوم_تولكيتابي_سيمولاتيون_باراميتيرس": "pyswmm.toolkitapi.SimulationParameters",
    "بيسوم_تولكيتابي_سيمولاتيون_وقت": "pyswmm.toolkitapi.SimulationTime",
    "بيسوم_تولكيتابي_سيمولاتيون_ونيتس": "pyswmm.toolkitapi.SimulationUnits",
    "بيسوم_تولكيتابي_ليد_U_بارامس": "pyswmm.toolkitapi.LidUParams",
    "بيسوم_تولكيتابي_ليد_U_خيارات": "pyswmm.toolkitapi.LidUOptions",
    "بيسوم_تولكيتابي_ليد_ريسولتس": "pyswmm.toolkitapi.LidResults",
    "بيسوم_تولكيتابي_ليد_ليرس": "pyswmm.toolkitapi.LidLayers",
    "بيسوم_تولكيتابي_ليد_ليرس_بروبيرتي": "pyswmm.toolkitapi.LidLayersProperty",
    "بيسوم_تولكيتابي_لينك_إحصاءات": "pyswmm.toolkitapi.LinkStats",
    "بيسوم_تولكيتابي_لينك_بارامس": "pyswmm.toolkitapi.LinkParams",
    "بيسوم_تولكيتابي_لينك_بولوت": "pyswmm.toolkitapi.LinkPollut",
    "بيسوم_تولكيتابي_لينك_ريسولتس": "pyswmm.toolkitapi.LinkResults",
    "بيسوم_تولكيتابي_لينك_نوع": "pyswmm.toolkitapi.LinkType",
    "بيسوم_تولكيتابي_نود_إحصاءات": "pyswmm.toolkitapi.NodeStats",
    "بيسوم_تولكيتابي_نود_بارامس": "pyswmm.toolkitapi.NodeParams",
    "بيسوم_تولكيتابي_نود_بولوت": "pyswmm.toolkitapi.NodePollut",
    "بيسوم_تولكيتابي_نود_ريسولتس": "pyswmm.toolkitapi.NodeResults",
    "بيسوم_تولكيتابي_نود_نوع": "pyswmm.toolkitapi.NodeType",
    "بيسوم_تولكيتابي_هوتستارت_ملف": "pyswmm.toolkitapi.HotstartFile",
    "بيسوم_تولكيتابي_وبجيكت_نوع": "pyswmm.toolkitapi.ObjectType",
    "بيسوم_رينجاجيس_رين_جاج": "pyswmm.raingages.RainGage",
    "بيسوم_رينجاجيس_رين_جاجيس": "pyswmm.raingages.RainGages",
    "بيسوم_سوبكاتشمينتس_سوبكاتشمينت": "pyswmm.subcatchments.Subcatchment",
    "بيسوم_سوبكاتشمينتس_سوبكاتشمينتس": "pyswmm.subcatchments.Subcatchments",
    "بيسوم_سوم_5_SWMM_استثناء": "pyswmm.swmm5.SWMMException",
    "بيسوم_سوم_5_بي_SWMM": "pyswmm.swmm5.PySWMM",
    "بيسوم_سوم_5_بي_SWMM_اوتفال_إحصاءات": "pyswmm.swmm5.PySWMM.outfall_statistics",
    "بيسوم_سوم_5_بي_SWMM_بومب_إحصاءات": "pyswmm.swmm5.PySWMM.pump_statistics",
    "بيسوم_سوم_5_بي_SWMM_جلب_بروجيكت_حجم": "pyswmm.swmm5.PySWMM.getProjectSize",
    "بيسوم_سوم_5_بي_SWMM_جلب_جاج_بريسيب": "pyswmm.swmm5.PySWMM.getGagePrecip",
    "بيسوم_سوم_5_بي_SWMM_جلب_سوبكاتش_اوت_كونيكتيون": "pyswmm.swmm5.PySWMM.getSubcatchOutConnection",
    "بيسوم_سوم_5_بي_SWMM_جلب_سوبكاتش_بارام": "pyswmm.swmm5.PySWMM.getSubcatchParam",
    "بيسوم_سوم_5_بي_SWMM_جلب_سوبكاتش_بولوت": "pyswmm.swmm5.PySWMM.getSubcatchPollut",
    "بيسوم_سوم_5_بي_SWMM_جلب_سوبكاتش_نتيجة": "pyswmm.swmm5.PySWMM.getSubcatchResult",
    "بيسوم_سوم_5_بي_SWMM_جلب_سيم_اناليسيس_سيتينج": "pyswmm.swmm5.PySWMM.getSimAnalysisSetting",
    "بيسوم_سوم_5_بي_SWMM_جلب_سيم_خيار_سيتينج": "pyswmm.swmm5.PySWMM.getSimOptionSetting",
    "بيسوم_سوم_5_بي_SWMM_جلب_سيم_ونيت": "pyswmm.swmm5.PySWMM.getSimUnit",
    "بيسوم_سوم_5_بي_SWMM_جلب_سيمولاتيون_تاريخ_وقت": "pyswmm.swmm5.PySWMM.getSimulationDateTime",
    "بيسوم_سوم_5_بي_SWMM_جلب_كورينت_سيمولاتيون_وقت": "pyswmm.swmm5.PySWMM.getCurrentSimulationTime",
    "بيسوم_سوم_5_بي_SWMM_جلب_ليد_C_بارام": "pyswmm.swmm5.PySWMM.getLidCParam",
    "بيسوم_سوم_5_بي_SWMM_جلب_ليد_C_وفيرفلو": "pyswmm.swmm5.PySWMM.getLidCOverflow",
    "بيسوم_سوم_5_بي_SWMM_جلب_ليد_G_نتيجة": "pyswmm.swmm5.PySWMM.getLidGResult",
    "بيسوم_سوم_5_بي_SWMM_جلب_ليد_U_بارام": "pyswmm.swmm5.PySWMM.getLidUParam",
    "بيسوم_سوم_5_بي_SWMM_جلب_ليد_U_خيار": "pyswmm.swmm5.PySWMM.getLidUOption",
    "بيسوم_سوم_5_بي_SWMM_جلب_ليد_U_عدد": "pyswmm.swmm5.PySWMM.getLidUCount",
    "بيسوم_سوم_5_بي_SWMM_جلب_ليد_U_فلوكس_راتيس": "pyswmm.swmm5.PySWMM.getLidUFluxRates",
    "بيسوم_سوم_5_بي_SWMM_جلب_ليد_U_نتيجة": "pyswmm.swmm5.PySWMM.getLidUResult",
    "بيسوم_سوم_5_بي_SWMM_جلب_لينك_بارام": "pyswmm.swmm5.PySWMM.getLinkParam",
    "بيسوم_سوم_5_بي_SWMM_جلب_لينك_بولوت": "pyswmm.swmm5.PySWMM.getLinkPollut",
    "بيسوم_سوم_5_بي_SWMM_جلب_لينك_كونيكتيونس": "pyswmm.swmm5.PySWMM.getLinkConnections",
    "بيسوم_سوم_5_بي_SWMM_جلب_لينك_نتيجة": "pyswmm.swmm5.PySWMM.getLinkResult",
    "بيسوم_سوم_5_بي_SWMM_جلب_لينك_نوع": "pyswmm.swmm5.PySWMM.getLinkType",
    "بيسوم_سوم_5_بي_SWMM_جلب_نود_بارام": "pyswmm.swmm5.PySWMM.getNodeParam",
    "بيسوم_سوم_5_بي_SWMM_جلب_نود_بولوت": "pyswmm.swmm5.PySWMM.getNodePollut",
    "بيسوم_سوم_5_بي_SWMM_جلب_نود_نتيجة": "pyswmm.swmm5.PySWMM.getNodeResult",
    "بيسوم_سوم_5_بي_SWMM_جلب_نود_نوع": "pyswmm.swmm5.PySWMM.getNodeType",
    "بيسوم_سوم_5_بي_SWMM_جلب_وبجيكت_ID_فهرس": "pyswmm.swmm5.PySWMM.getObjectIDIndex",
    "بيسوم_سوم_5_بي_SWMM_جلب_وبجيكت_ID_قائمة": "pyswmm.swmm5.PySWMM.getObjectIDList",
    "بيسوم_سوم_5_بي_SWMM_جلب_وبجيكت_يد": "pyswmm.swmm5.PySWMM.getObjectId",
    "بيسوم_سوم_5_بي_SWMM_رونوف_راوتينج_إحصاءات": "pyswmm.swmm5.PySWMM.runoff_routing_stats",
    "بيسوم_سوم_5_بي_SWMM_ستوراج_إحصاءات": "pyswmm.swmm5.PySWMM.storage_statistics",
    "بيسوم_سوم_5_بي_SWMM_سوبكاتش_إحصاءات": "pyswmm.swmm5.PySWMM.subcatch_statistics",
    "بيسوم_سوم_5_بي_SWMM_سوم_أغلق": "pyswmm.swmm5.PySWMM.swmm_close",
    "بيسوم_سوم_5_بي_SWMM_سوم_افتح": "pyswmm.swmm5.PySWMM.swmm_open",
    "بيسوم_سوم_5_بي_SWMM_سوم_بدء": "pyswmm.swmm5.PySWMM.swmm_start",
    "بيسوم_سوم_5_بي_SWMM_سوم_جلب_فيرسيون": "pyswmm.swmm5.PySWMM.swmm_getVersion",
    "بيسوم_سوم_5_بي_SWMM_سوم_جلب_ماس_بال_ير": "pyswmm.swmm5.PySWMM.swmm_getMassBalErr",
    "بيسوم_سوم_5_بي_SWMM_سوم_ريبورت": "pyswmm.swmm5.PySWMM.swmm_report",
    "بيسوم_سوم_5_بي_SWMM_سوم_ساف_هوتستارت": "pyswmm.swmm5.PySWMM.swmm_save_hotstart",
    "بيسوم_سوم_5_بي_SWMM_سوم_ستريد": "pyswmm.swmm5.PySWMM.swmm_stride",
    "بيسوم_سوم_5_بي_SWMM_سوم_ستيب": "pyswmm.swmm5.PySWMM.swmm_step",
    "بيسوم_سوم_5_بي_SWMM_سوم_شغّل": "pyswmm.swmm5.PySWMM.swmm_run",
    "بيسوم_سوم_5_بي_SWMM_سوم_نهاية": "pyswmm.swmm5.PySWMM.swmm_end",
    "بيسوم_سوم_5_بي_SWMM_سوم_وس_هوتستارت": "pyswmm.swmm5.PySWMM.swmm_use_hotstart",
    "بيسوم_سوم_5_بي_SWMM_سوم_يكسيك": "pyswmm.swmm5.PySWMM.swmmExec",
    "بيسوم_سوم_5_بي_SWMM_ضبط_اوتفال_ستاج": "pyswmm.swmm5.PySWMM.setOutfallStage",
    "بيسوم_سوم_5_بي_SWMM_ضبط_جاج_بريسيب": "pyswmm.swmm5.PySWMM.setGagePrecip",
    "بيسوم_سوم_5_بي_SWMM_ضبط_سوبكاتش_بارام": "pyswmm.swmm5.PySWMM.setSubcatchParam",
    "بيسوم_سوم_5_بي_SWMM_ضبط_سيمولاتيون_تاريخ_وقت": "pyswmm.swmm5.PySWMM.setSimulationDateTime",
    "بيسوم_سوم_5_بي_SWMM_ضبط_ليد_C_بارام": "pyswmm.swmm5.PySWMM.setLidCParam",
    "بيسوم_سوم_5_بي_SWMM_ضبط_ليد_U_بارام": "pyswmm.swmm5.PySWMM.setLidUParam",
    "بيسوم_سوم_5_بي_SWMM_ضبط_ليد_U_خيار": "pyswmm.swmm5.PySWMM.setLidUOption",
    "بيسوم_سوم_5_بي_SWMM_ضبط_لينك_بارام": "pyswmm.swmm5.PySWMM.setLinkParam",
    "بيسوم_سوم_5_بي_SWMM_ضبط_لينك_بولوت": "pyswmm.swmm5.PySWMM.setLinkPollut",
    "بيسوم_سوم_5_بي_SWMM_ضبط_لينك_سيتينج": "pyswmm.swmm5.PySWMM.setLinkSetting",
    "بيسوم_سوم_5_بي_SWMM_ضبط_نود_بارام": "pyswmm.swmm5.PySWMM.setNodeParam",
    "بيسوم_سوم_5_بي_SWMM_ضبط_نود_بولوت": "pyswmm.swmm5.PySWMM.setNodePollut",
    "بيسوم_سوم_5_بي_SWMM_ضبط_نود_ينفلو": "pyswmm.swmm5.PySWMM.setNodeInflow",
    "بيسوم_سوم_5_بي_SWMM_فلو_راوتينج_إحصاءات": "pyswmm.swmm5.PySWMM.flow_routing_stats",
    "بيسوم_سوم_5_بي_SWMM_كوندويت_إحصاءات": "pyswmm.swmm5.PySWMM.conduit_statistics",
    "بيسوم_سوم_5_بي_SWMM_نود_إحصاءات": "pyswmm.swmm5.PySWMM.node_statistics",
    "بيسوم_سوم_5_بي_SWMM_نود_ينفلو": "pyswmm.swmm5.PySWMM.node_inflow",
    "بيسوم_سوم_5_بي_SWMM_وبجيكت_I_ديكسيست": "pyswmm.swmm5.PySWMM.ObjectIDexist",
    "بيسوم_سوم_5_بيسوم_استثناء": "pyswmm.swmm5.PYSWMMException",
    "بيسوم_سيستيم_سيستيم_إحصاءات": "pyswmm.system.SystemStats",
    "بيسوم_سيمولاتيون_سيمولاتيون": "pyswmm.simulation.Simulation",
    "بيسوم_سيمولاتيون_سيمولاتيون_أضف_بعد_أغلق": "pyswmm.simulation.Simulation.add_after_close",
    "بيسوم_سيمولاتيون_سيمولاتيون_أضف_بعد_بدء": "pyswmm.simulation.Simulation.add_after_start",
    "بيسوم_سيمولاتيون_سيمولاتيون_أضف_بعد_ستيب": "pyswmm.simulation.Simulation.add_after_step",
    "بيسوم_سيمولاتيون_سيمولاتيون_أضف_بعد_نهاية": "pyswmm.simulation.Simulation.add_after_end",
    "بيسوم_سيمولاتيون_سيمولاتيون_أضف_قبل_بدء": "pyswmm.simulation.Simulation.add_before_start",
    "بيسوم_سيمولاتيون_سيمولاتيون_أضف_قبل_ستيب": "pyswmm.simulation.Simulation.add_before_step",
    "بيسوم_سيمولاتيون_سيمولاتيون_أضف_قبل_نهاية": "pyswmm.simulation.Simulation.add_before_end",
    "بيسوم_سيمولاتيون_سيمولاتيون_أغلق": "pyswmm.simulation.Simulation.close",
    "بيسوم_سيمولاتيون_سيمولاتيون_بدء": "pyswmm.simulation.Simulation.start",
    "بيسوم_سيمولاتيون_سيمولاتيون_بر_إعداد": "pyswmm.simulation.SimulationPreConfig",
    "بيسوم_سيمولاتيون_سيمولاتيون_بر_إعداد_أضف_حدّث_حسب_توكين": "pyswmm.simulation.SimulationPreConfig.add_update_by_token",
    "بيسوم_سيمولاتيون_سيمولاتيون_بر_إعداد_ابلي_تشانجيس": "pyswmm.simulation.SimulationPreConfig.apply_changes",
    "بيسوم_سيمولاتيون_سيمولاتيون_تيرمينات_سيمولاتيون": "pyswmm.simulation.Simulation.terminate_simulation",
    "بيسوم_سيمولاتيون_سيمولاتيون_ريبورت": "pyswmm.simulation.Simulation.report",
    "بيسوم_سيمولاتيون_سيمولاتيون_ساف_هوتستارت": "pyswmm.simulation.Simulation.save_hotstart",
    "بيسوم_سيمولاتيون_سيمولاتيون_ستيب_ادفانك": "pyswmm.simulation.Simulation.step_advance",
    "بيسوم_سيمولاتيون_سيمولاتيون_وس_هوتستارت": "pyswmm.simulation.Simulation.use_hotstart",
    "بيسوم_سيمولاتيون_سيمولاتيون_يكسيكوت": "pyswmm.simulation.Simulation.execute",
    "بيسوم_سيمولاتيون_سيمولاتيون_ينيتيال_كونديتيونس": "pyswmm.simulation.Simulation.initial_conditions",
    "بيسوم_ليدجراوبس_ليد_جراوبس": "pyswmm.lidgroups.LidGroups",
    "بيسوم_ليدجراوبس_ليد_جمّع": "pyswmm.lidgroups.LidGroup",
    "بيسوم_ليدجراوبس_ليد_ونيت": "pyswmm.lidgroups.LidUnit",
    "بيسوم_ليدكونترولس_ليد_كونترول": "pyswmm.lidcontrols.LidControl",
    "بيسوم_ليدكونترولس_ليد_كونترولس": "pyswmm.lidcontrols.LidControls",
    "بيسوم_ليدليرس_بافيمينت": "pyswmm.lidlayers.Pavement",
    "بيسوم_ليدليرس_درين": "pyswmm.lidlayers.Drain",
    "بيسوم_ليدليرس_درين_مات": "pyswmm.lidlayers.DrainMat",
    "بيسوم_ليدليرس_ستوراج": "pyswmm.lidlayers.Storage",
    "بيسوم_ليدليرس_سورفاك": "pyswmm.lidlayers.Surface",
    "بيسوم_ليدليرس_سويل": "pyswmm.lidlayers.Soil",
    "بيسوم_ليدونيتس_بافيمينت": "pyswmm.lidunits.Pavement",
    "بيسوم_ليدونيتس_ستوراج": "pyswmm.lidunits.Storage",
    "بيسوم_ليدونيتس_سورفاك": "pyswmm.lidunits.Surface",
    "بيسوم_ليدونيتس_سويل": "pyswmm.lidunits.Soil",
    "بيسوم_ليدونيتس_واتير_بالانك": "pyswmm.lidunits.WaterBalance",
    "بيسوم_لينكس_بومب": "pyswmm.links.Pump",
    "بيسوم_لينكس_كوندويت": "pyswmm.links.Conduit",
    "بيسوم_لينكس_لينك": "pyswmm.links.Link",
    "بيسوم_لينكس_لينك_هل_اوتليت": "pyswmm.links.Link.is_outlet",
    "بيسوم_لينكس_لينك_هل_بومب": "pyswmm.links.Link.is_pump",
    "بيسوم_لينكس_لينك_هل_كوندويت": "pyswmm.links.Link.is_conduit",
    "بيسوم_لينكس_لينك_هل_وريفيك": "pyswmm.links.Link.is_orifice",
    "بيسوم_لينكس_لينك_هل_وير": "pyswmm.links.Link.is_weir",
    "بيسوم_لينكس_لينكس": "pyswmm.links.Links",
    "بيسوم_نوديس_اوتفال": "pyswmm.nodes.Outfall",
    "بيسوم_نوديس_اوتفال_اوتفال_ستاج": "pyswmm.nodes.Outfall.outfall_stage",
    "بيسوم_نوديس_ستوراج": "pyswmm.nodes.Storage",
    "بيسوم_نوديس_نود": "pyswmm.nodes.Node",
    "بيسوم_نوديس_نود_جينيراتيد_ينفلو": "pyswmm.nodes.Node.generated_inflow",
    "بيسوم_نوديس_نود_هل_اوتفال": "pyswmm.nodes.Node.is_outfall",
    "بيسوم_نوديس_نود_هل_جونكتيون": "pyswmm.nodes.Node.is_junction",
    "بيسوم_نوديس_نود_هل_ديفيدير": "pyswmm.nodes.Node.is_divider",
    "بيسوم_نوديس_نود_هل_ستوراج": "pyswmm.nodes.Node.is_storage",
    "بيسوم_نوديس_نوديس": "pyswmm.nodes.Nodes",
    "بيسوم_وارنينجس_سيمولاتيون_كونتيكست_وارنينج": "pyswmm.warnings.SimulationContextWarning",
    "بيسوم_وتيلس_فيكستوريس_جلب_موديل_فيليس": "pyswmm.utils.fixtures.get_model_files",
    "بيسوم_يرورس_اوتبوت_استثناء": "pyswmm.errors.OutputException",
    "بيسوم_يرورس_مولتي_سيمولاتيون_خطأ": "pyswmm.errors.MultiSimulationError",
    "بيسوم_يرورس_ينكومبليت_سيمولاتيون": "pyswmm.errors.IncompleteSimulation",
}

PYSWMM_CONSTS = {
}

IMPORT_MODULES = ['pyswmm', 'pyswmm.errors', 'pyswmm.lidcontrols', 'pyswmm.lidgroups', 'pyswmm.lidlayers', 'pyswmm.lidunits', 'pyswmm.links', 'pyswmm.nodes', 'pyswmm.output', 'pyswmm.raingages', 'pyswmm.simulation', 'pyswmm.subcatchments', 'pyswmm.swmm5', 'pyswmm.system', 'pyswmm.toolkitapi', 'pyswmm.utils.fixtures', 'pyswmm.warnings']
IMPORT_CHECK = r"(?<![\w.])(?:pyswmm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSWMM_HELP = [
    "# pyswmm - مكتبة pyswmm للغة APL",
]

_PYSWMM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyswmm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSWMM_CONSTS:
        return PYSWMM_CONSTS[word]
    if word in PYSWMM_FUNCS:
        return PYSWMM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSWMM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSWMM_TOKEN.sub(_pyswmm_replace, text)
