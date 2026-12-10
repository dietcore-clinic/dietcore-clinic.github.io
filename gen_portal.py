import json,os,shutil
src=open('gen.py').read().split('\nfor lang in L:')[0]
exec(src)
ENDPOINT=os.environ.get('PORTAL_ENDPOINT','')   # empty = test mode (stores in browser only, fake data)
TEST = not ENDPOINT
T={
'ar':dict(t="بوابة المشتركين",lead="تُستخدم هذه البوابة بعد الاشتراك في المتابعة. أدخلوا بياناتكم هنا لتصل إلى الدكتورة أميرة عبدالله وحدها.",
 banner="وضع تجريبي: بيانات وهمية فقط، ولا يُرسل شيء إلى أي جهة.",
 s1="١. بيانات الاشتراك",name="الاسم",wa="رقم الواتساب (بكود الدولة)",country="الدولة",code="رمز الاشتراك (تزوّدكم به الدكتورة بعد تأكيد الاشتراك)",
 s2="٢. البيانات الصحية",consent="أوافق صراحةً على جمع بياناتي الصحية واستخدامها لإعداد خطتي الغذائية فقط، ولا يطّلع عليها غير الدكتورة أميرة عبدالله، ويمكنني طلب نسخة منها أو حذفها في أي وقت عبر الواتساب.",
 send="إرسال البيانات",ok="تم الاستلام. ستتواصل معكم الدكتورة عبر الواتساب.",need="يُرجى تعبئة الاسم والواتساب ورمز الاشتراك وتأكيد الموافقة.",opt="الأسئلة الصحية اختيارية، ويكفي ما ترونه مناسبًا.",
 sec=[('بيانات أساسية',[('age','العمر','n'),('sex','النوع',['أنثى','ذكر']),('job','المهنة','t')]),
 ('سبب المتابعة والهدف',[('goal','سبب المتابعة والهدف','a')]),
 ('التاريخ المرضي',[('hist','الأمراض الحالية والعمليات الجراحية','a'),('meds','الأدوية والمكملات','a'),('allg','الحساسية وعدم التحمل الغذائي','a'),('fam','التاريخ العائلي','a')]),
 ('القياسات والتحاليل',[('h','الطول (سم)','n'),('w','الوزن (كجم)','n'),('waist','محيط الوسط (سم)','n'),('labs','نتائج تحاليل حديثة (كتابةً)','a')]),
 ('النظام الغذائي ونمط الحياة',[('r24','ما تناولتموه خلال 24 ساعة الماضية','a'),('act','النشاط البدني والنوم','t'),('bud','الميزانية وعادات الطهي والقيود الغذائية','a')])]),
'en':dict(t="Subscriber portal",lead="This portal is for people who have subscribed to follow-up. Enter your details here and they reach Dr. Amira Abdallah only.",
 banner="TEST MODE: fake data only. Nothing is sent anywhere.",
 s1="1. Subscription details",name="Name",wa="WhatsApp number (with country code)",country="Country",code="Subscription code (given by the doctor after your subscription is confirmed)",
 s2="2. Health details",consent="I explicitly consent to the collection of my health data and its use only to prepare my nutrition plan. Only Dr. Amira Abdallah can read it, and I can ask for a copy or deletion at any time on WhatsApp.",
 send="Submit details",ok="Received. The doctor will contact you on WhatsApp.",need="Please fill in your name, WhatsApp, subscription code and confirm consent.",opt="Health questions are optional. Share what you are comfortable with.",
 sec=[('Basics',[('age','Age','n'),('sex','Sex',['Female','Male']),('job','Occupation','t')]),
 ('Reason for follow-up and goal',[('goal','Reason for follow-up and goal','a')]),
 ('Medical history',[('hist','Current conditions and surgeries','a'),('meds','Medications and supplements','a'),('allg','Allergies and intolerances','a'),('fam','Family history','a')]),
 ('Measurements and labs',[('h','Height (cm)','n'),('w','Weight (kg)','n'),('waist','Waist (cm)','n'),('labs','Recent lab results (typed)','a')]),
 ('Diet and lifestyle',[('r24','What you ate in the last 24 hours','a'),('act','Physical activity and sleep','t'),('bud','Budget, cooking habits and food restrictions','a')])]),
}
CSS2='''<style>.tb{background:#8a2c2c;color:#fff;text-align:center;padding:10px;font-weight:700}.f label{display:block;margin:12px 0 4px;font-weight:600}.f input,.f textarea,.f select{width:100%;padding:10px;border:1px solid #cfc3a8;border-radius:10px;font:inherit;background:#fff}.f textarea{min-height:70px}.bx{max-width:720px;margin:0 auto}.f h3{margin:24px 0 4px;color:var(--navy)}.f .ck{display:flex;gap:10px;align-items:flex-start;margin-top:20px}.f .ck input{width:auto;margin-top:8px}#ms{font-weight:700;margin-top:14px}</style>'''
def field(k,l,ty):
    if isinstance(ty,list): return f'<label>{l}</label><select name="{k}">'+''.join(f'<option>{o}</option>' for o in ty)+'</select>'
    if ty=='a': return f'<label>{l}</label><textarea name="{k}"></textarea>'
    return f'<label>{l}</label><input name="{k}" type="{"number" if ty=="n" else "text"}">'
