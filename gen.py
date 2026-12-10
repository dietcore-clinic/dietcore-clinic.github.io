import os,json
SITE="https://dietcore.netlify.app"
WA="201064729530"
L={
'ar':dict(dir='rtl',font="'Noto Naskh Arabic','Noto Sans Arabic','Cairo',sans-serif",brand="دايت كور",sub="د. أميرة عبدالله | أخصائي التغذية العلاجية للسمنة والنحافة",
 nav=[('index','الرئيسية'),('about','عن د. أميرة عبدالله'),('conditions','الحالات'),('services','الخدمات'),('articles','المقالات'),('book','للحجز والاستفسار عبر الواتساب'),('contact','تواصل معنا')],
 other='English',bk=dict(t="حجز موعد واستمارة بيانات أولية",p="املئي البيانات الأساسية بس وهنتواصل معاكِ على واتساب لتأكيد الموعد. متكتبيش تفاصيل طبية أو تحاليل هنا.",f=["الاسم","السن","الدولة","واتساب (بكود الدولة)"],goal="الهدف",goals=["نزول وزن","زيادة وزن","السكر","الضغط","الأورام","غير ذلك"],time="الوقت المناسب",times=["صباحًا","ظهرًا","مساءً"],consent="أوافق إن بياناتي دي تتخزن عند عيادة دايت كور وتتستخدم للتواصل معايا وحجز موعد بس، وأقدر أطلب مسحها في أي وقت.",send="ابعتي الطلب",pend="[للمعاينة: الاستمارة هتتوصل بملف خاص عند الدكتورة. مفيش حاجة بتتبعت دلوقتي]"),cta='احجزي عبر واتساب',cta_m='السلام عليكم دكتورة أميرة، عايز/ة أحجز استشارة تغذية علاجية أونلاين.',
 foot="للتوعية العامة ولا يغني عن زيارة الدكتور. الخطة المناسبة لحالتكم تحددها الأخصائي في المتابعة.",
 h1="تغذية علاجية أونلاين للسمنة والنحافة والأمراض المزمنة",lead="خطة أكل مظبوطة على حالتك وتحاليلك وأدويتك، ومتابعة مع د. أميرة عبدالله من بيتك، لكل الدول العربية.",
 more='اعرفي أكتر',
 feat=[("السمنة","نزول وزن تدريجي وصحي بأكل بيتي من غير حرمان.","obesity"),("النحافة","زيادة وزن صحية بوجبات صغيرة غنية.","underweight"),("السكر","أكل منظم مع مواعيد الدوا.","diabetes"),("الضغط","تقليل الملح من غير ما الأكل يفقد طعمه.","hypertension"),("الأورام","دعم غذائي بالتنسيق مع الطبيب المعالج.","oncology")],
 how_t="إزاي بتتم المتابعة",how=[("١. كلميني على واتساب","ابعتي بياناتك وحالتك الصحية."),("٢. خطة مخصصة","أكل يناسب بلدك وميزانيتك وحالتك."),("٣. متابعة مستمرة","بتبعتي وجباتك ووزنك والأخصائي بتتابع وتعدل.")],
 about_t="عن الأخصائي",about=["د. أميرة عبدالله أخصائي التغذية العلاجية للسمنة والنحافة، وبتقدم متابعة أونلاين للتغذية العلاجية في الأمراض المزمنة.","[سيتم إضافة المؤهلات والخبرات بعد تأكيدها من الدكتورة]"],
 cond_t="الحالات اللي بنتابعها",
 services_t="الخدمات",svc=[("استشارة تغذية علاجية أونلاين","جلسة أولى لتقييم الحالة وبناء الخطة."),("خطة أكل مخصصة","حسب المطبخ (مصري، خليجي، شامي، مغاربي) والميزانية."),("متابعة أسبوعية","مراجعة الوزن والوجبات وتعديل الخطة."),("تطبيق دايت كور","إرشادات ومتابعة وتذكيرات للمشتركين.")],
 note_price="",fee="قيمة الجلسة: ٤٠٠ جنيه مصري، ويتم الدفع عبر إنستاباي على الرقم 01064729530.",steps_t="خطوات المتابعة أونلاين",steps=["إرسال رسالة أولى على واتساب تتضمن الاسم والسن والموعد المناسب فقط.","تحديد موعد مكالمة فيديو أو هاتفية، وتُناقش فيها التفاصيل الطبية والتحاليل.","إرسال خطة غذائية مكتوبة ومفصلة بعد المكالمة.","متابعة دورية بالتعديلات."],
 art_t="المقالات",art_soon="المقالات بتتجهز من ملفات الدكتورة العلمية وتتراجع منها قبل النشر.",
 calc_t="حاسبة مؤشر كتلة الجسم",age='السن',wt='الوزن (كجم)',ht='الطول (سم)',go='احسبي',
 cats=("نحافة","وزن طبيعي","زيادة وزن","سمنة"),bmi="مؤشر كتلة الجسم",calc_note="للكبار فقط. الحدود حسب منظمة الصحة العالمية. النتيجة تقدير عام والأخصائي تحدد الهدف المناسب لك.",
 contact_t="تواصل معنا",contact_p="الحجز والاستفسار عبر واتساب:",
 g={"diabetes":("السكر",["نص الطبق خضار، وربعه بروتين، وربعه نشويات.","قلّلوا العصاير والحلويات والشاي بسكر كتير.","لو بتاخدوا أنسولين أو دوا، اسألوا دكتوركم عن مواعيد الأكل."]),
 "hypertension":("الضغط",["الملح أقل من معلقة شاي صغيرة في اليوم كله.","خدوا بالكم من الملح المخبّي: المخللات والجبنة القديمة والفسيخ والشيبسي.","متوقفوش دوا الضغط من نفسكم."]),
 "oncology":("الأورام",["تختلف احتياجات مريض الأورام الغذائية من حالة لأخرى، وتُحدَّد الخطة المناسبة بواسطة متخصص تغذية علاجية.","في التغذية الوريدية يتابع الأخصائي الحالة ويضبط البروتين، ولا يُغيَّر المحلول إلا بإشرافه.","الرايل أنبوب من الأنف إلى المعدة، ويحدد الأخصائي نوع الأكل وكميته وسرعته."]),
 "obesity":("السمنة",["النزول الآمن في الدايت بيحافظ على النتيجة النهائية.","نص الطبق خضار، وبدّلوا المقلي بالمشوي.","في حالة عدم نزول الوزن، يُنصح بالمتابعة مع د. أميرة عبدالله لمعرفة السبب ووضع الخطة المناسبة."]),
 "underweight":("النحافة",["لو الوزن نزل من غير سبب، روحوا للدكتور الأول.","كلوا ٥ أو ٦ وجبات صغيرة، ومتفوتوش وجبة.","زوّدوا زيت الزيتون والطحينة والمكسرات واللبن في أكلكم."])},
 gmsg=lambda t:f"السلام عليكم دكتورة أميرة، اطلعت على صفحة {t} في موقع دايت كور، وأرغب في الاستفسار عن المتابعة."),
'en':dict(dir='ltr',font="'Inter','Segoe UI',Arial,sans-serif",brand="Diet Core",sub="Dr. Amira Abdallah | Therapeutic Nutrition Specialist for Obesity and Underweight",
 nav=[('index','Home'),('about','About Dr. Amira Abdallah'),('conditions','Conditions'),('services','Services'),('articles','Articles'),('book','Booking & Inquiries via WhatsApp'),('contact','Contact')],
 other='العربية',bk=dict(t="Booking & Inquiries via WhatsApp",p="You can message us directly on WhatsApp using the button above, or leave your basic details and we will contact you on WhatsApp. Please do not write medical details or lab results here.",f=["Name","Age","Country","WhatsApp (with country code)"],goal="Goal",goals=["Weight loss","Weight gain","Diabetes","Hypertension","Oncology","Other"],time="Preferred time",times=["Morning","Afternoon","Evening"],consent="I agree that these details are stored by the Diet Core clinic and used only to contact me and arrange an appointment, and I can ask for them to be deleted at any time.",send="Send details",pend="[Preview: the form will connect to a private file owned by the doctor. Nothing is sent right now]"),cta='Booking & Inquiries via WhatsApp',cta_m='Hello Dr. Amira, I would like to enquire about an online therapeutic nutrition consultation.',
 foot="For general awareness only. It does not replace a consultation with a therapeutic nutrition specialist. Your own plan is set by the specialist during follow-up.",
 h1="Online therapeutic nutrition for obesity, underweight and chronic disease",lead="Online therapeutic nutrition consultation and follow-up with Dr. Amira Abdallah, for obesity, underweight and chronic disease. From home, across the Arab world.",
 more='Learn more',
 feat=[("Obesity","Gradual, healthy weight loss with home-style food and no starving.","obesity"),("Underweight","Healthy weight gain with small, nutrient-dense meals.","underweight"),("Diabetes","Organised eating timed with your medication.","diabetes"),("Hypertension","Less salt without losing flavour.","hypertension"),("Oncology","Nutrition support, coordinated with your doctor.","oncology")],
 how_t="How follow-up works",how=[("1. Message us on WhatsApp","Send your details and health history."),("2. Case review","Your case and results are reviewed, and the recommendations for your case are set with the specialist."),("3. Ongoing follow-up","You send meals and weight, the specialist reviews and adjusts.")],
 about_t="About the specialist",about=["Dr. Amira Abdallah is a therapeutic nutrition specialist for obesity and underweight, offering online follow-up for nutrition in chronic disease.","<b>Qualifications:</b> a diploma in clinical nutrition from Mansoura University and an MSc in Clinical Nutrition from the Military Medical Academy."],
 cond_t="Conditions we follow",cond_note="These are examples of the conditions followed; the full list is on the services page.",
 services_t="Services",svc=[("Online therapeutic nutrition consultation","A first session to assess your case with the specialist."),("Evidence-based nutrition guidance","Guidance for each condition, with its sources."),("Weekly follow-up","Weight and meal review with the specialist.")],svc_lead="I help you treat all conditions that need nutrition support",svc_more="such as",svc_how_t="How the service is delivered",svc_list=["Obesity and weight loss","Diabetes and insulin resistance","High blood pressure","Lipid and cholesterol disorders","Polycystic ovary syndrome (PCOS)","Thyroid disorders","Digestive problems","Vitamin and mineral deficiencies","Support for cancer patients and chemotherapy","Nutrition management in all health conditions"],
 note_price="",fee="Session fee: 400 EGP, paid via InstaPay to 01064729530.",steps_t="How online follow-up works",steps=["Send a first message on WhatsApp with your name, age and preferred time only.","A video or phone call appointment is set. Medical details and test results are discussed in the call.","After the call you receive a written, detailed nutrition plan.","Regular follow-up with adjustments."],
 art_t="Articles",art_soon="Articles are being prepared from the doctor's scientific files and reviewed by her before publishing.",
 calc_t="BMI calculator",age='Age',wt='Weight (kg)',ht='Height (cm)',go='Calculate',
 cats=("Underweight","Normal weight","Overweight","Obesity"),bmi="BMI",calc_note="Adults only. Cut-offs follow the WHO. This is a general estimate; the specialist sets the right target for you.",
 contact_t="Contact",desc="Online therapeutic nutrition consultation and follow-up with Dr. Amira Abdallah, for obesity, underweight and chronic disease, across the Arab world. Booking and inquiries via WhatsApp.",contact_p="Booking and enquiries on WhatsApp:",
 g={"diabetes":("Diabetes",["Half the plate vegetables, a quarter protein, a quarter starch.","Cut down on juices, sweets and heavily sugared tea.","If you take insulin or medication, ask your doctor about meal timing."]),
 "hypertension":("Hypertension",["Keep salt under a small teaspoon for the whole day.","Watch hidden salt: pickles, aged cheese, salted fish and chips.","Do not stop blood pressure medication on your own."]),
 "oncology":("Oncology",["Nutrition needs differ from one cancer patient to another, and the right plan is set by a therapeutic nutrition specialist.","With intravenous nutrition, the specialist monitors the case and adjusts protein; the solution is changed only under their supervision.","A nasogastric tube runs from the nose to the stomach; the specialist decides the type, amount and speed of feeding."]),
 "obesity":("Obesity",["Safe weight loss helps you keep the final result.","Half the plate vegetables; swap fried for grilled.","If weight is not coming down, follow up with Dr. Amira Abdallah to find the cause and set the right plan."]),
 "underweight":("Underweight",["If weight dropped for no reason, see a doctor first.","Eat 5 or 6 small meals and do not skip any.","Add olive oil, tahini, nuts and milk to your food."])},
 gmsg=lambda t:f"Hello Dr. Amira, I read the {t} page on the Diet Core website and would like to ask about follow-up."),
}

