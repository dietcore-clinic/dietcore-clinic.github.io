import json
src=open('gen.py').read().split('\nfor lang in L:')[0]
exec(src)
T={
'ar':dict(banner='وضع تجريبي: بيانات وهمية فقط. لا دفع حقيقي ولا بيانات مرضى حقيقية.',
 bt='حجز موعد متابعة',b1='١. اختيار الموعد',b2='٢. البيانات الأساسية (بدون أي بيانات طبية)',name='الاسم',email='البريد الإلكتروني',phone='رقم الواتساب',
 pay='٣. الدفع (تجريبي)',paynote='لا يتم خصم أي مبلغ. في النسخة الحقيقية تظهر صفحة الدفع الآمنة للبوابة، ولا تصل بيانات البطاقة إلى هذا الموقع.',
 price='سعر الجلسة (مثال): 500 جنيه',card='رقم بطاقة تجريبي',paybtn='إتمام الدفع التجريبي',nopay='اختاري موعدًا وأكملي البيانات أولًا',
 ct='تم تأكيد الحجز (تجريبي)',cmsg='بعد نجاح الدفع يصل المريض إيميل بهذه البيانات، ويُسجَّل الموعد في تقويم الدكتورة مع تذكير.',
 date='الموعد',meet='رابط المكالمة (مثال)',cal='تسجيل في تقويم الدكتورة مع تذكير قبل الجلسة بساعة: تم (محاكاة)',mail='إيميل التأكيد: لا يحتوي على أي بيانات صحية',
 alink='ابدأ تقييم التغذية',aexp='الرابط شخصي، يُستخدم مرة واحدة، وينتهي بعد 7 أيام.',
 at='تقييم التغذية',cons_h='الموافقة على جمع البيانات الصحية',
 cons='نجمع هذه البيانات لإعداد خطتك الغذائية فقط. لا يطّلع عليها غير الدكتورة أميرة عبدالله، وتُحفظ في مخزن محمي، وتُحذف بعد المدة التي تحددها سياسة الاحتفاظ (مقترح: سنتان بعد آخر زيارة). الإجابة على أي سؤال اختيارية، ويمكنك طلب نسخة أو حذف بياناتك في أي وقت عبر الواتساب.',
 consck='أوافق صراحةً على جمع بياناتي الصحية ومعالجتها للغرض المذكور',cont='متابعة',submit='إرسال التقييم',saved='تم الإرسال. أُرسل إشعار للدكتورة دون أي إجابات. (تجريبي)',
 dt='لوحة الدكتورة (بيانات وهمية)',dnote='يظهر هنا الإشعار فقط في الإيميل/الواتساب: «تقييم جديد من الاسم الأول، الجلسة بتاريخ ...». أما الإجابات فتُقرأ داخل المخزن المحمي بتسجيل دخول.',
 sec=[('بيانات أساسية',[('age','العمر','n'),('sex','النوع',['أنثى','ذكر']),('job','المهنة','t')]),
 ('سبب الزيارة والأهداف',[('goal','سبب الزيارة والهدف','a')]),
 ('التاريخ المرضي',[('hist','الأمراض الحالية والعمليات الجراحية','a'),('meds','الأدوية والمكملات','a'),('allg','الحساسية وعدم التحمل الغذائي','a'),('fam','التاريخ العائلي','a'),('preg','حمل أو رضاعة (إن وجد)','t')]),
 ('القياسات والتحاليل',[('h','الطول (سم)','n'),('w','الوزن (كجم)','n'),('waist','محيط الوسط (سم)','n'),('labs','نتائج تحاليل حديثة (اكتبيها كنص)','a')]),
 ('الجهاز الهضمي',[('app','الشهية','t'),('gi','أعراض هضمية (انتفاخ، حموضة، إمساك...)','a')]),
 ('النظام الغذائي',[('r24','ما تناولته خلال 24 ساعة الماضية','a'),('fluid','السوائل والكافيين','t')]),
 ('نمط الحياة',[('act','النشاط البدني','t'),('sleep','النوم','t'),('smoke','التدخين / الكحول','t'),('bud','الميزانية وعادات الطهي والقيود الغذائية','a')])],
 nas='يُجرى التقييم الغذائي داخل الجلسة نفسها.',m1='بطاقة (تجريبي)',m2='إنستاباي (تحويل يدوي)',m3='فودافون كاش (تحويل يدوي)',vcn='حوِّلي المبلغ إلى رقم فودافون كاش: 01000000000 (مثال)',ipa='حوِّلي المبلغ إلى عنوان إنستاباي: drname@instapay (مثال)',ref='اكتبي رمز الحجز في خانة الملاحظات عند التحويل:',rcp='ارفعي صورة إيصال التحويل (تجريبي، لا يُحفظ الملف)',sent='تم الدفع، أرسِل الإيصال',pend='بانتظار تأكيد الدكتورة للتحويل. بعد التأكيد يصلك إيميل التأكيد ورابط المكالمة.',pt='بانتظار التأكيد (تجريبي)',confb='تأكيد استلام التحويل',conf2='تم تأكيد الاستلام (محاكاة): أُرسل إيميل التأكيد مع رابط المكالمة.',
 days=['السبت','الأحد','الإثنين','الثلاثاء','الأربعاء']),
'en':dict(banner='TEST MODE: fake data only. No real payment and no real patient data.',
 bt='Book a follow-up appointment',b1='1. Choose a time',b2='2. Basic details (no medical data)',name='Name',email='Email',phone='WhatsApp number',
 pay='3. Payment (test)',paynote='Nothing is charged. In the live version the gateway\'s secure payment page opens, and card details never reach this site.',
 price='Session price (example): EGP 500',card='Test card number',paybtn='Complete test payment',nopay='Pick a time and fill in your details first',
 ct='Booking confirmed (test)',cmsg='After a successful payment the patient receives an email with these details, and the appointment is added to the doctor\'s calendar with a reminder.',
 date='Appointment',meet='Video call link (example)',cal='Added to the doctor\'s calendar with a reminder 1 hour before: done (simulated)',mail='Confirmation email: contains no health information',
 alink='Start the nutrition assessment',aexp='This personal link works once and expires after 7 days.',
 at='Nutrition assessment',cons_h='Consent to collect health data',
 cons='We collect this information only to prepare your meal plan. Only Dr. Amira Abdallah can read it. It is kept in a protected store and deleted after the retention period (proposal: 2 years after your last visit). Every question is optional, and you can ask for a copy or deletion at any time through WhatsApp.',
 consck='I explicitly consent to the collection and use of my health data for the purpose above',cont='Continue',submit='Submit assessment',saved='Submitted. The doctor was notified without any answers. (test)',
 dt='Doctor view (fake data)',dnote='Only this notice goes by email/WhatsApp: "New assessment from FIRST NAME, session on ...". The answers are read inside the protected store after login.',
 sec=[('Basics',[('age','Age','n'),('sex','Sex',['Female','Male']),('job','Occupation','t')]),
 ('Reason for visit and goals',[('goal','Reason for visit and goal','a')]),
 ('Medical history',[('hist','Current conditions and surgeries','a'),('meds','Medications and supplements','a'),('allg','Allergies and intolerances','a'),('fam','Family history','a'),('preg','Pregnancy or breastfeeding (if applicable)','t')]),
 ('Measurements and labs',[('h','Height (cm)','n'),('w','Weight (kg)','n'),('waist','Waist (cm)','n'),('labs','Recent lab results (type them in)','a')]),
 ('Digestion',[('app','Appetite','t'),('gi','Digestive symptoms (bloating, reflux, constipation...)','a')]),
 ('Diet',[('r24','What you ate in the last 24 hours','a'),('fluid','Fluids and caffeine','t')]),
 ('Lifestyle',[('act','Physical activity','t'),('sleep','Sleep','t'),('smoke','Smoking / alcohol','t'),('bud','Budget, cooking habits and food restrictions','a')])],
 nas='The nutrition assessment is done during the session itself.',m1='Card (test)',m2='InstaPay (manual transfer)',m3='Vodafone Cash (manual transfer)',vcn='Transfer the amount to the Vodafone Cash number: 01000000000 (example)',ipa='Transfer the amount to the InstaPay address: drname@instapay (example)',ref='Put your booking code in the transfer note:',rcp='Upload a photo of the transfer receipt (test: the file is not stored)',sent='I paid, send receipt',pend='Waiting for the doctor to confirm the transfer. After confirmation you receive the confirmation email and the call link.',pt='Waiting for confirmation (test)',confb='Confirm transfer received',conf2='Receipt confirmed (simulated): confirmation email with the call link sent.',
 days=['Sat','Sun','Mon','Tue','Wed'])}