for lang in ('ar','en'):
    t=T[lang];os.makedirs(lang,exist_ok=True)
    secs=''.join(f'<h3>{h}</h3>'+''.join(field(*f) for f in fs) for h,fs in t['sec'])
    form=f'''<p style="font-size:18px">{t['lead']}</p><form id="pf" class="c f"><h3 style="margin-top:0">{t['s1']}</h3>
<label>{t['name']}</label><input name="name" value="{'مريضة تجريبية' if TEST and lang=='ar' else ('Test Patient' if TEST else '')}"><label>{t['wa']}</label><input name="wa" dir="ltr" value="{'+20 100 000 0000' if TEST else ''}"><label>{t['country']}</label><input name="country">
<label>{t['code']}</label><input name="code" dir="ltr" value="{'TEST-0000' if TEST else ''}"><h3>{t['s2']}</h3><p style="font-size:14px">{t['opt']}</p>{secs}
<label class="ck"><input type="checkbox" id="cs"><span>{t['consent']}</span></label><p><button class="btn" type="submit" style="border:0;font:inherit;font-weight:700;cursor:pointer;margin-top:14px">{t['send']}</button></p><p id="ms"></p></form>
<script>const EP="{ENDPOINT}";document.getElementById('pf').addEventListener('submit',e=>{{e.preventDefault();const f=e.target,m=document.getElementById('ms');if(!f.name.value||!f.wa.value||!f.code.value||!document.getElementById('cs').checked){{m.textContent="{t['need']}";return}}
const d=Object.fromEntries(new FormData(f));d.ts=new Date().toISOString();d.lang="{lang}";
if(!EP){{const a=JSON.parse(localStorage.getItem('dc_test')||'[]');a.push(d);localStorage.setItem('dc_test',JSON.stringify(a));m.textContent="{t['ok']} (test)";m.style.color='#2e7d32';f.reset();return}}
fetch(EP,{{method:'POST',mode:'no-cors',body:JSON.stringify(d)}}).then(()=>{{m.textContent="{t['ok']}";m.style.color='#2e7d32';f.reset()}}).catch(()=>{{m.textContent="Error"}})}})</script>'''
    banner=f'<div class="tb">{t["banner"]}</div>' if TEST else ''
    open(f'{lang}/portal.html','w').write(page(lang,'portal',t['t'],banner+CSS2+ph(lang,t['t'])+f'<section><div class="w bx">{form}</div></section>'))