HOME={
'ar':dict(h1="التغذية العلاجية",h1s="أونلاين لجميع الدول العربية",it="استشارة ومتابعة أونلاين،<br>والتواصل عبر الواتساب",side="خبيرة في التغذية العلاجية",
 feats=[('ppl',"عن د. أميرة عبدالله","التعريف بالأخصائي وخبرتها."),('plus',"استفسار سريع","دعم سريع عبر الواتساب."),('cal',"الخدمات","الاستشارات والمتابعة."),('book',"المقالات","إرشادات غذائية موثقة بالمصادر.")],
 q1="الإجابة باختصار",a1="د. أميرة عبدالله أخصائي التغذية العلاجية للسمنة والنحافة، وتقدّم استشارة ومتابعة أونلاين لجميع الدول العربية.",
 q2="البيانات الأساسية",facts=[("الأخصائي:","د. أميرة عبدالله، أخصائي التغذية العلاجية."),("الخدمة:","استشارة ومتابعة أونلاين."),("اللغة:","العربية."),("للحجز والاستفسار:","عبر الواتساب على الرقم 01064729530."),("نوع الخدمة:","استشارة ومتابعة أونلاين، والتواصل عبر الواتساب.")],
 q3="الأسئلة الشائعة",faq=[("هل الاستشارة أونلاين؟","نعم، تتم المتابعة عن بُعد لجميع الدول العربية."),("كيف يمكن التواصل؟","عبر الواتساب على الرقم 01064729530، أو من خلال صفحة للحجز والاستفسار عبر الواتساب."),("هل تُرسل التفاصيل الطبية والتحاليل في الرسالة الأولى؟","تقتصر الرسالة الأولى على الاسم والسن والموعد المناسب، وتُناقش التفاصيل الطبية والتحاليل في المكالمة. ولا يجمع الموقع أي بيانات طبية."),("ما الحالات التي تتم متابعتها؟","السمنة وإنقاص الوزن، والسكري ومقاومة الأنسولين، وارتفاع ضغط الدم، واضطراب الدهون والكوليسترول، ومتلازمة تكيس المبايض، ومشاكل الغدة الدرقية، ومشاكل الجهاز الهضمي، ونقص الفيتامينات والمعادن، ودعم مرضى الأورام والعلاج الكيماوي، بالتنسيق مع الطبيب المعالج عند الحاجة.")],
 eye="خدماتنا الرئيسية",st="التغذية العلاجية أونلاين: استشارة ومتابعة لكل حالة",sp="تقدّم د. أميرة عبدالله متابعة غذائية متخصصة تراعي الحالة الصحية والتحاليل والأدوية والميزانية.",
 sl=["استشارة أولى لتقييم الحالة","تواصل مباشر مع الأخصائي عبر الواتساب","متابعة دورية للوزن والوجبات"],all="جميع الخدمات"),
'en':dict(h1="Therapeutic Nutrition",h1s="Online, across the Arab world",it="Online consultation and follow-up,<br>with contact on WhatsApp",side="Specialist in Therapeutic Nutrition",
 feats=[('ppl',"About Dr. Amira Abdallah","Her background and approach."),('plus',"Quick Inquiries","Fast support on WhatsApp."),('cal',"Services","Consultations and follow-up."),('book',"Articles","Nutrition guidance with cited sources.")],
 q1="The short answer",a1="Dr. Amira Abdallah is a therapeutic nutrition specialist for obesity and underweight. She offers online consultation and follow-up across the Arab world.",
 q2="Key details",facts=[("Specialist:","Dr. Amira Abdallah, therapeutic nutrition."),("Service:","Online consultation and follow-up."),("Language:","Arabic."),("Booking and inquiries:","via WhatsApp on 01064729530."),("Type of service:","Online consultation and follow-up, with contact on WhatsApp.")],
 q3="Frequently asked questions",faq=[("Is the consultation online?","Yes. Follow-up is remote and available across the Arab world."),("How can I get in touch?","On WhatsApp at 01064729530, or through the Booking & Inquiries via WhatsApp page."),("Should I share medical details and test results in the first message?","The first message is only your name, age and preferred time. Medical details and test results are discussed in the call. The website itself collects no medical data."),("Which conditions are followed?","Obesity and weight loss, diabetes and insulin resistance, high blood pressure, lipid and cholesterol disorders, polycystic ovary syndrome, thyroid disorders, digestive problems, vitamin and mineral deficiencies, and support for cancer patients and chemotherapy, coordinated with the treating physician when needed.")],
 eye="Our Main Services",st="Online therapeutic nutrition: consultation and follow-up for each case",sp="Dr. Amira Abdallah provides specialised nutrition follow-up that takes your health condition, lab results, medication and budget into account.",
 sl=["A first consultation to assess your case","Direct contact with the specialist on WhatsApp","Regular weight and meal review"],all="All Services")}
