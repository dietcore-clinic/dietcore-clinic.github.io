import os,json
WA="201064729530"
L={
'ar':dict(dir='rtl',font="'Noto Naskh Arabic','Noto Sans Arabic','Cairo',sans-serif",brand="دايت كور",sub="د. أميرة عبدالله | أخصائية تغذية علاجية للسمنة والنحافة",
 nav=[('index','الرئيسية'),('about','عن الدكتورة'),('conditions','الحالات'),('services','الخدمات'),('articles','المقالات'),('calculator','حاسبة الوزن'),('book','للحجز والاستفسار عبر الواتساب'),('contact','تواصل معنا')],
 other='English',bk=dict(t="حجز موعد واستمارة بيانات أولية",p="املئي البيانات الأساسية بس وهنتواصل معاكِ على واتساب لتأكيد الموعد. متكتبيش تفاصيل طبية أو تحاليل هنا.",f=["الاسم","السن","الدولة","واتساب (بكود الدولة)"],goal="الهدف",goals=["نزول وزن","زيادة وزن","السكر","الضغط","الأورام","غير ذلك"],time="الوقت المناسب",times=["صباحًا","ظهرًا","مساءً"],consent="أوافق إن بياناتي دي تتخزن عند عيادة دايت كور وتتستخدم للتواصل معايا وحجز موعد بس، وأقدر أطلب مسحها في أي وقت.",send="ابعتي الطلب",pend="[للمعاينة: الاستمارة هتتوصل بملف خاص عند الدكتورة. مفيش حاجة بتتبعت دلوقتي]"),cta='احجزي عبر واتساب',cta_m='السلام عليكم دكتورة أميرة، عايز/ة أحجز استشارة تغذية علاجية أونلاين.',
 foot="للتوعية العامة ولا يغني عن زيارة الطبيب. الخطة المناسبة لحالتكم تحددها الدكتورة في المتابعة.",
 h1="تغذية علاجية أونلاين للسمنة والنحافة والأمراض المزمنة",lead="خطة أكل مظبوطة على حالتك وتحاليلك وأدويتك، ومتابعة مع د. أميرة عبدالله من بيتك، لكل الدول العربية.",
 more='اعرفي أكتر',
 feat=[("السمنة","نزول وزن تدريجي وصحي بأكل بيتي من غير حرمان.","obesity"),("النحافة","زيادة وزن صحية بوجبات صغيرة غنية.","underweight"),("السكر","أكل منظم مع مواعيد الدوا.","diabetes"),("الضغط","تقليل الملح من غير ما الأكل يفقد طعمه.","hypertension"),("الأورام","دعم غذائي بالتنسيق مع الطبيب المعالج.","oncology")],
 how_t="إزاي بتتم المتابعة",how=[("١. كلميني على واتساب","ابعتي بياناتك وحالتك الصحية."),("٢. خطة مخصصة","أكل يناسب بلدك وميزانيتك وحالتك."),("٣. متابعة مستمرة","بتبعتي وجباتك ووزنك والدكتورة بتتابع وتعدل.")],
 about_t="عن الدكتورة",about=["د. أميرة عبدالله أخصائية تغذية علاجية للسمنة والنحافة، وبتقدم متابعة أونلاين للتغذية العلاجية في الأمراض المزمنة.","[سيتم إضافة المؤهلات والخبرات بعد تأكيدها من الدكتورة]"],
 cond_t="الحالات اللي بنتابعها",
 services_t="الخدمات",svc=[("استشارة تغذية علاجية أونلاين","جلسة أولى لتقييم الحالة وبناء الخطة."),("خطة أكل مخصصة","حسب المطبخ (مصري، خليجي، شامي، مغاربي) والميزانية."),("متابعة أسبوعية","مراجعة الوزن والوجبات وتعديل الخطة."),("تطبيق دايت كور","إرشادات ومتابعة وتذكيرات للمشتركين.")],
 note_price="الأسعار: [هتتحدد من الدكتورة]",
 art_t="المقالات",art_soon="المقالات بتتجهز من ملفات الدكتورة العلمية وتتراجع منها قبل النشر.",
 calc_t="حاسبة مؤشر كتلة الجسم",age='السن',wt='الوزن (كجم)',ht='الطول (سم)',go='احسبي',
 cats=("نحافة","وزن طبيعي","زيادة وزن","سمنة"),bmi="مؤشر كتلة الجسم",calc_note="للكبار فقط. الحدود حسب منظمة الصحة العالمية. النتيجة تقدير عام والدكتورة تحدد الهدف المناسب لك.",
 contact_t="تواصل معنا",contact_p="الحجز والاستفسار عبر واتساب:",
 g={"diabetes":("السكر",["نص الطبق خضار، وربعه بروتين، وربعه نشويات.","قلّلوا العصاير والحلويات والشاي بسكر كتير.","لو بتاخدوا أنسولين أو دوا، اسألوا دكتوركم عن مواعيد الأكل."]),
 "hypertension":("الضغط",["الملح أقل من معلقة شاي صغيرة في اليوم كله.","خدوا بالكم من الملح المخبّي: المخللات والجبنة القديمة والفسيخ والشيبسي.","متوقفوش دوا الضغط من نفسكم."]),
 "oncology":("الأورام",["تختلف احتياجات مريض الأورام الغذائية من حالة لأخرى، وتُحدَّد الخطة المناسبة بواسطة متخصص تغذية علاجية.","في التغذية الوريدية يتابع الأخصائي الحالة ويضبط البروتين، ولا يُغيَّر المحلول إلا بإشرافه.","الرايل أنبوب من الأنف إلى المعدة، ويحدد الأخصائي نوع الأكل وكميته وسرعته."]),
 "obesity":("السمنة",["النزول الآمن في الدايت بيحافظ على النتيجة النهائية.","نص الطبق خضار، وبدّلوا المقلي بالمشوي.","في حالة عدم نزول الوزن، يُنصح بالمتابعة مع د. أميرة عبدالله لمعرفة السبب ووضع الخطة المناسبة."]),
 "underweight":("النحافة",["لو الوزن نزل من غير سبب، روحوا للدكتور الأول.","كلوا ٥ أو ٦ وجبات صغيرة، ومتفوتوش وجبة.","زوّدوا زيت الزيتون والطحينة والمكسرات واللبن في أكلكم."])},
 gmsg=lambda t:f"السلام عليكم دكتورة أميرة، قرأت إرشادات {t} في موقع دايت كور وعايز/ة أشترك في المتابعة."),
'en':dict(dir='ltr',font="'Inter','Segoe UI',Arial,sans-serif",brand="Diet Core",sub="Dr. Amira Abdallah | Therapeutic Nutrition Specialist for Obesity and Underweight",
 nav=[('index','Home'),('about','About'),('conditions','Conditions'),('services','Services'),('articles','Articles'),('calculator','BMI Calculator'),('book','Booking & Inquiries via WhatsApp'),('contact','Contact')],
 other='العربية',bk=dict(t="Booking & Inquiries via WhatsApp",p="You can message us directly on WhatsApp using the button above, or leave your basic details and we will contact you on WhatsApp. Please do not write medical details or lab results here.",f=["Name","Age","Country","WhatsApp (with country code)"],goal="Goal",goals=["Weight loss","Weight gain","Diabetes","Hypertension","Oncology","Other"],time="Preferred time",times=["Morning","Afternoon","Evening"],consent="I agree that these details are stored by the Diet Core clinic and used only to contact me and arrange an appointment, and I can ask for them to be deleted at any time.",send="Send details",pend="[Preview: the form will connect to a private file owned by the doctor. Nothing is sent right now]"),cta='Booking & Inquiries via WhatsApp',cta_m='Hello Dr. Amira, I would like to enquire about an online therapeutic nutrition consultation.',
 foot="For general awareness only. It does not replace a doctor's visit. Your own plan is set by the doctor during follow-up.",
 h1="Online therapeutic nutrition for obesity, underweight and chronic disease",lead="A meal plan built around your condition, lab results and medication, with ongoing follow-up from Dr. Amira Abdallah. From home, for the whole Arab world.",
 more='Learn more',
 feat=[("Obesity","Gradual, healthy weight loss with home-style food and no starving.","obesity"),("Underweight","Healthy weight gain with small, nutrient-dense meals.","underweight"),("Diabetes","Organised eating timed with your medication.","diabetes"),("Hypertension","Less salt without losing flavour.","hypertension"),("Oncology","Nutrition support, coordinated with your treating doctor.","oncology")],
 how_t="How follow-up works",how=[("1. Message us on WhatsApp","Send your details and health history."),("2. A plan made for you","Food that fits your country, budget and condition."),("3. Ongoing follow-up","You send meals and weight, the doctor reviews and adjusts.")],
 about_t="About the doctor",about=["Dr. Amira Abdallah is a therapeutic nutrition specialist for obesity and underweight, offering online follow-up for nutrition in chronic disease.","[Qualifications and experience to be added once the doctor confirms them]"],
 cond_t="Conditions we follow",
 services_t="Services",svc=[("Online therapeutic nutrition consultation","A first session to assess your case and build the plan."),("Personalised meal plan","By cuisine (Egyptian, Gulf, Levantine, Maghrebi) and budget."),("Weekly follow-up","Weight and meal review, plan adjustments."),("Diet Core app","Guidance, tracking and reminders for subscribers.")],
 note_price="Prices: [to be set by the doctor]",
 art_t="Articles",art_soon="Articles are being prepared from the doctor's scientific files and reviewed by her before publishing.",
 calc_t="BMI calculator",age='Age',wt='Weight (kg)',ht='Height (cm)',go='Calculate',
 cats=("Underweight","Normal weight","Overweight","Obesity"),bmi="BMI",calc_note="Adults only. Cut-offs follow the WHO. This is a general estimate; the doctor sets the right target for you.",
 contact_t="Contact",contact_p="Booking and enquiries on WhatsApp:",
 g={"diabetes":("Diabetes",["Half the plate vegetables, a quarter protein, a quarter starch.","Cut down on juices, sweets and heavily sugared tea.","If you take insulin or medication, ask your doctor about meal timing."]),
 "hypertension":("Hypertension",["Keep salt under a small teaspoon for the whole day.","Watch hidden salt: pickles, aged cheese, salted fish and chips.","Do not stop blood pressure medication on your own."]),
 "oncology":("Oncology",["Nutrition needs differ from one cancer patient to another, and the right plan is set by a therapeutic nutrition specialist.","With intravenous nutrition, the specialist monitors the case and adjusts protein; the solution is changed only under their supervision.","A nasogastric tube runs from the nose to the stomach; the specialist decides the type, amount and speed of feeding."]),
 "obesity":("Obesity",["Safe weight loss helps you keep the final result.","Half the plate vegetables; swap fried for grilled.","If weight is not coming down, follow up with Dr. Amira Abdallah to find the cause and set the right plan."]),
 "underweight":("Underweight",["If weight dropped for no reason, see a doctor first.","Eat 5 or 6 small meals and do not skip any.","Add olive oil, tahini, nuts and milk to your food."])},
 gmsg=lambda t:f"Hello Dr. Amira, I read the {t} guidance on the Diet Core website and would like to subscribe to follow-up."),
}
import urllib.parse
from arts import A,SL
import ar_formal as F
L['ar'].update({k:v for k,v in vars(F).items() if k=='AR' for k,v in v.items()})
A['ar']=[x+(y[4],) for x,y in zip(F.ARTS,A['ar'])]
SL['ar']='المصادر'
def wa(m): return f"https://wa.me/{WA}?text="+urllib.parse.quote(m)
CSS="""
:root{--cream:#EBE2D0;--ink:#2F3D38;--gold:#C17D45;--blue:#8ABCD7;--green:#94B672;--paper:#FAF6EC}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);line-height:1.8;font-size:17px}
a{color:inherit;text-decoration:none}.w{max-width:1080px;margin:auto;padding:0 20px}
.top{background:var(--ink);color:#EBE2D0;font-size:14px;padding:6px 0}.top .w{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap}
header{background:#fff;border-bottom:1px solid #e6dcc7;position:sticky;top:0;z-index:5}
.hd{display:flex;align-items:center;gap:14px;padding:10px 20px;max-width:1080px;margin:auto;flex-wrap:wrap}
.hd img{width:54px;height:54px;object-fit:contain}.fl{width:70px;height:70px;object-fit:contain;display:block;margin:0 auto 10px}.br b{display:block;font-size:20px}.br small{font-size:12px;color:#6d7a73;display:block;line-height:1.3;max-width:260px}
nav{margin-inline-start:auto;display:flex;gap:4px;flex-wrap:wrap;align-items:center}nav a{padding:6px 10px;border-radius:8px;font-size:15px}nav a.on,nav a:hover{background:var(--cream)}
nav a.lang{border:1px solid var(--gold);color:var(--gold)}
.btn{display:inline-block;background:var(--green);color:#1d2b22;font-weight:700;padding:12px 24px;border-radius:30px}.btn.o{background:var(--gold);color:#fff}
.hero{background:linear-gradient(135deg,var(--cream),#dfeaf0);padding:64px 0}.hero .w{display:flex;gap:40px;align-items:center;flex-wrap:wrap}
.hero h1{font-size:38px;line-height:1.35;margin:0 0 14px}.hero p{font-size:19px;margin:0 0 24px}.hero .t{flex:1 1 420px}.hero img{width:260px;height:260px;margin:auto}.hero img.pt{width:300px;height:360px;object-fit:cover;object-position:50% 20%;border-radius:150px 150px 24px 24px;border:6px solid #fff;box-shadow:0 10px 30px #0002}.ab{display:flex;gap:30px;align-items:flex-start;flex-wrap:wrap}.ab img{width:280px;border-radius:18px;box-shadow:0 8px 24px #0002}.ab div{flex:1 1 320px}
section{padding:54px 0}h2{font-size:30px;margin:0 0 24px}.alt{background:#fff}
.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px}
.c{background:#fff;border:1px solid #e6dcc7;border-radius:16px;padding:22px;border-top:4px solid var(--gold)}.alt .c{background:var(--paper)}
.c:nth-child(2n){border-top-color:var(--blue)}.c:nth-child(3n){border-top-color:var(--green)}.c h3{margin:0 0 8px}
.n{width:40px;height:40px;border-radius:50%;background:var(--gold);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;margin-bottom:10px}
.page{background:linear-gradient(135deg,var(--cream),#dfeaf0);padding:40px 0}.page h1{margin:0;font-size:34px}
.cta{background:var(--ink);color:#EBE2D0;text-align:center;padding:44px 0}.cta h2{color:#fff}
footer{background:#222d29;color:#bfc9c3;padding:26px 0;font-size:14px;text-align:center}
.ph{background:repeating-linear-gradient(45deg,#fff3dc,#fff3dc 10px,#fbe8c4 10px,#fbe8c4 20px);border:1px dashed var(--gold);padding:16px;border-radius:12px}
input{padding:10px;border:1px solid #cfc4ad;border-radius:8px;font:inherit;width:100%}
.sc{display:flex;height:14px;border-radius:7px;overflow:hidden;margin:14px 0 4px;position:relative}.sc i{display:block}
ul{padding-inline-start:22px}
.wab{position:fixed;inset-inline-end:18px;bottom:18px;background:#25D366;color:#fff;border-radius:30px;padding:12px 18px;font-weight:700;box-shadow:0 4px 14px #0003;z-index:9}
"""
def page(lang,name,title,body,hero=False):
    t=L[lang];o='en' if lang=='ar' else 'ar'
    navh=''.join(f'<a href="{k}.html" class="{"on" if k==name else ""}">{v}</a>' for k,v in t['nav'])
    navh+=f'<a class="lang" href="../{o}/{name}.html">{t["other"]}</a>'
    cta=wa(t['cta_m'])
    return f'''<!doctype html><html lang="{lang}" dir="{t['dir']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | {t['brand']}</title>
<style>{CSS}body{{font-family:{t['font']}}}</style></head><body>
<div class="top"><div class="w"><span>WhatsApp: <span dir="ltr">+20 106 472 9530</span></span><span>{t['sub'].split('|')[0]}</span></div></div>
<header><div class="hd"><a href="index.html" style="display:flex;gap:12px;align-items:center"><img src="../logo-mark.png" alt=""><span class="br"><b>{t['brand']}</b><small>{t['sub']}</small></span></a><nav>{navh}</nav></div></header>
{body}
<section class="cta"><div class="w"><h2>{t['cta']}</h2><a class="btn" href="{cta}">WhatsApp</a></div></section>
<footer><div class="w"><img class="fl" src="../logo-mark.png" alt="">{t['foot']}<br>© Diet Core</div></footer><a class="wab" href="{cta}">WhatsApp</a></body></html>'''
def ph(lang,title): return f'<div class="page"><div class="w"><h1>{title}</h1></div></div>'
for lang in L:
    t=L[lang];os.makedirs(lang,exist_ok=True)
    cards=''.join(f'<a class="c" href="condition-{k}.html"><h3>{a}</h3><p>{b}</p><b style="color:var(--gold)">{t["more"]} ›</b></a>' for a,b,k in t['feat'])
    how=''.join(f'<div class="c"><div class="n">{i+1}</div><h3>{a.split(" ",1)[1]}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(t["how"]))
    home=f'''<div class="hero"><div class="w"><div class="t"><h1>{t['h1']}</h1><p>{t['lead']}</p><a class="btn" href="{wa(t['cta_m'])}">{t['cta']}</a></div><img class="pt" src="../portrait.jpg" alt=""></div></div>
<section><div class="w"><h2>{t['cond_t']}</h2><div class="g">{cards}</div></div></section>
<section class="alt"><div class="w"><h2>{t['how_t']}</h2><div class="g">{how}</div></div></section>'''
    open(f'{lang}/index.html','w').write(page(lang,'index',t['brand'],home))
    ab=''.join(f'<p class="{"ph" if x.startswith("[") else ""}">{x}</p>' for x in t['about'])
    open(f'{lang}/about.html','w').write(page(lang,'about',t['about_t'],ph(lang,t['about_t'])+f'<section><div class="w ab"><img src="../portrait.jpg" alt=""><div>{ab}</div></div></section>'))
    open(f'{lang}/conditions.html','w').write(page(lang,'conditions',t['cond_t'],ph(lang,t['cond_t'])+f'<section><div class="w"><div class="g">{cards}</div></div></section>'))
    for k,(n,items) in t['g'].items():
        li=''.join(f'<li>{x}</li>' for x in items)
        m=wa(t['gmsg'](n))
        open(f'{lang}/condition-{k}.html','w').write(page(lang,'conditions',n,ph(lang,n)+f'<section><div class="w"><div class="c"><ul>{li}</ul></div><p><a class="btn" href="{m}">{t["cta"]}</a></p></div></section>'))
    sv=''.join(f'<div class="c"><h3>{a}</h3><p>{b}</p></div>' for a,b in t['svc'])
    open(f'{lang}/services.html','w').write(page(lang,'services',t['services_t'],ph(lang,t['services_t'])+f'<section><div class="w"><div class="g">{sv}</div><p class="ph" style="margin-top:20px">{t["note_price"]}</p></div></section>'))
    cards=''.join(f'<a class="c" href="article-{k}.html"><h3>{ti}</h3><p>{intro[:110]}...</p><b style="color:var(--gold)">{t["more"]} ›</b></a>' for k,ti,intro,body,src in A[lang])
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
        sl=''.join(f'<li><a href="{u}" dir="ltr" style="color:var(--gold)">{n}</a></li>' for n,u in src)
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
    open(f'{lang}/book.html','w').write(page(lang,'book',b['t'],ph(lang,b['t'])+form))
open('index.html','w').write('<meta http-equiv="refresh" content="0;url=ar/index.html">')