CSS2='''<style>.tb{background:#8a2c2c;color:#fff;text-align:center;padding:10px;font-weight:700}.sl{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 16px}.sl button{padding:9px 14px;border:1px solid #c9b995;background:#fff;border-radius:10px;font:inherit;cursor:pointer}.sl button.on{background:#2F3D38;color:#fff;border-color:#2F3D38}
.f label{display:block;margin:12px 0 4px;font-weight:600}.f input,.f textarea,.f select{width:100%;padding:10px;border:1px solid #cfc3a8;border-radius:10px;font:inherit;background:#fff}.f textarea{min-height:70px}.bx{max-width:720px;margin:0 auto}.ok{color:#2e7d32;font-weight:700}table.d{width:100%;border-collapse:collapse;background:#fff}table.d td,table.d th{border:1px solid #e3d9c2;padding:9px;text-align:start}</style>'''
def wrap(lang,name,title,inner):
    t=T[lang]
    return page(lang,name,title,f'<div class="tb">{t["banner"]}</div>'+CSS2+ph(lang,title)+f'<section><div class="w bx">{inner}</div></section>')
def field(k,l,ty,pre='f_'):
    if isinstance(ty,list): return f'<label>{l}</label><select name="{k}">'+''.join(f'<option>{o}</option>' for o in ty)+'</select>'
    if ty=='a': return f'<label>{l}</label><textarea name="{k}"></textarea>'
    return f'<label>{l}</label><input name="{k}" type="{"number" if ty=="n" else "text"}">'