import urllib.parse
from conds import C,ORDER,LBL
from arts import A,SL
import ar_formal as F
L['ar'].update({k:v for k,v in vars(F).items() if k=='AR' for k,v in v.items()})
A['ar']=[x+(y[4],) for x,y in zip(F.ARTS,A['ar'])]
import arts_new as AN
A['ar']+=AN.ADD_AR
A['en']+=AN.ADD_EN
import arts_md as AMD
_MD=AMD.load()
for _l,_items in _MD.items():
    if _items: A[_l]=_items+A[_l]
SL['ar']='المصادر'
def wa(m): return f"https://wa.me/{WA}?text="+urllib.parse.quote(m)
CSS="""
:root{--cream:#EBE2D0;--ink:#2F3D38;--navy:#22332d;--gold:#C17D45;--blue:#8ABCD7;--green:#94B672;--dg:#5f8a3f;--paper:#fff;--soft:#f3f8fb}
*{box-sizing:border-box}body{margin:0;background:#fbf9f4;color:#55645d;line-height:1.85;font-size:17px;overflow-x:hidden}
a{color:inherit;text-decoration:none}.w{max-width:1140px;margin:auto;padding:0 22px}
h1,h2,h3{color:var(--navy);line-height:1.3}
.lg{background:#f2f6f3;font-size:13px;padding:4px 0}.lg .w{display:flex;justify-content:flex-end;gap:6px;align-items:center}.lg a{padding:2px 10px;border-radius:6px}.lg a.on{background:#dfe9e2;font-weight:700;color:var(--navy)}
.top{background:var(--ink);color:#f4efe3;font-size:14px;padding:11px 0}.top .w{display:flex;justify-content:space-between;gap:18px;flex-wrap:wrap;align-items:center}.top span{display:flex;gap:8px;align-items:center}.top svg{width:16px;height:16px;fill:#e9c9a8}.top .s{display:flex;gap:14px}
header{background:#fff;box-shadow:0 2px 12px #0001;position:sticky;top:0;z-index:20}
.hd{display:flex;align-items:center;gap:14px;padding:8px 22px;max-width:1140px;margin:auto}
.hd .lo{display:flex;gap:10px;align-items:center}.hd img{width:50px;height:50px;object-fit:contain}.fl{width:70px;height:70px;object-fit:contain;display:block;margin:0 auto 10px}.soc{display:flex;justify-content:center;align-items:center;gap:10px;margin:14px 0 6px}.sic{width:38px;height:38px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;background:rgba(255,255,255,.06);border:1px solid rgba(235,226,208,.3);color:#EBE2D0;transition:background .18s,color .18s,border-color .18s}.sic:hover{background:var(--gold);border-color:var(--gold);color:#fff}.sic:focus-visible{outline:2px solid var(--gold);outline-offset:3px}.sic svg{display:block}.br b{display:block;font-size:19px;color:var(--navy);line-height:1.2}.br small{font-size:11px;color:#6d7a73;display:block;line-height:1.3;max-width:150px}.br .nm{display:block;font-style:normal;font-size:12.5px;font-weight:600;color:#C17D45;line-height:1.3;margin-top:2px}
nav{display:flex;gap:2px;flex-wrap:wrap;align-items:center;margin-inline:auto}nav a{padding:6px 6px;font-weight:700;font-size:13.5px;white-space:nowrap;color:var(--navy);border-bottom:2px solid transparent}nav a.on,nav a:hover{color:var(--dg);border-bottom-color:var(--dg)}.mnav{display:none}.mnav .w{display:flex;gap:8px;overflow-x:auto;padding:8px 16px;scrollbar-width:none;-webkit-overflow-scrolling:touch}.mnav .w::-webkit-scrollbar{display:none}.mnav a{flex:0 0 auto;padding:8px 14px;font-weight:700;font-size:13.5px;white-space:nowrap;color:var(--navy);border:1px solid #e6dcc8;border-radius:999px;background:#fbf7ef}.mnav a.on{background:var(--navy);border-color:var(--navy);color:#fff}
.pill{display:inline-block;background:var(--navy);color:#fff;font-weight:700;padding:12px 26px;border-radius:40px;font-size:15px;box-shadow:0 6px 16px #22332d33}.pill:hover{background:var(--dg)}
.hd .pill{background:var(--gold);padding:10px 16px;font-size:13px;white-space:nowrap}
.btn{display:inline-block;background:var(--navy);color:#fff;font-weight:700;padding:13px 28px;border-radius:40px;box-shadow:0 6px 16px #22332d33}.btn.o{background:var(--gold)}
.hero{background:radial-gradient(ellipse 60% 80% at 85% 10%,rgba(138,188,215,.38),transparent 60%),radial-gradient(ellipse 50% 70% at 5% 100%,rgba(193,125,69,.16),transparent 60%),linear-gradient(180deg,#f4efe3 0%,#fbf9f4 100%);position:relative;overflow:hidden;min-height:470px;border-bottom:1px solid #eadfc9}.hero:before{content:'';position:absolute;inset:0;background-image:linear-gradient(rgba(47,61,56,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(47,61,56,.035) 1px,transparent 1px);background-size:44px 44px;-webkit-mask-image:linear-gradient(#000,transparent 90%);mask-image:linear-gradient(#000,transparent 90%);pointer-events:none}
.hero .w{display:grid;grid-template-columns:1.1fr .9fr;gap:30px;align-items:center;padding-top:50px;padding-bottom:40px}
.hero .t{position:relative;z-index:2}
.hero h1{font-size:54px;margin:0;color:var(--dg);font-family:var(--hf)}.hero h1 small{display:block;font-size:30px;color:var(--navy);font-family:var(--bf);margin-top:4px}
.hero h2.it{font-style:italic;font-size:28px;font-weight:600;margin:20px 0 14px;font-family:var(--hf)}
.hero p{font-size:17px;margin:0 0 24px}
.hero .side{text-align:center}.hero .side h3{font-size:32px;color:var(--dg);font-family:var(--hf);margin:0}
.hero .side img{display:block;margin:6px auto 0;height:330px;width:auto;opacity:.5;-webkit-mask-image:radial-gradient(ellipse 60% 70% at 50% 40%,#000 55%,transparent 100%);mask-image:radial-gradient(ellipse 60% 70% at 50% 40%,#000 55%,transparent 100%)}
.qa{padding:56px 0 24px}.qa .w{background:#fff;border:1px solid #eadfc9;border-radius:20px;padding:20px 40px 30px;box-shadow:0 12px 34px #22332d0f}.qa .w{max-width:900px}.qa h2{font-size:30px;margin:26px 0 10px;font-family:var(--bf)}.qa h3{font-size:19px;margin:20px 0 4px}.qa p{margin:0 0 10px}.qa li{margin:4px 0}
.feats{padding:34px 0 14px}.feats .g4{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}.ft{display:flex;gap:14px;align-items:flex-start;cursor:pointer}.ft:active{opacity:.75}.ft:focus-visible{outline:2px solid var(--gold);outline-offset:8px;border-radius:10px}.ft i{flex:0 0 52px;height:52px;border-radius:50%;background:#e2edf3;display:flex;align-items:center;justify-content:center}.ft i svg{width:24px;height:24px;fill:var(--dg)}.ft b{display:block;color:var(--navy);font-size:16px}.ft small{font-size:14px;line-height:1.5;display:block}
.split{padding:60px 0}.split .w{display:grid;grid-template-columns:.9fr 1.1fr;gap:50px;align-items:center}.split .ph2{border-radius:20px;background:linear-gradient(160deg,#dfeaf0,#EBE2D0);aspect-ratio:4/4.4;overflow:hidden;box-shadow:0 14px 34px #0002}.split .ph2 img{width:100%;height:100%;object-fit:cover;object-position:50% 15%}
.eye{color:var(--dg);font-weight:700;font-size:15px;margin-bottom:6px}.split h2{font-size:32px;margin:0 0 14px}
.chk{list-style:none;padding:0;margin:18px 0}.chk li{padding-inline-start:30px;position:relative;margin:8px 0}.chk li:before{content:"";position:absolute;inset-inline-start:0;top:.65em;width:16px;height:16px;border-radius:50%;background:var(--green) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M4 8.5l3 3 5-6' fill='none' stroke='%23fff' stroke-width='2'/%3E%3C/svg%3E")}
section{padding:54px 0}section h2{font-size:30px;margin:0 0 28px;font-family:var(--bf)}section h2:after{content:'';display:block;width:52px;height:3px;background:var(--gold);margin-top:10px;border-radius:2px}.alt{background:#f3eee2}
.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:22px}
.c{background:#fff;border-radius:16px;padding:26px;box-shadow:0 10px 30px #22332d12;border:1px solid #eadfc9;border-top:3px solid var(--gold)}.c h3{margin:0 0 8px;font-size:19px}.c p{margin:0 0 8px}
.n{width:42px;height:42px;border-radius:50%;background:var(--dg);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;margin-bottom:10px}
.page{background:radial-gradient(ellipse 50% 120% at 80% 0%,rgba(193,125,69,.28),transparent 60%),linear-gradient(135deg,#22332d,#33473f);padding:54px 0 50px;text-align:center;position:relative;border-bottom:3px solid var(--gold)}.page h1{margin:0;font-size:38px;font-family:var(--hf);color:#fff}.page h1:after{content:'';display:block;width:64px;height:3px;background:var(--gold);margin:16px auto 0;border-radius:2px}
.cta{background:radial-gradient(ellipse 50% 120% at 20% 0%,rgba(193,125,69,.3),transparent 60%),linear-gradient(135deg,#22332d,#3d5249);color:#EBE2D0;text-align:center;padding:48px 0}.cta h2{color:#fff;font-family:var(--bf)}.cta h2:after{display:none}.cta .pill{background:var(--gold)}
footer{background:#1d2824;color:#bfc9c3;padding:30px 0;font-size:14px;text-align:center}
.ph{background:repeating-linear-gradient(45deg,#fff3dc,#fff3dc 10px,#fbe8c4 10px,#fbe8c4 20px);border:1px dashed var(--gold);padding:16px;border-radius:12px}
input{padding:11px;border:1px solid #cdd8d2;border-radius:10px;font:inherit;width:100%}
.sc{display:flex;height:14px;border-radius:7px;overflow:hidden;margin:14px 0 4px;position:relative}.sc i{display:block}
ul{padding-inline-start:22px}.ab{display:flex;gap:30px;align-items:flex-start;flex-wrap:wrap}.ab img{width:280px;border-radius:18px;box-shadow:0 8px 24px #0002}.ab div{flex:1 1 320px}
.wab{position:fixed;inset-inline-end:18px;bottom:20px;width:54px;height:54px;background:#25D366;border-radius:50%;box-shadow:0 6px 16px #0003;z-index:30;display:flex;align-items:center;justify-content:center}.wab svg{width:30px;height:30px;fill:#fff}

@media(max-width:600px){.top{font-size:12.5px;padding:9px 0}.top .s{gap:10px;flex-wrap:wrap;justify-content:center}.top span[dir="ltr"]{white-space:nowrap}.hd{flex-wrap:wrap;padding:8px 14px;gap:10px}.hd .pill{flex:1 1 auto;text-align:center;font-size:12.5px;padding:10px 14px}.br small{max-width:190px}}@media(max-width:900px){.hero .w,.split .w{grid-template-columns:1fr}.feats .g4{grid-template-columns:1fr 1fr}nav{display:none}.mnav{display:block;background:#fff;border-bottom:1px solid #eadfc9;position:sticky;top:0;z-index:25;box-shadow:0 2px 8px #22332d0f}.hero h1{font-size:38px}.hero .side img{position:static;opacity:.9;height:300px;mask-image:none;-webkit-mask-image:none}.hd{justify-content:space-between}}
"""
ICON={'ph':'<svg viewBox="0 0 24 24"><path d="M6.6 10.8a15 15 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11 11 0 003.5.56 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.2.2 2.4.56 3.5a1 1 0 01-.25 1z"/></svg>',
'pin':'<svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 00-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 00-7-7zm0 9.5A2.5 2.5 0 1112 6.5a2.5 2.5 0 010 5z"/></svg>',
'ppl':'<svg viewBox="0 0 24 24"><path d="M16 11a3 3 0 100-6 3 3 0 000 6zM8 11a3 3 0 100-6 3 3 0 000 6zm0 2c-2.3 0-7 1.2-7 3.5V19h14v-2.5C15 14.2 10.3 13 8 13zm8 0c-.3 0-.6 0-1 .1 1.2.8 2 2 2 3.4V19h6v-2.5c0-2.3-4.700-3.500-7-3.500z"/></svg>',
'plus':'<svg viewBox="0 0 24 24"><path d="M19 3H5a2 2 0 00-2 2v14a2 2 0 002 2h14a2 2 0 002-2V5a2 2 0 00-2-2zm-2 10h-4v4h-2v-4H7v-2h4V7h2v4h4z"/></svg>',
'cal':'<svg viewBox="0 0 24 24"><path d="M7 2v2H5a2 2 0 00-2 2v14a2 2 0 002 2h14a2 2 0 002-2V6a2 2 0 00-2-2h-2V2h-2v2H9V2zm12 8v10H5V10z"/></svg>',
'book':'<svg viewBox="0 0 24 24"><path d="M4 4a2 2 0 012-2h13v18H6a2 2 0 00-2 2zm4 3v2h8V7z"/></svg>',
'wa':'<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 00-8.6 15L2 22l5.2-1.4A10 10 0 1012 2zm5.200 14.200c-.2.6-1.300 1.200-1.800 1.200-.5.1-1 .2-3.300-.7-2.800-1.200-4.500-4-4.700-4.200-.1-.2-1.100-1.500-1.100-2.800s.7-2 1-2.300c.2-.3.600-.3.800-.3h.6c.2 0 .4 0 .6.500l.8 2c.1.2.1.4 0 .6l-.4.600c-.2.200-.3.300-.1.600.2.300.8 1.300 1.700 2.100 1.100 1 2.100 1.300 2.400 1.500.3.100.4.100.6-.1l.8-1c.2-.3.400-.2.700-.1l1.900.9c.3.100.5.200.6.300.1.200.1.800-.1 1.400z"/></svg>'}
SOCIALS=('<div class="soc">'+'<a class="sic" href="https://www.facebook.com/share/1CDuKBshPW/" aria-label="Facebook" title="Facebook"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path fill="currentColor" d="M13.6 21v-7.4h2.5l.4-2.9h-2.9V8.9c0-.84.23-1.41 1.44-1.41h1.55V4.9c-.27-.04-1.19-.11-2.26-.11-2.24 0-3.77 1.36-3.77 3.87v2.05H8v2.9h2.55V21h3.05z"/></svg></a>'+'<a class="sic" href="https://www.instagram.com/dr.amiraabdallah" aria-label="Instagram" title="Instagram"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><rect x="3.2" y="3.2" width="17.6" height="17.6" rx="5" fill="none" stroke="currentColor" stroke-width="1.7"/><circle cx="12" cy="12" r="4.1" fill="none" stroke="currentColor" stroke-width="1.7"/><circle cx="17.1" cy="6.9" r="1.15" fill="currentColor"/></svg></a>'+'<a class="sic" href="https://www.tiktok.com/@dr.amiraabdallah88" aria-label="TikTok" title="TikTok"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path fill="currentColor" d="M16.7 3h-2.9v12.1c0 1.5-.85 2.5-2.25 2.5a2.2 2.2 0 0 1-2.25-2.2c0-1.4 1.1-2.35 2.7-2.1V10.4c-3-.28-5.2 1.8-5.2 4.9 0 2.7 2 4.7 4.75 4.7 2.8 0 5.05-2.1 5.05-5.3v-5.1c1 .8 2.2 1.25 3.4 1.3V8.2c-1.85-.25-3.2-1.7-3.3-3.6V3z"/></svg></a>'+'</div>')
PC='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
FONTS={'ar':PC+'<link href="https://fonts.googleapis.com/css2?family=Noto+Naskh+Arabic:wght@400;600;700&family=Noto+Sans+Arabic:wght@400;600;700&display=swap" rel="stylesheet">',
 'en':PC+'<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Playfair+Display:ital,wght@0,600;0,700;1,600&display=swap" rel="stylesheet">'}
