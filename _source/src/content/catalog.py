"""Supplier-referenced IGA catalog. Checked 2026-10-19; source links are editorial records.

IGA codes are our catalog identifiers, not factory model numbers. Marketplace sales and
ratings are deliberately excluded from customer copy. Variant-dependent values omitted.
"""

MODELS = [
    dict(code="IGA-IC01", category="ice-cream-vending", asset="ice-pink",
         name="ماكينة آيس كريم بواجهة وردية", label="واجهة وردية · شاشة طولية",
         intro="واجهة لافتة لمناطق الترفيه والمجمعات التجارية، مع شاشة اختيار طولية وفتحة استلام أمامية. يناسب هذا التجهيز تقديم الآيس كريم من نقطة بيع مستقلة.",
         specs=[("العرض × العمق × الارتفاع", "960 × 960 × 2230 مم"), ("سعة الأكواب المعلنة", "200 كوب"), ("واجهة الاختيار", "شاشة لمس طولية"), ("استلام الطلب", "فتحة أمامية")],
         highlights=["200 كوب", "عرض 96 سم", "شاشة طولية"],
         uses=["المجمعات التجارية", "مراكز الترفيه العائلي"],
         check="حدد حجم الكوب ووصفة الخليط، واطلب تأكيد قدرة التبريد والكهرباء وزمن التحضير في العرض الفني.",
         source="https://www.alibaba.com/product-detail/IPLAY-SMART-Self-service-Soft-Ice_1601051538790.html",
         evidence="Dimensions and 200-cup capacity from user-supplied 1688 screenshot, standard machine variant; software/deposit prices excluded."),
    dict(code="IGA-IC02", category="ice-cream-vending", asset="ice-haloo",
         name="ماكينة آيس كريم بواجهة زجاجية", label="واجهة زجاجية · شاشة 32 بوصة",
         intro="واجهة زجاجية واسعة تتيح مشاهدة مساحة التحضير، مع شاشة لمس لاختيار الطلب. خيار للمواقع التي تريد إبراز تجربة إعداد الآيس كريم أمام الزائر.",
         specs=[("العرض × العمق × الارتفاع", "1000 × 910 × 1980 مم"), ("شاشة اللمس", "32 بوصة"), ("القدرة المعلنة", "3000 واط"), ("الوزن المعلن", "350 كجم"), ("مرجع التجهيز", "HL-BQL-B01")],
         highlights=["شاشة 32 بوصة", "3000 واط", "واجهة زجاجية"],
         uses=["المولات", "صالات الألعاب"],
         check="تحقق من مساحة فتح الأبواب والخلوص للتهوية، وحدد الإضافات المطلوبة وخطة تنظيف مسار المنتج.",
         source="https://www.alibaba.com/product-detail/Haloo-Big-Window-Ice-Cream-Vending_1601430061768.html",
         evidence="Dimensions corroborated by haloovendingmachine.com/sale-55657700; conflicting secondary dimensions excluded."),
    dict(code="IGA-IC03", category="ice-cream-vending", asset="ice-chuanbo",
         name="ماكينة آيس كريم بشاشة عرضية", label="هيكل أبيض · اختيار باللمس",
         intro="ماكينة بواجهة بيضاء وشاشة عرضية، تجمع اختيار المنتج واستلامه في واجهة أمامية واضحة. يمكن دراسة تركيبها في المراكز التجارية والوجهات العائلية.",
         specs=[("أبعاد الهيكل المعلنة", "1950 × 960 × 880 مم"), ("الوزن المعلن", "185 كجم"), ("خزان الخليط المعلن", "16 لتر"), ("واجهة الاختيار", "شاشة لمس عرضية")],
         highlights=["خزان 16 لتر", "شاشة عرضية", "هيكل أبيض"],
         uses=["المجمعات التجارية", "المراكز العائلية"],
         check="تتضمن سلسلة المورد عدة تجهيزات؛ يُثبت مقاس الخزان والهيكل والإضافات المتفق عليها في عرض الموديل قبل الطلب.",
         source="https://www.alibaba.com/product-detail/OEM-ODM-Factory-Manufacture-Fully-Automatic_1600984266893.html",
         evidence="Listing includes multiple variants; no exact factory code assigned to the photographed cabinet."),
    dict(code="IGA-FL01", category="flower-vending", asset="flower-haloo",
         name="ماكينة ورد بخانات متعددة المقاسات", label="20 خانة · واجهة وردية وبيضاء",
         intro="خانات زجاجية بمقاسات مختلفة لعرض الباقات الصغيرة والكبيرة. يظهر هذا التكوين أربع خانات كبيرة إلى جانب ست عشرة خانة أصغر، مع شاشة اختيار في المنتصف.",
         specs=[("تكوين الواجهة المعروض", "20 خانة: 4 كبيرة و16 صغيرة"), ("الأبعاد المعلنة", "1500 × 750 × 2200 مم"), ("القدرة المعلنة", "400 واط"), ("الوزن المعلن", "280 كجم"), ("نطاق ضبط التبريد", "2–25°م"), ("الاتصال", "Wi-Fi / Ethernet / 4G، بحسب التجهيز")],
         highlights=["20 خانة", "مقاسات متنوعة", "تبريد قابل للضبط"],
         uses=["بهو الفنادق", "المراكز التجارية"],
         check="قِس أكبر باقة قبل اختيار توزيع الخانات. يُعتمد عدد الخانات وأبعادها الداخلية في الرسم الفني، ولا يُستدل عليه من رمز سلسلة المورد.",
         source="https://www.alibaba.com/product-detail/Haloo-Vending-Machine-Manufacturer-Full-Automatic_1601454817125.html",
         evidence="HL-XHJ-Y-12A title conflicts with other 12-compartment listing; exact main image is mixed 20 compartments."),
    dict(code="IGA-FL02", category="flower-vending", asset="flower-ait",
         name="ماكينة ورد سوداء بمظلة علوية", label="10 خانات · شاشة 22 بوصة",
         intro="خزانة عرض سوداء بخانات زجاجية ومظلة علوية، مع شاشة جانبية لاختيار الباقة. يناسب شكلها المداخل والأماكن التي تحتاج واجهة هادئة وواضحة.",
         specs=[("تكوين الواجهة المعروض", "10 خانات زجاجية"), ("شاشة اللمس", "22 بوصة"), ("التبريد", "ضاغط تبريد"), ("الجهد المعلن", "220–240 فولت"), ("الاتصال", "Wi-Fi / 4G، بحسب التجهيز"), ("مرجع التجهيز", "AIT-SHJ-08")],
         highlights=["10 خانات", "شاشة 22 بوصة", "مظلة علوية"],
         uses=["مداخل محلات الورد", "الممرات التجارية المغطاة"],
         check="تُطلب أبعاد الخزانة الفعلية قبل تجهيز الموقع. وجود مظلة لا يثبت تحمل المطر أو التشغيل الخارجي؛ يلزم تأكيد درجة الحماية وحرارة التشغيل.",
         source="https://www.alibaba.com/product-detail/24-hour-Indoor-Outdoor-Self-service_1601637457097.html",
         evidence="3000 mm dimension appears to describe a different configuration and is excluded; compartment count from exact image."),
    dict(code="IGA-CC01", category="cotton-candy-vending", asset="cotton-ct206",
         name="ماكينة غزل بنات بنافذة تحضير واسعة", label="سلسلة CT206 · واجهة ملونة",
         intro="واجهة بألوان صفراء وزرقاء ووردية، مع نافذة لمشاهدة تصنيع الحلوى وشاشة اختيار أعلى منطقة التحضير. تجربة مناسبة للمواقع العائلية التي تستفيد من مشاهدة التصنيع.",
         specs=[("العرض × العمق × الارتفاع", "1300 × 650 × 2000 مم"), ("القدرة المعلنة", "400–2000 واط، حسب التشغيل"), ("سعة التشغيل المعلنة", "حتى 260 حبة لكل تعبئة، حسب التجهيز"), ("الجهد المعلن", "110–220 فولت، حسب النسخة"), ("مرجع التجهيز", "CT206")],
         highlights=["عمق 65 سم", "نافذة تحضير", "حتى 260 حبة"],
         uses=["مراكز ألعاب الأطفال", "صالات الترفيه"],
         check="اختبر الأشكال المطلوبة بالسكر المعتمد، واطلب تأكيد عدد الأعواد ودورة التنظيف والنسخة الكهربائية المناسبة للموقع.",
         source="https://www.alibaba.com/product-detail/Red-Rabbit-Full-Automatic-Cotton-Candy_1601268961724.html",
         evidence="5/5 (8 product reviews), 11 sold at research time; inconsistent weight excluded."),
    dict(code="IGA-CC02", category="cotton-candy-vending", asset="cotton-chuanbo",
         name="ماكينة غزل بنات بواجهة وردية", label="شاشة جانبية · تحضير مرئي",
         intro="ماكينة وردية وبنفسجية بشاشة اختيار جانبية وحجرة تحضير زجاجية، تمنح الزوار فرصة مشاهدة صناعة الحلوى قبل استلامها.",
         specs=[("الأبعاد المعلنة", "1500 × 680 × 2105 مم"), ("القدرة المعلنة", "800–2500 واط"), ("الجهد المتاح", "110 أو 220–240 فولت، حسب النسخة"), ("التحضير", "آلي داخل حجرة زجاجية")],
         highlights=["واجهة وردية", "تحضير آلي", "حجرة زجاجية"],
         uses=["المولات العائلية", "بهو دور السينما"],
         check="صفحة المورد تجمع أكثر من نسخة؛ يُثبت رمز المصنع النهائي ومقاس الشاشة وعدد خزانات السكر في العرض الفني للتجهيز المطلوب.",
         source="https://www.alibaba.com/product-detail/Chuanbo-Technology-Cotton-Candy-Floss-Machine_1600328158559.html",
         evidence="4.5/5 (22 product reviews), 6 sold; CB328/525/730 variants mixed; weight and capacity excluded."),
    dict(code="IGA-PS01", category="protein-shake-vending", asset="protein-haloo",
         name="ماكينة بروتين بشاشة 32 بوصة", label="8 خزانات · واجهة سوداء وذهبية",
         intro="ماكينة تحضير مخفوق البروتين بشاشة طولية كبيرة وخزانات مستقلة للمساحيق. تتيح دراسة تقديم وصفات متعددة داخل النادي مع تخصيص الجرعات وفق المكونات المستخدمة.",
         specs=[("العرض × العمق × الارتفاع", "850 × 850 × 1920 مم، للهيكل"), ("شاشة اللمس", "32 بوصة"), ("خزانات المسحوق", "8 خزانات × 2 لتر"), ("مخزن الأكواب", "مساران × 50 كوبًا، مقاس 16 أونصة"), ("القدرة المعلنة", "1500 واط"), ("مصدر المياه المعلن", "عبوة 5 جالونات"), ("الاتصال", "Wi-Fi / 4G / Ethernet، بحسب التجهيز")],
         highlights=["8 خزانات", "شاشة 32 بوصة", "100 كوب"],
         uses=["الأندية الرياضية", "استوديوهات اللياقة"],
         check="اختبر قابلية ذوبان مسحوقك ودقة الجرعة، وحدد مسببات الحساسية لكل وصفة. قياس الهيكل لا يشمل بالضرورة اللوحة العلوية؛ يؤكد الارتفاع الكلي قبل التركيب.",
         source="https://www.alibaba.com/product-detail/Haloo-Manufacturer-32-Inch-Touch-Screen_12000002768256.html",
         evidence="6 sold; no product reviews. Specific 50x2 cup specification preferred over generic 200-300 capacity field."),
    dict(code="IGA-PS02", category="protein-shake-vending", asset="protein-fl",
         name="ماكينة بروتين مدمجة", label="عرض 57 سم · شاشة 21.5 بوصة",
         intro="ماكينة سوداء بواجهة حمراء وبرتقالية، مصممة لمساحة أصغر قرب الاستقبال أو في ممر النادي. تجمع الشاشة ومنطقة استلام الكوب في واجهة أمامية مدمجة.",
         specs=[("العرض × العمق × الارتفاع", "570 × 590 × 1770 مم"), ("شاشة اللمس", "21.5 بوصة"), ("القدرة المعلنة", "1800 واط"), ("الجهد المعلن", "220–240 فولت"), ("الوزن المعلن", "200 كجم"), ("مرجع التجهيز", "FL-Miette")],
         highlights=["عرض 57 سم", "شاشة 21.5 بوصة", "1800 واط"],
         uses=["استقبال الأندية", "ممرات استوديوهات اللياقة"],
         check="يُحدد عدد المكونات وسعة الأكواب ونظام المياه في العرض. برنامج الشطف لا يغني عن التنظيف الدوري وفق تعليمات المصنع.",
         source="https://www.alibaba.com/product-detail/Protein-Shake-Dispenser-Vending-Machine-Protein_1601700501978.html",
         evidence="No product reviews or current sold count; supplier 4.5/5 (22). Selected as compact format, not a claimed bestseller."),
    dict(code="IGA-OJ01", category="orange-juice-vending", asset="juice-saier",
         name="ماكينة عصير برتقال 3000MAX", label="70 كوبًا · عصر أمام العميل",
         intro="ماكينة بواجهة بيضاء ورسوم برتقال، تعرض مسار الثمار والتحضير عبر نوافذ أمامية. خيار لدراسة بيع العصير الطازج في المواقع ذات الحركة اليومية المنتظمة.",
         specs=[("الأبعاد المعلنة", "1330 × 1080 × 2080 مم"), ("الوزن الصافي المعلن", "450 كجم"), ("سعة الأكواب المعلنة", "70 كوبًا"), ("زمن التحضير المعلن", "60–90 ثانية للكوب"), ("قطر البرتقال المناسب", "50–85 مم"), ("درجة الحفظ المعلنة", "5–10°م"), ("مرجع التجهيز", "3000MAX")],
         highlights=["70 كوبًا", "60–90 ثانية", "حفظ مبرد"],
         uses=["المجمعات التجارية", "الممرات الجامعية"],
         check="زمن الخدمة والعائد يتغيران مع الثمار وحجم الحصة. اختبر البرتقال المتاح محليًا، وحدد دورية إزالة القشور وتنظيف آلية العصر.",
         source="https://www.alibaba.com/product-detail/100-Pure-Commercial-Orange-Juicer-Automatic_1601299694664.html",
         evidence="5 sold; no product reviews. Conflicting warranty statements excluded."),
    dict(code="IGA-OJ02", category="orange-juice-vending", asset="juice-jw",
         name="ماكينة عصير برتقال بخزان عرض واسع", label="سلسلة JW-FC302 · 150 كوبًا",
         intro="خزان برتقال زجاجي واسع يوضح المخزون للعميل، مع شاشة اختيار وفتحة استلام أمامية. يناسب هذا التكوين دراسة مواقع تحتاج سعة تعبئة أكبر.",
         specs=[("العرض × العمق × الارتفاع", "1244 × 890 × 1950 مم"), ("سعة الأكواب المعلنة", "150 كوبًا"), ("سعة البرتقال المعلنة", "80 كجم"), ("قطر البرتقال المناسب", "55–95 مم"), ("القدرة المعلنة", "1100 واط"), ("الوزن المعلن", "450 كجم"), ("مرجع التجهيز", "JW-FC302")],
         highlights=["150 كوبًا", "80 كجم برتقال", "خزان عرض واسع"],
         uses=["مراكز الأعمال", "المواقع الجامعية"],
         check="وازن سعة البرتقال مع الطلب الفعلي لتقليل الهدر، وتحقق من مساحة الخدمة والتحميل وتصريف مياه التنظيف قبل تجهيز الموقع.",
         source="https://www.alibaba.com/product-detail/JW-Freshly-Squeezed-Orange-Juice-Vending_1600779719452.html",
         evidence="3 sold; no product reviews. Supplier 4.9/5 (48); specific 150-cup value preferred over generic 500 capacity."),
]

