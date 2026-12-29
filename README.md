Last updated: 2026-12-06

# مكتبة pyswmm للغة APL

مكتبة pyswmm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyswmm`.

## التثبيت

```
عمار مكتبة تحميل pyswmm
```

أو من داخل مشروعك:

```apl
استورد pyswmm
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyswmm`، فلازم تكون متسطبة:

```
pip install pyswmm
```

## الكلمات اللي بتضيفها

**198 عنصراً عربياً** (الدوال: 198، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيسوم_اوتبوت_اوت_اتريبوت_أساس` | `pyswmm.output.OutAttributeBase` | دالة |
| `بيسوم_اوتبوت_اوتبوت` | `pyswmm.output.Output` | دالة |
| `بيسوم_اوتبوت_اوتبوت_أغلق` | `pyswmm.output.Output.close` | دالة |
| `بيسوم_اوتبوت_اوتبوت_افتح` | `pyswmm.output.Output.open` | دالة |
| `بيسوم_اوتبوت_اوتبوت_افتح_هاندلير` | `pyswmm.output.output_open_handler` | دالة |
| `بيسوم_اوتبوت_اوتبوت_سوبكاتش_اتريبوت` | `pyswmm.output.Output.subcatch_attribute` | دالة |
| `بيسوم_اوتبوت_اوتبوت_سوبكاتش_سيريس` | `pyswmm.output.Output.subcatch_series` | دالة |
| `بيسوم_اوتبوت_اوتبوت_سوبكاتش_نتيجة` | `pyswmm.output.Output.subcatch_result` | دالة |
| `بيسوم_اوتبوت_اوتبوت_سيستيم_سيريس` | `pyswmm.output.Output.system_series` | دالة |
| `بيسوم_اوتبوت_اوتبوت_سيستيم_نتيجة` | `pyswmm.output.Output.system_result` | دالة |
| `بيسوم_اوتبوت_اوتبوت_فيريفي_فهرس` | `pyswmm.output.Output.verify_index` | دالة |
| `بيسوم_اوتبوت_اوتبوت_فيريفي_وقت` | `pyswmm.output.Output.verify_time` | دالة |
| `بيسوم_اوتبوت_اوتبوت_لينك_اتريبوت` | `pyswmm.output.Output.link_attribute` | دالة |
| `بيسوم_اوتبوت_اوتبوت_لينك_سيريس` | `pyswmm.output.Output.link_series` | دالة |
| `بيسوم_اوتبوت_اوتبوت_لينك_نتيجة` | `pyswmm.output.Output.link_result` | دالة |
| `بيسوم_اوتبوت_اوتبوت_نود_اتريبوت` | `pyswmm.output.Output.node_attribute` | دالة |
| `بيسوم_اوتبوت_اوتبوت_نود_سيريس` | `pyswmm.output.Output.node_series` | دالة |
| `بيسوم_اوتبوت_اوتبوت_نود_نتيجة` | `pyswmm.output.Output.node_result` | دالة |
| `بيسوم_اوتبوت_اوتبوت_وبجيكت_اسم` | `pyswmm.output.Output.object_name` | دالة |
| `بيسوم_اوتبوت_سوبكاتش_سيريس` | `pyswmm.output.SubcatchSeries` | دالة |
| `بيسوم_اوتبوت_سيستيم_سيريس` | `pyswmm.output.SystemSeries` | دالة |
| `بيسوم_اوتبوت_لينك_سيريس` | `pyswmm.output.LinkSeries` | دالة |
| `بيسوم_اوتبوت_نود_سيريس` | `pyswmm.output.NodeSeries` | دالة |
| `بيسوم_تولكيتابي_SMO_ابي_فونكتيون` | `pyswmm.toolkitapi.SMO_apiFunction` | دالة |
| `بيسوم_تولكيتابي_SMO_سوبكاتش_اتريبوت` | `pyswmm.toolkitapi.SMO_subcatchAttribute` | دالة |
| `بيسوم_تولكيتابي_SMO_سيستيم_اتريبوت` | `pyswmm.toolkitapi.SMO_systemAttribute` | دالة |
| `بيسوم_تولكيتابي_SMO_لينك_اتريبوت` | `pyswmm.toolkitapi.SMO_linkAttribute` | دالة |
| `بيسوم_تولكيتابي_SMO_نود_اتريبوت` | `pyswmm.toolkitapi.SMO_nodeAttribute` | دالة |
| `بيسوم_تولكيتابي_SMO_وقت` | `pyswmm.toolkitapi.SMO_time` | دالة |
| `بيسوم_تولكيتابي_SMO_ونيت` | `pyswmm.toolkitapi.SMO_unit` | دالة |
| `بيسوم_تولكيتابي_SMO_يليمينت_عدد` | `pyswmm.toolkitapi.SMO_elementCount` | دالة |
| `بيسوم_تولكيتابي_SMO_يليمينت_نوع` | `pyswmm.toolkitapi.SMO_elementType` | دالة |
| `بيسوم_تولكيتابي_اوتفال_إحصاءات` | `pyswmm.toolkitapi.OutfallStats` | دالة |
| `بيسوم_تولكيتابي_بومب_إحصاءات` | `pyswmm.toolkitapi.PumpStats` | دالة |
| `بيسوم_تولكيتابي_راوتينج_توتالس` | `pyswmm.toolkitapi.RoutingTotals` | دالة |
| `بيسوم_تولكيتابي_رونوف_توتالس` | `pyswmm.toolkitapi.RunoffTotals` | دالة |
| `بيسوم_تولكيتابي_رين_جاج_ريسولتس` | `pyswmm.toolkitapi.RainGageResults` | دالة |
| `بيسوم_تولكيتابي_ستوراج_إحصاءات` | `pyswmm.toolkitapi.StorageStats` | دالة |
| `بيسوم_تولكيتابي_سوبك_إحصاءات` | `pyswmm.toolkitapi.SubcStats` | دالة |
| `بيسوم_تولكيتابي_سوبك_بارامس` | `pyswmm.toolkitapi.SubcParams` | دالة |
| `بيسوم_تولكيتابي_سوبك_بولوت` | `pyswmm.toolkitapi.SubcPollut` | دالة |
| `بيسوم_تولكيتابي_سوبك_ريسولتس` | `pyswmm.toolkitapi.SubcResults` | دالة |
| `بيسوم_تولكيتابي_سيم_اناليسيس_سيتينجس` | `pyswmm.toolkitapi.SimAnalysisSettings` | دالة |
| `بيسوم_تولكيتابي_سيمولاتيون_باراميتيرس` | `pyswmm.toolkitapi.SimulationParameters` | دالة |
| `بيسوم_تولكيتابي_سيمولاتيون_وقت` | `pyswmm.toolkitapi.SimulationTime` | دالة |
| `بيسوم_تولكيتابي_سيمولاتيون_ونيتس` | `pyswmm.toolkitapi.SimulationUnits` | دالة |
| `بيسوم_تولكيتابي_ليد_U_بارامس` | `pyswmm.toolkitapi.LidUParams` | دالة |
| `بيسوم_تولكيتابي_ليد_U_خيارات` | `pyswmm.toolkitapi.LidUOptions` | دالة |
| `بيسوم_تولكيتابي_ليد_ريسولتس` | `pyswmm.toolkitapi.LidResults` | دالة |
| `بيسوم_تولكيتابي_ليد_ليرس` | `pyswmm.toolkitapi.LidLayers` | دالة |
| `بيسوم_تولكيتابي_ليد_ليرس_بروبيرتي` | `pyswmm.toolkitapi.LidLayersProperty` | دالة |
| `بيسوم_تولكيتابي_لينك_إحصاءات` | `pyswmm.toolkitapi.LinkStats` | دالة |
| `بيسوم_تولكيتابي_لينك_بارامس` | `pyswmm.toolkitapi.LinkParams` | دالة |
| `بيسوم_تولكيتابي_لينك_بولوت` | `pyswmm.toolkitapi.LinkPollut` | دالة |
| `بيسوم_تولكيتابي_لينك_ريسولتس` | `pyswmm.toolkitapi.LinkResults` | دالة |
| `بيسوم_تولكيتابي_لينك_نوع` | `pyswmm.toolkitapi.LinkType` | دالة |
| `بيسوم_تولكيتابي_نود_إحصاءات` | `pyswmm.toolkitapi.NodeStats` | دالة |
| `بيسوم_تولكيتابي_نود_بارامس` | `pyswmm.toolkitapi.NodeParams` | دالة |
| `بيسوم_تولكيتابي_نود_بولوت` | `pyswmm.toolkitapi.NodePollut` | دالة |
| `بيسوم_تولكيتابي_نود_ريسولتس` | `pyswmm.toolkitapi.NodeResults` | دالة |
| `بيسوم_تولكيتابي_نود_نوع` | `pyswmm.toolkitapi.NodeType` | دالة |
| `بيسوم_تولكيتابي_هوتستارت_ملف` | `pyswmm.toolkitapi.HotstartFile` | دالة |
| `بيسوم_تولكيتابي_وبجيكت_نوع` | `pyswmm.toolkitapi.ObjectType` | دالة |
| `بيسوم_رينجاجيس_رين_جاج` | `pyswmm.raingages.RainGage` | دالة |
| `بيسوم_رينجاجيس_رين_جاجيس` | `pyswmm.raingages.RainGages` | دالة |
| `بيسوم_سوبكاتشمينتس_سوبكاتشمينت` | `pyswmm.subcatchments.Subcatchment` | دالة |
| `بيسوم_سوبكاتشمينتس_سوبكاتشمينتس` | `pyswmm.subcatchments.Subcatchments` | دالة |
| `بيسوم_سوم_5_SWMM_استثناء` | `pyswmm.swmm5.SWMMException` | دالة |
| `بيسوم_سوم_5_بي_SWMM` | `pyswmm.swmm5.PySWMM` | دالة |
| `بيسوم_سوم_5_بي_SWMM_اوتفال_إحصاءات` | `pyswmm.swmm5.PySWMM.outfall_statistics` | دالة |
| `بيسوم_سوم_5_بي_SWMM_بومب_إحصاءات` | `pyswmm.swmm5.PySWMM.pump_statistics` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_بروجيكت_حجم` | `pyswmm.swmm5.PySWMM.getProjectSize` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_جاج_بريسيب` | `pyswmm.swmm5.PySWMM.getGagePrecip` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_سوبكاتش_اوت_كونيكتيون` | `pyswmm.swmm5.PySWMM.getSubcatchOutConnection` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_سوبكاتش_بارام` | `pyswmm.swmm5.PySWMM.getSubcatchParam` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_سوبكاتش_بولوت` | `pyswmm.swmm5.PySWMM.getSubcatchPollut` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_سوبكاتش_نتيجة` | `pyswmm.swmm5.PySWMM.getSubcatchResult` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_سيم_اناليسيس_سيتينج` | `pyswmm.swmm5.PySWMM.getSimAnalysisSetting` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_سيم_خيار_سيتينج` | `pyswmm.swmm5.PySWMM.getSimOptionSetting` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_سيم_ونيت` | `pyswmm.swmm5.PySWMM.getSimUnit` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_سيمولاتيون_تاريخ_وقت` | `pyswmm.swmm5.PySWMM.getSimulationDateTime` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_كورينت_سيمولاتيون_وقت` | `pyswmm.swmm5.PySWMM.getCurrentSimulationTime` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_ليد_C_بارام` | `pyswmm.swmm5.PySWMM.getLidCParam` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_ليد_C_وفيرفلو` | `pyswmm.swmm5.PySWMM.getLidCOverflow` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_ليد_G_نتيجة` | `pyswmm.swmm5.PySWMM.getLidGResult` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_ليد_U_بارام` | `pyswmm.swmm5.PySWMM.getLidUParam` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_ليد_U_خيار` | `pyswmm.swmm5.PySWMM.getLidUOption` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_ليد_U_عدد` | `pyswmm.swmm5.PySWMM.getLidUCount` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_ليد_U_فلوكس_راتيس` | `pyswmm.swmm5.PySWMM.getLidUFluxRates` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_ليد_U_نتيجة` | `pyswmm.swmm5.PySWMM.getLidUResult` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_لينك_بارام` | `pyswmm.swmm5.PySWMM.getLinkParam` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_لينك_بولوت` | `pyswmm.swmm5.PySWMM.getLinkPollut` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_لينك_كونيكتيونس` | `pyswmm.swmm5.PySWMM.getLinkConnections` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_لينك_نتيجة` | `pyswmm.swmm5.PySWMM.getLinkResult` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_لينك_نوع` | `pyswmm.swmm5.PySWMM.getLinkType` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_نود_بارام` | `pyswmm.swmm5.PySWMM.getNodeParam` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_نود_بولوت` | `pyswmm.swmm5.PySWMM.getNodePollut` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_نود_نتيجة` | `pyswmm.swmm5.PySWMM.getNodeResult` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_نود_نوع` | `pyswmm.swmm5.PySWMM.getNodeType` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_وبجيكت_ID_فهرس` | `pyswmm.swmm5.PySWMM.getObjectIDIndex` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_وبجيكت_ID_قائمة` | `pyswmm.swmm5.PySWMM.getObjectIDList` | دالة |
| `بيسوم_سوم_5_بي_SWMM_جلب_وبجيكت_يد` | `pyswmm.swmm5.PySWMM.getObjectId` | دالة |
| `بيسوم_سوم_5_بي_SWMM_رونوف_راوتينج_إحصاءات` | `pyswmm.swmm5.PySWMM.runoff_routing_stats` | دالة |
| `بيسوم_سوم_5_بي_SWMM_ستوراج_إحصاءات` | `pyswmm.swmm5.PySWMM.storage_statistics` | دالة |
| `بيسوم_سوم_5_بي_SWMM_سوبكاتش_إحصاءات` | `pyswmm.swmm5.PySWMM.subcatch_statistics` | دالة |
| `بيسوم_سوم_5_بي_SWMM_سوم_أغلق` | `pyswmm.swmm5.PySWMM.swmm_close` | دالة |
| `بيسوم_سوم_5_بي_SWMM_سوم_افتح` | `pyswmm.swmm5.PySWMM.swmm_open` | دالة |
| `بيسوم_سوم_5_بي_SWMM_سوم_بدء` | `pyswmm.swmm5.PySWMM.swmm_start` | دالة |
| `بيسوم_سوم_5_بي_SWMM_سوم_جلب_فيرسيون` | `pyswmm.swmm5.PySWMM.swmm_getVersion` | دالة |
| `بيسوم_سوم_5_بي_SWMM_سوم_جلب_ماس_بال_ير` | `pyswmm.swmm5.PySWMM.swmm_getMassBalErr` | دالة |
| `بيسوم_سوم_5_بي_SWMM_سوم_ريبورت` | `pyswmm.swmm5.PySWMM.swmm_report` | دالة |
| `بيسوم_سوم_5_بي_SWMM_سوم_ساف_هوتستارت` | `pyswmm.swmm5.PySWMM.swmm_save_hotstart` | دالة |
| `بيسوم_سوم_5_بي_SWMM_سوم_ستريد` | `pyswmm.swmm5.PySWMM.swmm_stride` | دالة |
| `بيسوم_سوم_5_بي_SWMM_سوم_ستيب` | `pyswmm.swmm5.PySWMM.swmm_step` | دالة |
| `بيسوم_سوم_5_بي_SWMM_سوم_شغّل` | `pyswmm.swmm5.PySWMM.swmm_run` | دالة |
| `بيسوم_سوم_5_بي_SWMM_سوم_نهاية` | `pyswmm.swmm5.PySWMM.swmm_end` | دالة |
| `بيسوم_سوم_5_بي_SWMM_سوم_وس_هوتستارت` | `pyswmm.swmm5.PySWMM.swmm_use_hotstart` | دالة |
| `بيسوم_سوم_5_بي_SWMM_سوم_يكسيك` | `pyswmm.swmm5.PySWMM.swmmExec` | دالة |
| `بيسوم_سوم_5_بي_SWMM_ضبط_اوتفال_ستاج` | `pyswmm.swmm5.PySWMM.setOutfallStage` | دالة |
| `بيسوم_سوم_5_بي_SWMM_ضبط_جاج_بريسيب` | `pyswmm.swmm5.PySWMM.setGagePrecip` | دالة |
| `بيسوم_سوم_5_بي_SWMM_ضبط_سوبكاتش_بارام` | `pyswmm.swmm5.PySWMM.setSubcatchParam` | دالة |
| `بيسوم_سوم_5_بي_SWMM_ضبط_سيمولاتيون_تاريخ_وقت` | `pyswmm.swmm5.PySWMM.setSimulationDateTime` | دالة |
| `بيسوم_سوم_5_بي_SWMM_ضبط_ليد_C_بارام` | `pyswmm.swmm5.PySWMM.setLidCParam` | دالة |
| `بيسوم_سوم_5_بي_SWMM_ضبط_ليد_U_بارام` | `pyswmm.swmm5.PySWMM.setLidUParam` | دالة |
| `بيسوم_سوم_5_بي_SWMM_ضبط_ليد_U_خيار` | `pyswmm.swmm5.PySWMM.setLidUOption` | دالة |
| `بيسوم_سوم_5_بي_SWMM_ضبط_لينك_بارام` | `pyswmm.swmm5.PySWMM.setLinkParam` | دالة |
| `بيسوم_سوم_5_بي_SWMM_ضبط_لينك_بولوت` | `pyswmm.swmm5.PySWMM.setLinkPollut` | دالة |
| `بيسوم_سوم_5_بي_SWMM_ضبط_لينك_سيتينج` | `pyswmm.swmm5.PySWMM.setLinkSetting` | دالة |
| `بيسوم_سوم_5_بي_SWMM_ضبط_نود_بارام` | `pyswmm.swmm5.PySWMM.setNodeParam` | دالة |
| `بيسوم_سوم_5_بي_SWMM_ضبط_نود_بولوت` | `pyswmm.swmm5.PySWMM.setNodePollut` | دالة |
| `بيسوم_سوم_5_بي_SWMM_ضبط_نود_ينفلو` | `pyswmm.swmm5.PySWMM.setNodeInflow` | دالة |
| `بيسوم_سوم_5_بي_SWMM_فلو_راوتينج_إحصاءات` | `pyswmm.swmm5.PySWMM.flow_routing_stats` | دالة |
| `بيسوم_سوم_5_بي_SWMM_كوندويت_إحصاءات` | `pyswmm.swmm5.PySWMM.conduit_statistics` | دالة |
| `بيسوم_سوم_5_بي_SWMM_نود_إحصاءات` | `pyswmm.swmm5.PySWMM.node_statistics` | دالة |
| `بيسوم_سوم_5_بي_SWMM_نود_ينفلو` | `pyswmm.swmm5.PySWMM.node_inflow` | دالة |
| `بيسوم_سوم_5_بي_SWMM_وبجيكت_I_ديكسيست` | `pyswmm.swmm5.PySWMM.ObjectIDexist` | دالة |
| `بيسوم_سوم_5_بيسوم_استثناء` | `pyswmm.swmm5.PYSWMMException` | دالة |
| `بيسوم_سيستيم_سيستيم_إحصاءات` | `pyswmm.system.SystemStats` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون` | `pyswmm.simulation.Simulation` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_أضف_بعد_أغلق` | `pyswmm.simulation.Simulation.add_after_close` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_أضف_بعد_بدء` | `pyswmm.simulation.Simulation.add_after_start` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_أضف_بعد_ستيب` | `pyswmm.simulation.Simulation.add_after_step` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_أضف_بعد_نهاية` | `pyswmm.simulation.Simulation.add_after_end` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_أضف_قبل_بدء` | `pyswmm.simulation.Simulation.add_before_start` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_أضف_قبل_ستيب` | `pyswmm.simulation.Simulation.add_before_step` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_أضف_قبل_نهاية` | `pyswmm.simulation.Simulation.add_before_end` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_أغلق` | `pyswmm.simulation.Simulation.close` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_بدء` | `pyswmm.simulation.Simulation.start` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_بر_إعداد` | `pyswmm.simulation.SimulationPreConfig` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_بر_إعداد_أضف_حدّث_حسب_توكين` | `pyswmm.simulation.SimulationPreConfig.add_update_by_token` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_بر_إعداد_ابلي_تشانجيس` | `pyswmm.simulation.SimulationPreConfig.apply_changes` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_تيرمينات_سيمولاتيون` | `pyswmm.simulation.Simulation.terminate_simulation` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_ريبورت` | `pyswmm.simulation.Simulation.report` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_ساف_هوتستارت` | `pyswmm.simulation.Simulation.save_hotstart` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_ستيب_ادفانك` | `pyswmm.simulation.Simulation.step_advance` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_وس_هوتستارت` | `pyswmm.simulation.Simulation.use_hotstart` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_يكسيكوت` | `pyswmm.simulation.Simulation.execute` | دالة |
| `بيسوم_سيمولاتيون_سيمولاتيون_ينيتيال_كونديتيونس` | `pyswmm.simulation.Simulation.initial_conditions` | دالة |
| `بيسوم_ليدجراوبس_ليد_جراوبس` | `pyswmm.lidgroups.LidGroups` | دالة |
| `بيسوم_ليدجراوبس_ليد_جمّع` | `pyswmm.lidgroups.LidGroup` | دالة |
| `بيسوم_ليدجراوبس_ليد_ونيت` | `pyswmm.lidgroups.LidUnit` | دالة |
| `بيسوم_ليدكونترولس_ليد_كونترول` | `pyswmm.lidcontrols.LidControl` | دالة |
| `بيسوم_ليدكونترولس_ليد_كونترولس` | `pyswmm.lidcontrols.LidControls` | دالة |
| `بيسوم_ليدليرس_بافيمينت` | `pyswmm.lidlayers.Pavement` | دالة |
| `بيسوم_ليدليرس_درين` | `pyswmm.lidlayers.Drain` | دالة |
| `بيسوم_ليدليرس_درين_مات` | `pyswmm.lidlayers.DrainMat` | دالة |
| `بيسوم_ليدليرس_ستوراج` | `pyswmm.lidlayers.Storage` | دالة |
| `بيسوم_ليدليرس_سورفاك` | `pyswmm.lidlayers.Surface` | دالة |
| `بيسوم_ليدليرس_سويل` | `pyswmm.lidlayers.Soil` | دالة |
| `بيسوم_ليدونيتس_بافيمينت` | `pyswmm.lidunits.Pavement` | دالة |
| `بيسوم_ليدونيتس_ستوراج` | `pyswmm.lidunits.Storage` | دالة |
| `بيسوم_ليدونيتس_سورفاك` | `pyswmm.lidunits.Surface` | دالة |
| `بيسوم_ليدونيتس_سويل` | `pyswmm.lidunits.Soil` | دالة |
| `بيسوم_ليدونيتس_واتير_بالانك` | `pyswmm.lidunits.WaterBalance` | دالة |
| `بيسوم_لينكس_بومب` | `pyswmm.links.Pump` | دالة |
| `بيسوم_لينكس_كوندويت` | `pyswmm.links.Conduit` | دالة |
| `بيسوم_لينكس_لينك` | `pyswmm.links.Link` | دالة |
| `بيسوم_لينكس_لينك_هل_اوتليت` | `pyswmm.links.Link.is_outlet` | دالة |
| `بيسوم_لينكس_لينك_هل_بومب` | `pyswmm.links.Link.is_pump` | دالة |
| `بيسوم_لينكس_لينك_هل_كوندويت` | `pyswmm.links.Link.is_conduit` | دالة |
| `بيسوم_لينكس_لينك_هل_وريفيك` | `pyswmm.links.Link.is_orifice` | دالة |
| `بيسوم_لينكس_لينك_هل_وير` | `pyswmm.links.Link.is_weir` | دالة |
| `بيسوم_لينكس_لينكس` | `pyswmm.links.Links` | دالة |
| `بيسوم_نوديس_اوتفال` | `pyswmm.nodes.Outfall` | دالة |
| `بيسوم_نوديس_اوتفال_اوتفال_ستاج` | `pyswmm.nodes.Outfall.outfall_stage` | دالة |
| `بيسوم_نوديس_ستوراج` | `pyswmm.nodes.Storage` | دالة |
| `بيسوم_نوديس_نود` | `pyswmm.nodes.Node` | دالة |
| `بيسوم_نوديس_نود_جينيراتيد_ينفلو` | `pyswmm.nodes.Node.generated_inflow` | دالة |
| `بيسوم_نوديس_نود_هل_اوتفال` | `pyswmm.nodes.Node.is_outfall` | دالة |
| `بيسوم_نوديس_نود_هل_جونكتيون` | `pyswmm.nodes.Node.is_junction` | دالة |
| `بيسوم_نوديس_نود_هل_ديفيدير` | `pyswmm.nodes.Node.is_divider` | دالة |
| `بيسوم_نوديس_نود_هل_ستوراج` | `pyswmm.nodes.Node.is_storage` | دالة |
| `بيسوم_نوديس_نوديس` | `pyswmm.nodes.Nodes` | دالة |
| `بيسوم_وارنينجس_سيمولاتيون_كونتيكست_وارنينج` | `pyswmm.warnings.SimulationContextWarning` | دالة |
| `بيسوم_وتيلس_فيكستوريس_جلب_موديل_فيليس` | `pyswmm.utils.fixtures.get_model_files` | دالة |
| `بيسوم_يرورس_اوتبوت_استثناء` | `pyswmm.errors.OutputException` | دالة |
| `بيسوم_يرورس_مولتي_سيمولاتيون_خطأ` | `pyswmm.errors.MultiSimulationError` | دالة |
| `بيسوم_يرورس_ينكومبليت_سيمولاتيون` | `pyswmm.errors.IncompleteSimulation` | دالة |