FV={'ar':"--hf:'Noto Naskh Arabic',serif;--bf:'Noto Sans Arabic','Noto Naskh Arabic',sans-serif",'en':"--hf:'Playfair Display',Georgia,serif;--bf:'DM Sans','Segoe UI',Arial,sans-serif"}
TXT={'ar':dict(ph="واتساب",pin="استشارات أونلاين لجميع الدول العربية",art="المقالات"),'en':dict(ph="WhatsApp",pin="Online consultations for all Arab countries",art="Articles")}
DOC={'ar':'د. أميرة عبدالله','en':'Dr. Amira Abdallah'}
def page(lang,name,title,body,hero=False):
    t=L[lang];o='en' if lang=='ar' else 'ar'
    navh=''.join(f'<a href="{k}.html" class="{"on" if k==name else ""}">{v}</a>' for k,v in t['nav'] if k!='book')
    cta=wa(t['cta_m']);x=TXT[lang]
    langs=f'<a class="{"on" if lang=="ar" else ""}" href="../ar/{name}.html">العربية</a>/<a class="{"on" if lang=="en" else ""}" href="../en/{name}.html">English</a>'
    bk=dict(t['nav'])['book']
    return f"""<!doctype html><html lang="{lang}" dir="{t['dir']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{title} | {t['brand']}</title><meta name="description" content="{t['desc']}"><meta property="og:type" content="website"><meta property="og:site_name" content="{t['brand']}"><meta property="og:title" content="{title} | {t['brand']}"><meta property="og:description" content="{t['desc']}"><meta property="og:image" content="{SITE}/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{'ar_EG' if lang=='ar' else 'en_US'}"><meta name="twitter:card" content="summary_large_image">{FONTS[lang]}
<style>:root{{{FV[lang]}}}{CSS}body{{font-family:var(--bf)}}</style></head><body>
<div class="lg"><div class="w">{langs}</div></div>
<div class="top"><div class="w"><div class="s"><span>{ICON['ph']}<span dir="ltr">+20 106 472 9530</span></span><span>{ICON['pin']}{x['pin']}</span></div><span>{t['sub'].split('|')[0]}</span></div></div>
<header><div class="hd"><a class="lo" href="index.html"><img src="../logo-mark.png" alt="" decoding="async"><span class="br"><b>{t['brand']}</b><small>{t['sub'].split('|')[1].strip() if '|' in t['sub'] else ''}</small><i class="nm">{DOC[lang]}</i></span></a><nav>{navh}</nav><a class="pill" href="book.html">{bk}</a></div></header>
<div class="mnav"><div class="w">{navh}</div></div><script>(function(){{var r=document.querySelector('.mnav .w'),a=document.querySelector('.mnav a.on');if(!r||!a)return;var rr=r.getBoundingClientRect();if(!rr.width)return;var ar=a.getBoundingClientRect();r.scrollLeft+=(ar.left-rr.left)-(rr.width-ar.width)/2;}})();</script>
{body}
<section class="cta"><div class="w"><h2>{t['cta']}</h2><a class="pill" href="{cta}">WhatsApp</a></div></section>
<footer><div class="w"><img class="fl" src="../logo-mark.png" alt="" loading="lazy" decoding="async">{t['foot']}<br>{SOCIALS}© Diet Core</div></footer><a class="wab" href="{cta}" aria-label="WhatsApp">{ICON['wa']}</a></body></html>"""
def ph(lang,title): return f'<div class="page"><div class="w"><h1>{title}</h1></div></div>'
for lang in L:
    t=L[lang];os.makedirs(lang,exist_ok=True)
    cards=''.join(f'<a class="c" href="condition-{k}.html"><h3>{C[k][lang][0]}</h3><p>{C[k][lang][1]}</p><b style="color:var(--gold)">{t["more"]} ›</b></a>' for k in ORDER)
    how=''.join(f'<div class="c"><div class="n">{i+1}</div><h3>{a.split(" ",1)[1]}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(t["how"]))
    HP=HOME[lang]
    FEH={'ppl':'about.html','plus':None,'cal':'services.html','book':'articles.html'}
    fe=''.join(f'<a class="ft" href="{wa(t["cta_m"]) if FEH[i] is None else FEH[i]}"><i>{ICON[i]}</i><div><b>{a}</b><small>{b}</small></div></a>' for i,a,b in HP['feats'])
    facts=''.join(f'<li><b>{a}</b> {b}</li>' for a,b in HP['facts'])
    faq=''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in HP['faq'])
    sl=''.join(f'<li>{x}</li>' for x in HP['sl'])
    homesched='<a class="btn o" href="schedule.html" style="margin-inline-start:10px">المواعيد المتاحة</a>' if lang=='ar' else ''
    home=f'''<div class="hero"><div class="w"><div class="t"><h1>{HP['h1']}<small>{HP['h1s']}</small></h1><h2 class="it">{HP['it']}</h2><p>{t['lead']}</p><a class="pill" href="{wa(t['cta_m'])}">{dict(t['nav'])['book']}</a>{homesched}</div><div class="side"><h3>{HP['side']}</h3><img src="../portrait.jpg" alt="" fetchpriority="high" decoding="async"></div></div></div>
<div class="qa"><div class="w"><h2>{HP['q1']}</h2><p>{HP['a1']}</p><h2>{HP['q2']}</h2><ul>{facts}</ul><h2>{HP['q3']}</h2>{faq}</div></div>
<div class="feats"><div class="w g4">{fe}</div></div>
<div class="split"><div class="w"><div class="ph2"><img src="../portrait.jpg" alt="" loading="lazy" decoding="async"></div><div><div class="eye">{HP['eye']}</div><h2>{HP['st']}</h2><p>{HP['sp']}</p><ul class="chk">{sl}</ul><a class="pill" href="services.html">{HP['all']}</a></div></div></div>
<section><div class="w"><h2>{t['cond_t']}</h2><div class="g">{cards}</div></div></section>
<section class="alt"><div class="w"><h2>{t['how_t']}</h2><div class="g">{how}</div></div></section>'''
    open(f'{lang}/index.html','w').write(page(lang,'index',(t['sub'].split('|')[1].strip() if '|' in t['sub'] else t['brand']),home))
    ab=''.join(f'<p>{x}</p>' for x in t['about'] if not x.startswith('['))
    open(f'{lang}/about.html','w').write(page(lang,'about',t['about_t'],ph(lang,t['about_t'])+f'<section><div class="w ab"><img src="../portrait.jpg" alt="" loading="lazy" decoding="async"><div>{ab}</div></div></section>'))
    open(f'{lang}/conditions.html','w').write(page(lang,'conditions',t['cond_t'],ph(lang,t['cond_t'])+f'<section><div class="w"><p>{t["cond_note"]}</p><div class="g">{cards}</div></div></section>'))
    for k in ORDER:
        n,_,dfn,imp=C[k][lang];lb=LBL[lang]
        sl=''.join(f'<li><a href="{u}" dir="ltr" style="color:var(--gold)">{x}</a></li>' for x,u in C[k]['src'])
        m=wa(t['gmsg'](n))
        open(f'{lang}/condition-{k}.html','w').write(page(lang,'conditions',n,ph(lang,n)+f'<section><div class="w" style="max-width:820px"><h2>{lb["d"]}</h2><p style="font-size:18px">{dfn}</p><h2>{lb["i"]}</h2><p style="font-size:18px">{imp}</p><p><a class="btn" href="{m}">{t["cta"]}</a></p><h3>{lb["s"]}</h3><ul style="font-size:14px">{sl}</ul><p class="ph" style="font-size:14px">{lb["n"]}</p></div></section>'))
    sv=''.join(f'<div class="c"><h3>{a}</h3><p>{b}</p></div>' for a,b in t['svc'])
    svl=''.join(f'<li>{x}</li>' for x in t['svc_list'])
    svblock=f'<section><div class="w"><div class="c" style="max-width:860px"><h2 style="margin-top:0">{t["svc_lead"]}</h2><p>{t["svc_more"]}</p><ul class="chk" style="columns:2;column-gap:40px">{svl}</ul><p style="font-weight:700;color:var(--navy);margin-bottom:0">{t["fee"]}</p></div></div></section>'
    open(f'{lang}/services.html','w').write(page(lang,'services',t['services_t'],ph(lang,t['services_t'])+svblock+f'<section class="alt"><div class="w"><h2>{t["svc_how_t"]}</h2><div class="g">{sv}</div></div></section>'))
    def _trim(s,n=110):
        s=s[:n]
        i=s.rfind(' ')
        if i>40: s=s[:i]
        return s.rstrip('،,.;: ')+'...'
    cards=''.join(f'<a class="c" href="article-{k}.html"><h3>{ti}</h3><p>{_trim(intro)}</p><b style="color:var(--gold)">{t["more"]} ›</b></a>' for k,ti,intro,body,src in A[lang])
    open(f'{lang}/articles.html','w').write(page(lang,'articles',t['art_t'],ph(lang,t['art_t'])+f'<section><div class="w"><div class="g">{cards}</div></div></section>'))
    for k,ti,intro,body,src in A[lang]:
        out=''
        inl=False
        for kind,x in body:
            if kind!='li' and inl: out+='</ul>';inl=False
            if kind=='li':
                if not inl: out+='<ul>';inl=True
                out+=f'<li>{x}</li>'
            elif kind=='h': out+=f'<h3>{x}</h3>'
            elif kind=='w': out+=f'<p class="ph"><b>{x}</b></p>'
            else: out+=f'<p>{x}</p>'
        if inl: out+='</ul>'
        sl=''.join((f'<li><a href="{u}" dir="ltr" style="color:var(--gold)">{n}</a></li>' if u else f'<li dir="auto">{n}</li>') for n,u in src)
        open(f'{lang}/article-{k}.html','w').write(page(lang,'articles',ti,ph(lang,ti)+f'<section><div class="w" style="max-width:780px"><p style="font-size:19px">{intro}</p>{out}<p><a class="btn" href="{wa(t["cta_m"])}">{t["cta"]}</a></p><h3>{SL[lang]}</h3><ul style="font-size:14px">{sl}</ul></div></section>'))
    c=t['cats']
    calc=f'''<section><div class="w" style="max-width:560px"><div class="c"><p><label>{t['age']}<input id="a" type="number"></label></p><p><label>{t['wt']}<input id="w" type="number"></label></p><p><label>{t['ht']}<input id="h" type="number"></label></p>
<p><button class="btn" onclick="calc()" style="border:0;cursor:pointer;font:inherit;font-weight:700">{t['go']}</button></p><div id="o"></div><small>{t['calc_note']}</small></div></div></section>
<script>const C={json.dumps(c,ensure_ascii=False)},B="{t['bmi']}";function calc(){{const w=+document.getElementById('w').value,h=+document.getElementById('h').value/100;if(!w||!h)return;const b=w/(h*h),i=b<18.5?0:b<25?1:b<30?2:3,p=Math.min(100,Math.max(0,(b-15)/25*100));
document.getElementById('o').innerHTML='<h3>'+B+': '+b.toFixed(1)+' ('+C[i]+')</h3><div class="sc" style="direction:ltr"><i style="width:14%;background:#8ABCD7"></i><i style="width:26%;background:#94B672"></i><i style="width:20%;background:#e3b866"></i><i style="width:40%;background:#C17D45"></i></div><div style="direction:ltr;position:relative;height:16px"><span style="position:absolute;left:'+p+'%;transform:translateX(-50%)">▲</span></div>'}}</script>'''
    open(f'{lang}/calculator.html','w').write(page(lang,'calculator',t['calc_t'],ph(lang,t['calc_t'])+calc))
    open(f'{lang}/contact.html','w').write(page(lang,'contact',t['contact_t'],ph(lang,t['contact_t'])+f'<section><div class="w"><p>{t["contact_p"]}</p><p style="font-size:26px" dir="ltr">+20 106 472 9530</p><a class="btn" href="{wa(t["cta_m"])}">{t["cta"]}</a></div></section>'))