for model in MODELS:
    model["slug"] = model["code"].lower()
    model["images"] = [f"iga-{model['asset']}-{v}" for v in ("white", "setting-1", "setting-2")]

# 28 Nov 2026: 44 models picked by Abadi, with real model photos (see catalog_photos.py)
import json as _json
from pathlib import Path as _Path
from content import catalog_photos as _cp
_HERE = _Path(__file__).parent
_details = _json.load(open(_HERE / "picks_details.json"))["d"]
_photos = _json.load(open(_HERE / "picks_photos.json")) if (_HERE / "picks_photos.json").exists() else {}
_prices = _json.load(open(_HERE / "picks_prices.json"))
REDIRECTS = {}  # retired product slug -> current slug
for _m in _cp.build(_details, _photos, _prices):
    _m["slug"] = _m["code"].lower()
    _old = next((o for o in MODELS if _cp.MERGE.get(o["code"]) == _m["picker_id"]), None)
    if _old:  # same machine as an older page: one page with all photos, the picked specs and price
        _old["images"] = _old["images"][:1] + _m["images"] + _old["images"][1:]
        _old["specs"] = _m["specs"]
        _old["price"] = _m["price"]
        _old["image_note"] = "صور فعلية للموديل مع صور توضيحية بهوية IGA؛ اللون والتغليف والشعار حسب طلبك."
        _old["picker_id"] = _m["picker_id"]
        REDIRECTS[_m["slug"]] = _old["slug"]
        continue
    MODELS.append(_m)

IMAGE_NOTE = "صور توضيحية بهوية IGA، أُعدّت استنادًا إلى صور الموديل؛ مشاهد المواقع محاكاة للاستخدام."
SPEC_NOTE = "المواصفات مرجعية للتجهيز المعروض، وليست ضمانًا لأداء التشغيل. يُعتمد التكوين النهائي والأبعاد والكهرباء والدفع المحلي في العرض الفني قبل الطلب."