for lang in ('ar','en'):
    t=T[lang]
    slots=''.join(f'<button type="button" data-s="{d} {h}">{d} {h}</button>' for d in t['days'][:3] for h in ('10:00','12:30','17:00'))
    book=f'''<div class="c f"><h3>{t['b1']}</h3><div class="sl" id="sl">{slots}</div><h3>{t['b2']}</h3><label>{t['name']}</label><input id="n" value="{'مريضة تجريبية' if lang=='ar' else 'Test Patient'}"><label>{t['email']}</label><input id="e" value="test.patient@example.test"><label>{t['phone']}</label><input id="p" value="01000000000"><h3 style="margin-top:22px">{t['pay']}</h3><p>{t['price']}</p><label style="display:flex;gap:8px;align-items:center"><input type="radio" name="pm" value="card" checked style="width:auto"> {t['m1']}</label><label style="display:flex;gap:8px;align-items:center"><input type="radio" name="pm" value="ip" style="width:auto"> {t['m2']}</label><label style="display:flex;gap:8px;align-items:center"><input type="radio" name="pm" value="vc" style="width:auto"> {t['m3']}</label><div id="pc"><label>{t['card']}</label><input value="4111 1111 1111 1111" dir="ltr"><p class="ph">{t['paynote']}</p></div><div id="pi" style="display:none"><p id="pa1"><b>{t['ipa']}</b></p><p id="pa2" style="display:none"><b>{t['vcn']}</b></p><p>{t['ref']} <b id="rf" dir="ltr"></b></p><label>{t['rcp']}</label><input type="file" id="rc" accept="image/*,.pdf"></div><p id="msg" style="color:#8a2c2c"></p><button class="btn" id="go" type="button">{t['paybtn']}</button></div>
<script>let S='';document.querySelectorAll('#sl button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('#sl button').forEach(x=>x.classList.remove('on'));b.classList.add('on');S=b.dataset.s}});
document.getElementById('go').onclick=()=>{{const n=document.getElementById('n').value,e=document.getElementById('e').value;if(!S||!n||!e){{document.getElementById('msg').textContent="{t['nopay']}";return}}const id='T'+Math.random().toString(36).slice(2,8).toUpperCase();const v=document.querySelector('input[name=pm]:checked').value,ip=v!='card';localStorage.setItem('bk',JSON.stringify({{id,s:S,n,e,paid:!ip,ip,m:v}}));location.href='test-confirm.html'}};
document.querySelectorAll('input[name=pm]').forEach(r=>r.onchange=()=>{{const v=document.querySelector('input[name=pm]:checked').value,ip=v!='card';document.getElementById('pa1').style.display=v=='ip'?'block':'none';document.getElementById('pa2').style.display=v=='vc'?'block':'none';document.getElementById('pc').style.display=ip?'none':'block';document.getElementById('pi').style.display=ip?'block':'none';document.getElementById('rf').textContent='DC-'+Math.floor(1000+Math.random()*9000);document.getElementById('go').textContent=ip?"{t['sent']}":"{t['paybtn']}"}})</script>'''
    conf=f'''<div class="c"><p class="ok">&#10003; {t['ct']}</p><p>{t['cmsg']}</p><table class="d"><tr><th>{t['date']}</th><td id="d"></td></tr><tr><th>ID</th><td id="i"></td></tr><tr><th>{t['meet']}</th><td dir="ltr">https://meet.example.test/xxx-yyyy-zzz</td></tr></table><p>&#10003; {t['cal']}</p><p>&#10003; {t['mail']}</p><p>{t['nas']}</p></div>
<script>const B=JSON.parse(localStorage.getItem('bk')||'{{}}');document.getElementById('d').textContent=B.s||'-';document.getElementById('i').textContent=B.id||'-';if(B.ip&&!B.paid){{document.querySelector('.ok').textContent="{t['pt']}";document.querySelector('.c p:nth-of-type(2)').textContent="{t['pend']}";0}}</script>'''
    secs=''.join(f'<h3 style="margin-top:22px">{h}</h3>'+''.join(field(*f) for f in fs) for h,fs in t['sec'])
    ass=f'''<div class="c" id="c1"><h3>{t['cons_h']}</h3><p>{t['cons']}</p><label style="display:flex;gap:10px;align-items:flex-start"><input type="checkbox" id="ck" style="width:auto;margin-top:6px"> {t['consck']}</label><p><button class="btn" id="nx" type="button">{t['cont']}</button></p></div>
<form class="c f" id="fm" style="display:none">{secs}<p><button class="btn" type="submit">{t['submit']}</button></p></form><p class="ok" id="sv"></p>
<script>document.getElementById('nx').onclick=()=>{{if(!document.getElementById('ck').checked)return;document.getElementById('c1').style.display='none';document.getElementById('fm').style.display='block'}};
document.getElementById('fm').onsubmit=ev=>{{ev.preventDefault();const o={{}};new FormData(ev.target).forEach((v,k)=>o[k]=v);const B=JSON.parse(localStorage.getItem('bk')||'{{}}');localStorage.setItem('as',JSON.stringify({{b:B,a:o,consent:new Date().toISOString()}}));ev.target.style.display='none';document.getElementById('sv').textContent="{t['saved']}"}}</script>'''
    labels={k:l for h,fs in t['sec'] for k,l,_ in fs}
    doc=f'''<p class="ph">{t['dnote']}</p><div class="c" id="dv"></div><script>const L={json.dumps(labels,ensure_ascii=False)};const A=JSON.parse(localStorage.getItem('as')||'null');const F={{b:{{id:'DEMO1',s:'{t['days'][0]} 10:00',n:'{'مريضة تجريبية' if lang=='ar' else 'Test Patient'}'}},a:{{age:'34',h:'162',w:'81',goal:'{'تجريبي: خفض الوزن' if lang=='ar' else 'Demo: weight loss'}'}},consent:'(demo)'}};const X=A||F;let h='<p><b>'+X.b.n+'</b> / '+X.b.s+' / ID '+X.b.id+'<br>consent: '+X.consent+'</p><table class="d">';for(const k in X.a){{if(X.a[k])h+='<tr><th>'+(L[k]||k)+'</th><td>'+String(X.a[k]).replace(/</g,'&lt;')+'</td></tr>'}}document.getElementById('dv').innerHTML=h+'</table>';if(X.b.ip&&!X.b.paid){{document.getElementById('dv').insertAdjacentHTML('beforeend','<p><button class="btn" id="cf">{t['confb']}</button></p>');document.getElementById('cf').onclick=()=>{{X.b.paid=true;const q=JSON.parse(localStorage.getItem('bk')||'{{}}');q.paid=true;localStorage.setItem('bk',JSON.stringify(q));document.getElementById('cf').outerHTML='<p class="ok">{t['conf2']}</p>'}}}}</script>'''
    for nm,ti,inn in (('test-book',t['bt'],book),('test-confirm',t['ct'],conf),('test-assessment',t['at'],ass),('test-doctor',t['dt'],doc)):
        open(f'{lang}/{nm}.html','w').write(wrap(lang,nm,ti,inn))
print('ok')