FORM="https://docs.google.com/forms/d/e/1FAIpQLSfeYdC6UUN1IRO4I92NnvpxtKBoDL9UiRysbPk1kZYZ3cXhAw/formResponse"
GL=["خفض الوزن / Weight loss","زيادة الوزن / Weight gain","السكري / Diabetes","ضغط الدم / Hypertension","الأورام / Oncology","أخرى / Other"]
TL=["صباحًا / Morning","ظهرًا / Afternoon","مساءً / Evening"]
CONSENT0="أوافق إن بياناتي دي تتخزن عند عيادة دايت كور وتتستخدم للتواصل معايا وحجز موعد بس، وأقدر أطلب مسحها في أي وقت. / I agree that these details are stored by the Diet Core clinic and used only to contact me and arrange an appointment, and I can ask for them to be deleted at any time."
CONSENT="أوافق على حفظ بياناتي لدى عيادة دايت كور واستخدامها فقط للتواصل معي وتنسيق موعد، ولي الحق في طلب حذفها في أي وقت. / I agree that these details are stored by the Diet Core clinic and used only to contact me and arrange an appointment, and I can ask for them to be deleted at any time."
ENT=[766171609,1159694445,224238679,1917032623]
for lang in L:
    t=L[lang];b=t['bk']
    fl=''.join(f'<p><label>{x}<input name="entry.{ENT[i]}" required></label></p>' for i,x in enumerate(b['f']))
    sel=lambda a,o,ent,vals:f'<p><label>{a}<select name="entry.{ent}" style="width:100%;padding:10px">'+''.join(f'<option value="{v}">{x}</option>' for x,v in zip(o,vals))+'</select></label></p>'
    ok={'ar':'وصلنا طلبك. هنتواصل معاكِ على واتساب.','en':'Request received. We will contact you on WhatsApp.'}[lang]
    form=f'''<section><div class="w" style="max-width:600px"><p><a class="btn" href="{wa(t["cta_m"])}">{t["cta"]}</a></p><p>{b["p"]}</p><form id="bf" class="c">{fl}{sel(b["goal"],b["goals"],983519207,GL)}{sel(b["time"],b["times"],1673912231,TL)}<p><label style="display:flex;gap:10px;align-items:flex-start"><input type="checkbox" required name="entry.330172545" value="{CONSENT}" style="width:auto;margin-top:8px"><span>{b["consent"]}</span></label></p><p><button class="btn" style="border:0;font:inherit;font-weight:700;cursor:pointer" type="submit">{b["send"]}</button></p><p id="ok" style="display:none;font-weight:700"></p></form></div></section>
<script>document.getElementById('bf').addEventListener('submit',e=>{{e.preventDefault();const f=e.target;fetch("{FORM}",{{method:'POST',mode:'no-cors',body:new URLSearchParams(new FormData(f))}}).then(()=>{{f.reset();const o=document.getElementById('ok');o.textContent="{ok}";o.style.display='block'}})}})</script>'''
    msg={'ar':"للحجز والاستفسار، يُرجى التواصل مباشرة عبر الواتساب بالضغط على الزر أعلاه. تقتصر الرسالة الأولى على الاسم والسن والموعد المناسب، وتُناقش التفاصيل الطبية والتحاليل في المكالمة. ولا يجمع الموقع أي بيانات طبية.",'en':"For booking and inquiries, please message us directly on WhatsApp using the button above. The first message is only your name, age and preferred time. Medical details and test results are discussed in the call. The website itself collects no medical data."}[lang]
    st=''.join(f'<li>{x}</li>' for x in t['steps'])
    schedlink=''
    schedcard='<div class="c" style="margin:22px 0;border-top:3px solid #5f8a3f"><h2 style="margin-top:0;font-size:21px">المواعيد المتاحة</h2><p style="margin:0 0 12px">اختاروا الموعد المناسب لكم من صفحة المواعيد المتاحة، وأرسلوا طلب الحجز في خطوة واحدة.</p><p style="margin:0"><a class="btn" href="schedule.html">عرض المواعيد المتاحة</a></p></div>' if lang=='ar' else ''
    form=f'<section><div class="w" style="max-width:640px"><p style="font-size:19px">{msg}</p>{schedcard}<p><a class="btn" href="{wa(t["cta_m"])}">{t["cta"]}</a></p><p dir="ltr" style="font-size:24px">+20 106 472 9530</p>{schedlink}<div class="c" style="margin-top:26px"><h2 style="margin-top:0;font-size:22px">{t["steps_t"]}</h2><ol style="padding-inline-start:22px">{st}</ol><p style="font-weight:700;color:var(--navy);margin-bottom:0">{t["fee"]}</p></div></div></section>'
    open(f'{lang}/book.html','w').write(page(lang,'book',b['t'],ph(lang,b['t'])+form))
open('index.html','w').write((S/'index.html').read_text(encoding='utf-8'))
