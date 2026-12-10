# order of cards
ORDER=["obesity","diabetes","oncology","nutrition-support","hypertension","underweight"]
W="https://www.who.int/news-room/fact-sheets/detail/"
C={
'obesity':dict(
 ar=("السمنة","مرض مزمن يتميّز بزيادة الدهون في الجسم، ويقع مؤشر كتلة الجسم لدى البالغين عند 30 فأكثر ضمن فئة السمنة.",
  "السمنة مرض مزمن تتداخل في نشأته عوامل بيئية واجتماعية وبيولوجية وسلوكية. وتتميّز بزيادة الدهون في الجسم. ويُستخدم مؤشر كتلة الجسم، وهو الوزن بالكيلوغرام مقسومًا على مربع الطول بالمتر، أداةَ فرز؛ فإذا بلغ 30 فأكثر لدى البالغين وقع ضمن فئة السمنة، ويقع المؤشر بين 25 و29.9 ضمن فئة زيادة الوزن. ولا يكفي المؤشر وحده لتحديد الحالة الصحية لشخص بعينه، بل يُنظر إليه مع عوامل أخرى بتقييم من مقدّم الرعاية الصحية.",
  "تزيد السمنة احتمال الإصابة بالسكري من النوع الثاني وأمراض القلب والكبد والكلى وبعض أنواع السرطان. لذلك لا يقتصر علاجها على تحسين المظهر، بل يهدف إلى حماية الصحة ومنع هذه المضاعفات. ويأتي النظام الغذائي المصمَّم وفق حالة كل شخص في مقدمة هذا العلاج، بإشراف أخصائي."),
 en=("Obesity","A chronic disease involving excess body fat. In adults, a body mass index of 30 or more falls in the obesity category.",
  "Obesity is a chronic disease shaped by a mix of environmental, social, biological and behavioural factors. It involves excess body fat. Body mass index (weight in kilograms divided by height in metres squared) is a screening measure: in adults, a BMI of 30 or more falls in the obesity category and 25 to 29.9 in the overweight category. BMI alone does not establish an individual's health status. It is considered with other factors, in an assessment by a health care provider.",
  "Obesity raises the chance of type 2 diabetes, heart, liver and kidney disease and some cancers. Its treatment therefore aims to protect health and prevent these complications, not only to change appearance. A diet designed around each person's condition is at the front of that treatment, supervised by a specialist."),
 src=[("WHO: Obesity and overweight",W+"obesity-and-overweight"),("CDC: Adult BMI categories","https://www.cdc.gov/bmi/adult-calculator/bmi-categories.html"),("Rubino et al., Lancet Diabetes Endocrinol 2025: Definition and diagnostic criteria of clinical obesity","https://pmc.ncbi.nlm.nih.gov/articles/PMC11870235/")]),
'diabetes':dict(
 ar=("السكري من النوع الأول والثاني","مرض مزمن يرتفع فيه سكر الدم بسبب نقص الإنسولين أو ضعف استجابة الجسم له.",
  "السكري مرض مزمن يرتفع فيه سكر الدم بسبب خلل في هرمون الإنسولين، إما لأن البنكرياس لا ينتج منه ما يكفي، أو لأن الجسم لا يستجيب له كما ينبغي. في النوع الأول يكون إنتاج الإنسولين ناقصًا بشدة، ويحتاج المصابون إلى جرعات منه كل يوم. وفي النوع الثاني يضعف تأثير الإنسولين في الجسم، فيرتفع السكر إن لم تُعالج الحالة.",
  "لا يكفي الدواء وحده في علاج السكري، فالعلاج يقوم على الغذاء المنظَّم والنشاط البدني والدواء معًا. ويساعد تنظيم الوجبات على إبقاء مستوى السكر ثابتًا ومنتظمًا، ويحدّ مع الوقت من تلف الأعصاب والأوعية الدموية والعينين والكلى. وتُضبط الخطة بالتنسيق مع الدكتور."),
 en=("Type 1 and Type 2 Diabetes","A chronic disease in which blood sugar rises because of too little insulin or a weak response to it.",
  "Diabetes is a chronic disease in which blood sugar rises because of a problem with the hormone insulin: either the pancreas makes too little of it, or the body does not respond to it as it should. In type 1, insulin production is severely lacking, so people need insulin every day. In type 2, insulin works less well in the body, and sugar climbs if the condition is not treated.",
  "Medication alone is not enough in diabetes. Treatment rests on organised eating, physical activity and medication together. Planned meals help keep blood sugar steady and regular, and over time they limit damage to the nerves, blood vessels, eyes and kidneys. The plan is set in coordination with the doctor."),
 src=[("WHO: Diabetes",W+"diabetes"),("ADA: Diabetes Food Hub","https://diabetesfoodhub.org/")]),
'oncology':dict(
 ar=("مرضى الأورام والعلاج الكيميائي","أمراض تبدأ بنمو غير طبيعي لخلايا الجسم، وقد تمتد إلى أنسجة وأعضاء أخرى.",
  "الأورام أمراض تبدأ حين تنمو خلايا في الجسم نموًا غير طبيعي يتجاوز حدودها المعتادة. وقد تمتد هذه الخلايا إلى الأنسجة المجاورة، أو تنتقل إلى أعضاء أخرى في الجسم.",
  "قد يؤثر المرض وعلاجه، ومنه العلاج الكيميائي، في الشهية والتذوق والهضم، فيتراجع الوزن وتضعف الحالة الغذائية. وتساعد التغذية العلاجية المناسبة على الحفاظ على الوزن، ومواصلة العلاج بأقل قدر من التعديلات، وتحسين جودة الحياة، وتخفيف المضاعفات. وتُحدَّد بالتنسيق مع الدكتور."),
 en=("Cancer Patients, Including Those on Chemotherapy","Diseases that begin with abnormal growth of body cells, which can spread to other tissues and organs.",
  "Cancer is a group of diseases that begin when cells in the body grow abnormally and beyond their usual limits. These cells can spread into nearby tissue or travel to other organs.",
  "The disease and its treatment, chemotherapy included, can affect appetite, taste and digestion, so weight drops and nutritional status weakens. Suitable therapeutic nutrition helps keep weight steady, stay on treatment with fewer changes, improve quality of life and ease complications. It is set in coordination with the doctor."),
 src=[("WHO: Cancer",W+"cancer"),("NCI: Nutrition in Cancer Care (PDQ)","https://www.cancer.gov/about-cancer/treatment/side-effects/appetite-loss/nutrition-hp-pdq")]),
'nutrition-support':dict(
 ar=("مرضى التغذية المعوية والتغذية الوريدية","إيصال الغذاء عبر أنبوب إلى المعدة أو الأمعاء، أو عبر الوريد إلى الدم مباشرة.",
  "التغذية المعوية هي إيصال غذاء سائل كامل العناصر مباشرة إلى المعدة أو الأمعاء عبر أنبوب. أما التغذية الوريدية فهي إعطاء محلول مغذٍّ معقَّم عبر الوريد إلى الدم مباشرة، وتُستخدم حين يتعذّر الاعتماد على الجهاز الهضمي.",
  "يُلجأ إلى هاتين الطريقتين عندما لا تكفي الوجبات عن طريق الفم لتلبية احتياجات الجسم. ولأن نوع التغذية وكميتها وطريقة إعطائها ترتبط بسلامة المريض، تلزم متابعة دقيقة من أخصائي، بالتنسيق مع الفريق الطبي."),
 en=("Patients on Enteral or Parenteral Nutrition","Delivering nutrition through a tube into the stomach or intestine, or through a vein into the blood.",
  "Enteral nutrition means giving a complete liquid feed straight into the stomach or small intestine through a tube. Parenteral nutrition means giving a sterile nutrient solution through a vein into the blood, and it is used when the digestive system cannot be relied on.",
  "These routes are used when eating by mouth cannot meet the body's needs. Because the type, amount and way of giving the feed affect the patient's safety, close follow-up by a specialist is needed, in coordination with the medical team."),
 src=[("ASPEN: Nutrition Support, Enteral and Parenteral Nutrition","https://nutritioncare.org/about/what-we-do/nutrition-support/")]),
'hypertension':dict(
 ar=("ارتفاع ضغط الدم","بقاء ضغط الدم عند 140/90 ملم زئبق أو أكثر، وقد يمر دون أعراض.",
  "ارتفاع ضغط الدم حالة يبقى فيها الضغط داخل الأوعية الدموية عند 140/90 ملم زئبق أو أكثر. وقد لا تظهر أي أعراض، ولا يُكتشف إلا بقياس الضغط.",
  "إذا تُرك دون علاج فقد يضر بالكلى والقلب ويسبب السكتة الدماغية. ويساعد الغذاء الصحي قليل الملح على خفض الضغط، وقد يحتاج بعض المرضى إلى الدواء أيضًا. والالتزام بالنظام الغذائي المناسب إلى جانب العلاج يحدّ من مضاعفات ارتفاع الضغط."),
 en=("Hypertension","Blood pressure that stays at 140/90 mmHg or higher, often without symptoms.",
  "Hypertension is a condition in which the pressure inside the blood vessels stays at 140/90 mmHg or higher. There may be no symptoms, and it is found only by measuring blood pressure.",
  "Left untreated, it can harm the kidneys and heart and cause stroke. A healthy, low-salt diet helps lower pressure, and some patients also need medication. Sticking to the right diet alongside treatment limits the complications of high blood pressure."),
 src=[("WHO: Hypertension",W+"hypertension"),("NHLBI: DASH Eating Plan","https://www.nhlbi.nih.gov/health/dash-eating-plan")]),
'underweight':dict(
 ar=("النحافة","مؤشر كتلة الجسم الأقل من 18.5 يقع ضمن فئة نقص الوزن، وقد يرتبط بسوء التغذية.",
  "يقع مؤشر كتلة الجسم الأقل من 18.5 لدى البالغين ضمن فئة نقص الوزن. وهذا المؤشر أداة فرز لا تشخّص حالة بعينها، وقد يرتبط نقص الوزن بسوء التغذية، أي أن الغذاء لا يمدّ الجسم بما يحتاجه من العناصر الغذائية. ويُنظر إلى المؤشر مع عوامل أخرى بتقييم من مقدّم الرعاية الصحية.",
  "قد ينتج نقص الوزن عن قلة الغذاء أو عن حالة مرضية، ولذلك تبدأ المتابعة بمعرفة السبب. ثم تساعد التغذية العلاجية على زيادة الوزن زيادة صحية وتلبية احتياجات الجسم، بإشراف أخصائي."),
 en=("Underweight","A body mass index below 18.5 falls in the underweight category and can be linked to malnutrition.",
  "In adults, a body mass index below 18.5 falls in the underweight category. BMI is a screening measure, not a diagnosis. Low weight can be linked to malnutrition, where the diet does not give the body the nutrients it needs. BMI is considered with other factors, in an assessment by a health care provider.",
  "Low weight can come from eating too little or from a medical condition, so follow-up starts by finding the cause. Therapeutic nutrition then supports healthy weight gain and meets the body's needs, under a specialist's supervision."),
 src=[("NHS: Malnutrition","https://www.nhs.uk/conditions/malnutrition/"),("NHS: BMI calculator","https://www.nhs.uk/live-well/healthy-weight/bmi-calculator/"),("WHO: Malnutrition",W+"malnutrition"),("CDC: Adult BMI categories","https://www.cdc.gov/bmi/adult-calculator/bmi-categories.html")]),
}
LBL={'ar':dict(d="التعريف",i="أهمية التغذية العلاجية",s="المصادر",n="معلومات عامة للتوعية، ولا تغني عن استشارة أخصائي التغذية العلاجية، ولا تُعدّ نصيحة طبية لحالة فردية."),
 'en':dict(d="Definition",i="Why therapeutic nutrition matters",s="Sources",n="General information for awareness only. It does not replace a consultation with a therapeutic nutrition specialist and is not individual medical advice.")}
