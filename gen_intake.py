#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Patient registration v1.
- site/ar/intake.html  : public intake form -> printable patient file + WhatsApp message (no storage)
- site/ar/patients.html: clinic-side local patients list (localStorage) + paste-import + export/import JSON
Run AFTER gen.py (reads ar/book.html for the shared style/chrome).
"""
import re, pathlib

S = pathlib.Path('/downloads/site')
src = (S / 'ar' / 'book.html').read_text(encoding='utf-8')
style = re.search(r'<style>.*?</style>', src, re.S).group(0)
CHROME_TOP = src[src.index('<div class="lg">'):src.index('<div class="page">')]
CHROME_BOTTOM = src[src.index('<section class="cta">'):]
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Noto+Naskh+Arabic:wght@400;600;700'
         '&family=Noto+Sans+Arabic:wght@400;600;700&display=swap" rel="stylesheet">')


def head(title, desc, extra='', body=''):
    return ('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="robots" content="noindex,nofollow">'
            f'<title>{title} | دايت كور</title>'
            f'<meta name="description" content="{desc}">'
            + FONTS + style + extra + '</head><body' + body + '>')


# ---------------------------------------------------------------- shared bits
FORM_CSS = '''<style>
.frm .c{margin:0 0 16px}
.frm h2{font-size:19px;margin:0 0 14px;color:#22332d}
.frm h2 i{display:inline-flex;width:26px;height:26px;border-radius:50%;background:#5f8a3f;color:#fff;
  font-size:13px;font-style:normal;align-items:center;justify-content:center;margin-inline-end:8px;vertical-align:middle}
.frm label{display:block;font-weight:700;font-size:14.5px;color:#22332d;margin:0 0 12px}
.frm input,.frm select,.frm textarea{margin-top:5px;padding:10px 12px;border:1px solid #cdd8d2;border-radius:10px;
  font:inherit;font-size:15px;width:100%;background:#fff;font-weight:400;color:#55645d}
.frm textarea{min-height:64px;resize:vertical;line-height:1.6}
body.frm .wab{display:none}
.frm .two{display:grid;grid-template-columns:1fr 1fr;gap:0 14px}
.req:before{content:"* ";color:#C17D45}
.frm .btn{border:0;font:inherit;font-weight:700;cursor:pointer;font-size:15px;padding:12px 24px}
.frm .err{color:#b4472f;font-weight:700;font-size:14px;margin:8px 0 0}
.frm .hint{font-size:13.5px;color:#7b8981;margin:8px 0 0;line-height:1.7}
.frm .chk{display:flex;gap:10px;align-items:flex-start;font-weight:400;font-size:14.5px;line-height:1.7}
.frm .chk input{width:auto;margin-top:6px;flex:0 0 auto}
.frm .bmi{margin:2px 0 12px;font-size:14.5px;color:#5f8a3f;font-weight:700}
.rec{border:1px solid #eadfc9;border-radius:14px;padding:14px 16px;margin:0 0 12px;background:#fff}
.rec .hd2{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;align-items:baseline}
.rec b{color:#22332d;font-size:16px}
.rec .meta{font-size:13.5px;color:#55645d;margin-top:4px}
.rec .row{display:flex;gap:8px;margin-top:10px}
.rec .sm{border:1px solid #ddd2bd;background:#fbf7ef;border-radius:9px;padding:7px 12px;font:inherit;
  font-size:13px;font-weight:700;cursor:pointer;color:#22332d}
.rec .sm.del{color:#b4472f;border-color:#e7c9c1}
.empty2{color:#7b8981;font-size:14.5px}
.imp{display:inline-block;font-weight:700;font-size:14px;background:#fbf7ef;border:1px solid #ddd2bd;
  border-radius:40px;padding:11px 20px;cursor:pointer;margin-inline-start:8px}
.imp input{display:none}
/* patient file sheet */
.sheet{position:fixed;inset:0;z-index:60;background:#fff;overflow:auto;padding:26px 22px 40px}
.sheet .in{max-width:720px;margin:auto}
.sheet .bar{display:flex;gap:10px;justify-content:flex-end;margin-bottom:18px;flex-wrap:wrap}
.sheet .bar button{border:0;font:inherit;font-weight:700;cursor:pointer;border-radius:40px;padding:11px 20px;
  font-size:14px;background:#22332d;color:#fff}
.sheet .bar button.alt{background:#f0e9db;color:#22332d}
.sheet .bar button.wa{background:#25D366}
@media(max-width:520px){.sheet .bar button{padding:9px 14px;font-size:13px}}
.sheet h1{font-size:24px;margin:0 0 2px;color:#22332d}
.sheet .hd{display:flex;gap:12px;align-items:center;border-bottom:2px solid #C17D45;padding-bottom:12px;margin-bottom:18px}
.sheet .hd img{width:52px;height:52px;object-fit:contain}
.sheet .hd b{display:block;font-size:19px;color:#22332d}
.sheet .hd small{color:#6d7a73;font-size:12.5px}
.sheet table{width:100%;border-collapse:collapse;margin:0 0 16px;font-size:15px}
.sheet th,.sheet td{border:1px solid #e2d8c4;padding:9px 12px;text-align:right;vertical-align:top}
.sheet th{background:#f7f2e7;color:#22332d;width:32%;font-weight:700}
.sheet h2{font-size:17px;margin:18px 0 8px;color:#22332d}
.sheet .pay{background:#f7f2e7;border:1px solid #eadfc9;border-radius:12px;padding:12px 14px;font-size:15px;margin:8px 0 0}
.sheet .ft{margin-top:20px;border-top:1px solid #eadfc9;padding-top:10px;font-size:12.5px;color:#7b8981}
.sheet .note{font-size:13.5px;color:#7b8981;margin:14px 0 0;line-height:1.7}
.sheet .guide{background:#fff3dc;border:1px solid #e6c9a3;border-radius:12px;padding:10px 14px;font-size:13.5px;line-height:1.8;color:#8a4f1f;margin:0 0 18px}
.demo{background:#fff3dc;border:1px solid #C17D45;border-inline-start:6px solid #C17D45;border-radius:12px;padding:12px 16px;margin:18px 0 0;font-weight:700;color:#8a4f1f;font-size:14.5px;line-height:1.7}
@media(max-width:700px){.frm .two{grid-template-columns:1fr}}
@media print{
  body{background:#fff}
  body>*:not(.sheet){display:none!important}
  .sheet{position:static;display:block!important;padding:0;overflow:visible}
  .noprint{display:none!important}
  .sheet .in{max-width:none}
  @page{margin:16mm}
}
</style>'''

# record sheet markup (ids shared by both pages)
SHEET = '''<div id="sheet" class="sheet" hidden><div class="in">
  <div class="bar noprint">
    <button id="prt" type="button">طباعة أو حفظ PDF</button>
    <button class="alt" id="wa" type="button">إرسال رسالة مختصرة على واتساب</button>
    <button class="alt" id="cls" type="button">إغلاق</button>
  </div>
  <p class="guide noprint">١) اضغطوا «طباعة أو حفظ PDF» واحفظوا الملف على الجهاز. ٢) اضغطوا «إرسال رسالة مختصرة على واتساب» وأرفقوا الملف في المحادثة. رسالة الواتساب نفسها لا تحتوي على أي بيانات صحية.</p>
  <div class="hd"><img src="../logo-mark.png" alt=""><span><b>دايت كور</b><small>أخصائي التغذية العلاجية للسمنة والنحافة</small></span></div>
  <h1>ملف مريض</h1>
  <table>
    <tr><th>الاسم</th><td id="f-nm"></td></tr>
    <tr><th>السن</th><td id="f-ag"></td></tr>
    <tr><th>الجنس</th><td id="f-sx"></td></tr>
    <tr><th>واتساب</th><td id="f-ph" dir="ltr" style="text-align:right"></td></tr>
    <tr><th>الطول والوزن</th><td id="f-hw"></td></tr>
    <tr><th>مؤشر كتلة الجسم</th><td id="f-bmi"></td></tr>
    <tr><th>الهدف من المتابعة</th><td id="f-go"></td></tr>
    <tr><th>الحالة الصحية الحالية</th><td id="f-hl"></td></tr>
    <tr><th>التاريخ المرضي</th><td id="f-hs"></td></tr>
    <tr><th>الأدوية والمكمّلات</th><td id="f-md"></td></tr>
    <tr><th>الحساسية</th><td id="f-al"></td></tr>
    <tr><th>تاريخ التسجيل</th><td id="f-dt"></td></tr>
  </table>
  <h2>قيمة الجلسة والدفع</h2>
  <p class="pay">قيمة الجلسة: ٤٠٠ جنيه مصري، ويتم الدفع عبر إنستاباي على الرقم 01064729530.</p>
  <p class="note" id="f-note">هذا الملف أُعدّ من البيانات التي أدخلها صاحب/صاحبة البيانات، ويُستخدم لتنسيق الموعد فقط.</p>
  <p class="ft">المحتوى للتوعية العامة ولا يغني عن استشارة أخصائي التغذية العلاجية. تُحدَّد الخطة الغذائية المناسبة لكل حالة أثناء المتابعة مع الأخصائي.</p>
</div></div>'''

# shared JS helpers for the record: build object from form, fill sheet, message text
REC_JS = r'''<script>
window.DCREC = (function () {
  var CATS = ['نحافة', 'وزن طبيعي', 'زيادة وزن', 'سمنة'];
  function val(id) { var e = document.getElementById(id); return e ? e.value.trim() : ''; }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function bmiOf(h, w) {
    h = parseFloat(h); w = parseFloat(w);
    if (!h || !w || h < 60 || h > 250 || w < 20 || w > 400) return null;
    var b = w / Math.pow(h / 100, 2);
    var i = b < 18.5 ? 0 : b < 25 ? 1 : b < 30 ? 2 : 3;
    return { v: b.toFixed(1), cat: CATS[i] };
  }
  function goalText() {
    var g = val('go'), o = val('go-other');
    return (g === 'أخرى' && o) ? ('أخرى: ' + o) : g;
  }
  function read() {
    return {
      name: val('nm'), age: val('ag'), sex: val('sx'), phone: val('ph'),
      height: val('ht'), weight: val('wt'), goal: goalText(),
      health: val('hl'), history: val('hs'), meds: val('md'), allergy: val('al')
    };
  }
  function fill(r) {
    var b = bmiOf(r.height, r.weight);
    document.getElementById('f-nm').textContent = r.name || '—';
    document.getElementById('f-ag').textContent = r.age || '—';
    document.getElementById('f-sx').textContent = r.sex || '—';
    document.getElementById('f-ph').textContent = r.phone || '—';
    document.getElementById('f-hw').textContent = (r.height ? r.height + ' سم' : '—') + ' / ' + (r.weight ? r.weight + ' كجم' : '—');
    document.getElementById('f-bmi').textContent = b ? (b.v + ' (' + b.cat + ')') : '—';
    document.getElementById('f-go').textContent = r.goal || '—';
    document.getElementById('f-hl').textContent = r.health || '—';
    document.getElementById('f-hs').textContent = r.history || '—';
    document.getElementById('f-md').textContent = r.meds || '—';
    document.getElementById('f-al').textContent = r.allergy || '—';
    var d = r.created ? new Date(r.created) : new Date();
    try { document.getElementById('f-dt').textContent = d.toLocaleDateString('ar-EG', { day: 'numeric', month: 'long', year: 'numeric' }); }
    catch (e) { document.getElementById('f-dt').textContent = d.toISOString().slice(0, 10); }
  }
  function message(r) {
    return ['تسجيل مريض جديد — دايت كور',
      'الاسم: ' + (r.name || ''),
      'السن: ' + (r.age || ''),
      'بيانات التسجيل كاملة في ملف المريض المرفق.'].join('\n');
  }
  function open(r) {
    fill(r);
    var s = document.getElementById('sheet');
    s.hidden = false; document.body.style.overflow = 'hidden'; window.scrollTo(0, 0);
    s.dataset.rec = JSON.stringify(r);
  }
  function close() { var s = document.getElementById('sheet'); s.hidden = true; document.body.style.overflow = ''; }
  return { read: read, fill: fill, message: message, open: open, close: close, esc: esc, bmiOf: bmiOf, val: val };
})();
</script>'''

# ------------------------------------------------------------------ intake
INTAKE_BODY = r'''<div class="w"><div class="demo">نسخة تجريبية — للحجز والاستفسار بس، مش لتسجيل بيانات مرضى حقيقية لحد ما يتم اعتماد طريقة حفظ السجلات.</div></div>
<div class="page"><div class="w"><h1>تسجيل بيانات المريض</h1></div></div>
<section class="frm"><div class="w" style="max-width:700px">
<p style="font-size:18px">تُستخدم هذه البيانات لتجهيز ملف المريض. لا يحفظ الموقع أي بيانات: البيانات تُكتب في ملف على جهازكم، وأنتم من يرسله إلى العيادة عبر واتساب. رسالة الواتساب نفسها لا تحتوي على أي بيانات صحية، والمكالمة لمناقشة الخطة والتحاليل.</p>

<div class="c"><h2><i>١</i>البيانات الأساسية</h2>
  <div class="two">
    <label class="req">الاسم<input id="nm" type="text" autocomplete="name"></label>
    <label class="req">السن<input id="ag" type="number" min="1" max="110" inputmode="numeric"></label>
    <label class="req">الجنس<select id="sx"><option value="">اختر…</option><option>أنثى</option><option>ذكر</option></select></label>
    <label class="req">رقم الواتساب<input id="ph" type="tel" dir="ltr" inputmode="tel" placeholder="01xxxxxxxxx"></label>
  </div>
</div>

<div class="c"><h2><i>٢</i>القياسات</h2>
  <div class="two">
    <label>الطول (سم)<input id="ht" type="number" min="60" max="250" inputmode="numeric"></label>
    <label>الوزن (كجم)<input id="wt" type="number" min="20" max="400" step="0.1" inputmode="decimal"></label>
  </div>
  <p class="bmi" id="bmiline"></p>
</div>

<div class="c"><h2><i>٣</i>الحالة الصحية</h2>
  <label>الحالة الصحية الحالية<textarea id="hl" maxlength="250" placeholder="مثال: سمنة، سكري من النوع الثاني، ضغط مرتفع…"></textarea></label>
  <label>التاريخ المرضي<textarea id="hs" maxlength="250" placeholder="أي أمراض سابقة أو عمليات أو حالات مزمنة"></textarea></label>
  <label>الأدوية والمكمّلات<textarea id="md" maxlength="250" placeholder="الأدوية أو المكمّلات الحالية إن وُجدت"></textarea></label>
  <label>الحساسية<textarea id="al" maxlength="250" placeholder="حساسية من طعام أو دواء إن وُجدت"></textarea></label>
</div>

<div class="c"><h2><i>٤</i>الهدف من المتابعة</h2>
  <label class="req">الهدف<select id="go"><option value="">اختر…</option><option>خفض الوزن</option><option>زيادة الوزن</option><option>السكري</option><option>ضغط الدم</option><option>الأورام</option><option>أخرى</option></select></label>
  <label id="otherwrap" hidden>تفاصيل الهدف<input id="go-other" type="text" maxlength="120"></label>
</div>

<div class="c">
  <label class="chk"><input type="checkbox" id="ok"><span>أوافق على إنشاء ملف المريض من هذه البيانات وعلى إرساله إلى عيادة دايت كور عبر واتساب لتنسيق الموعد. وأعلم أن الموقع لا يحفظ أي بيانات.</span></label>
  <p style="margin:14px 0 0"><button class="btn" id="mk" type="button">إنشاء ملف المريض</button></p>
  <p class="err" id="err"></p>
  <p class="hint">بعد الإنشاء: اطبعوا ملف المريض أو احفظوه PDF، ثم أرسلوه إلى العيادة عبر واتساب. البيانات تُكتب في الملف على جهازكم وأنتم من يرسله، والمكالمة لمناقشة الخطة والتحاليل، وليست لجمع البيانات.</p>
</div>
</div></section>
<script>
(function(){
  var R=window.DCREC, ht=document.getElementById('ht'), wt=document.getElementById('wt'),
      bm=document.getElementById('bmiline'), go=document.getElementById('go'),
      ow=document.getElementById('otherwrap'), err=document.getElementById('err');
  function upBmi(){var b=R.bmiOf(ht.value,wt.value);bm.textContent=b?('مؤشر كتلة الجسم: '+b.v+' — '+b.cat):'';}
  ht.oninput=upBmi;wt.oninput=upBmi;
  go.onchange=function(){ow.hidden=(go.value!=='أخرى');};
  document.getElementById('mk').onclick=function(){
    var r=R.read();
    if(!r.name||!r.age||!r.sex||!r.phone){err.textContent='الاسم والسن والجنس ورقم الواتساب مطلوبة.';return;}
    if(!/^[0-9+\s-]{8,20}$/.test(r.phone)){err.textContent='رقم الواتساب غير صحيح.';return;}
    if(!r.goal){err.textContent='اختر الهدف من المتابعة.';return;}
    if(!document.getElementById('ok').checked){err.textContent='لازم الموافقة على إنشاء الملف وإرساله أولًا.';return;}
    err.textContent='';r.created=Date.now();R.open(r);
  };
  document.getElementById('prt').onclick=function(){window.print();};
  document.getElementById('cls').onclick=function(){R.close();};
  document.getElementById('wa').onclick=function(){
    var r=JSON.parse(document.getElementById('sheet').dataset.rec||'{}');
    window.open('https://wa.me/201064729530?text='+encodeURIComponent(R.message(r)),'_blank');
  };
})();
</script>'''

(S / 'ar' / 'intake.html').write_text(
    head('تسجيل بيانات المريض',
         'تسجيل بيانات المريض لتجهيز ملف المريض وتنسيق الموعد في عيادة دايت كور. الموقع لا يحفظ أي بيانات.',
         FORM_CSS, body=' class="frm"') + CHROME_TOP + REC_JS + SHEET + INTAKE_BODY + CHROME_BOTTOM,
    encoding='utf-8')

# ----------------------------------------------------------------- patients
PATIENTS_BODY = r'''<div class="w">
<div class="demo">نسخة تجريبية — للحجز والاستفسار بس، مش لتسجيل بيانات مرضى حقيقية لحد ما يتم اعتماد طريقة حفظ السجلات.</div>
<div style="padding:26px 0 6px"><h1 style="font-size:26px;margin:0 0 4px">قايمة المرضى</h1>
<p class="hint">صفحة خاصة بالعيادة. البيانات محفوظة في هذا المتصفح فقط ولا تُرسل إلى أي سيرفر. نزّلوا نسخة احتياطية بعد كل يوم عمل.</p></div>

<div class="c"><h2>إضافة مريض</h2>
  <label>لصق بيانات مريض كنص (اختياري)<textarea id="paste" maxlength="2000" placeholder="لو عندكم بيانات مريض مكتوبة بالشكل ده (الاسم: … السن: … الطول: …)، الصقوها هنا واضغطوا «قراءة النص»."></textarea></label>
  <p style="margin:0 0 14px"><button class="sm2" id="parse" type="button">قراءة النص</button></p>
  <div class="two">
    <label class="req">الاسم<input id="nm" type="text"></label>
    <label class="req">السن<input id="ag" type="number" min="1" max="110" inputmode="numeric"></label>
    <label>الجنس<select id="sx"><option value="">—</option><option>أنثى</option><option>ذكر</option></select></label>
    <label>رقم الواتساب<input id="ph" type="tel" dir="ltr" inputmode="tel"></label>
    <label>الطول (سم)<input id="ht" type="number" min="60" max="250" inputmode="numeric"></label>
    <label>الوزن (كجم)<input id="wt" type="number" min="20" max="400" step="0.1" inputmode="decimal"></label>
  </div>
  <label>الهدف من المتابعة<input id="go" type="text"></label>
  <label>الحالة الصحية الحالية<textarea id="hl" maxlength="250"></textarea></label>
  <label>التاريخ المرضي<textarea id="hs" maxlength="250"></textarea></label>
  <label>الأدوية والمكمّلات<textarea id="md" maxlength="250"></textarea></label>
  <label>الحساسية<textarea id="al" maxlength="250"></textarea></label>
  <p style="margin:14px 0 0"><button class="btn" id="add" type="button">إضافة إلى القايمة</button></p>
  <p class="err" id="err"></p>
</div>

<div class="c"><h2>المرضى <small id="cnt"></small></h2>
  <label style="font-weight:400;margin-bottom:14px"><input id="q" type="search" placeholder="بحث بالاسم أو رقم الواتساب"></label>
  <div id="list"></div>
</div>

<div class="c"><h2>نسخة احتياطية</h2>
  <p style="margin:0"><button class="btn o" id="exp" type="button">تنزيل نسخة (JSON)</button><label class="imp">استيراد نسخة<input type="file" id="impf" accept="application/json,text/plain"></label></p>
  <p class="hint">الاستيراد يضيف الملفات الجديدة فقط ولا يحذف الموجود. احفظوا النسخة على جهازكم أو فلاشة أو درايف خاص — مش في محادثة واتساب.</p>
</div>
</div>
<script>
(function(){
  var R=window.DCREC, KEY='dc_patients_v1', list=document.getElementById('list'), cnt=document.getElementById('cnt'),
      err=document.getElementById('err'), q=document.getElementById('q');
  function load(){try{return JSON.parse(localStorage.getItem(KEY)||'[]')}catch(e){return[]}}
  function save(a){localStorage.setItem(KEY,JSON.stringify(a))}
  function esc(s){return R.esc(s)}
  function num(s){var m=String(s||'').match(/[0-9]+([.][0-9]+)?/);return m?m[0]:''}
  function render(){
    var all=load().sort(function(x,y){return y.created-x.created});
    var term=q.value.trim();
    var a=term?all.filter(function(p){return (p.name||'').indexOf(term)>-1||(p.phone||'').indexOf(term)>-1;}):all;
    cnt.textContent=all.length?('('+all.length.toLocaleString('ar-EG')+')'):'';
    if(!a.length){list.innerHTML='<p class="empty2">'+(all.length?'لا نتائج للبحث.':'لا يوجد مرضى بعد.')+'</p>';return;}
    list.innerHTML=a.map(function(p){
      var b=R.bmiOf(p.height,p.weight);
      var d=new Date(p.created);
      var ds;try{ds=d.toLocaleDateString('ar-EG',{day:'numeric',month:'long',year:'numeric'});}catch(e){ds='';}
      return '<div class="rec"><div class="hd2"><b>'+esc(p.name)+'</b><span class="meta">'+esc(ds)+'</span></div>'+
        '<div class="meta">السن: '+esc(p.age)+(p.sex?(' · '+esc(p.sex)):'')+(p.phone?(' · <span dir="ltr">'+esc(p.phone)+'</span>'):'')+
        (b?(' · مؤشر كتلة الجسم: '+esc(b.v)+' ('+esc(b.cat)+')'):'')+'</div>'+
        (p.goal?('<div class="meta">الهدف: '+esc(p.goal)+'</div>'):'')+
        '<div class="row"><button class="sm" data-file="'+esc(p.id)+'" type="button">ملف المريض</button>'+
        '<button class="sm del" data-del="'+esc(p.id)+'" type="button">حذف</button></div></div>';
    }).join('');
    [].forEach.call(list.querySelectorAll('[data-file]'),function(el){el.onclick=function(){
      var p=load().filter(function(x){return x.id===el.getAttribute('data-file')})[0];
      if(p)R.open(p);};});
    [].forEach.call(list.querySelectorAll('[data-del]'),function(el){el.onclick=function(){
      if(!confirm('حذف ملف هذا المريض من القايمة؟'))return;
      save(load().filter(function(x){return x.id!==el.getAttribute('data-del')}));render();};});
  }
  q.oninput=render;
  function clearForm(){
    ['nm','ag','sx','ph','ht','wt','go','hl','hs','md','al','paste'].forEach(function(k){var e=document.getElementById(k);if(e)e.value='';});
  }
  document.getElementById('add').onclick=function(){
    var r=R.read();
    if(!r.name||!r.age){err.textContent='الاسم والسن مطلوبان.';return;}
    err.textContent='';
    var a=load();
    a.push({id:'p'+Date.now()+Math.floor(Math.random()*1000),name:r.name,age:r.age,sex:r.sex,phone:r.phone,
      height:r.height,weight:r.weight,goal:r.goal,health:r.health,history:r.history,meds:r.meds,allergy:r.allergy,
      created:Date.now()});
    save(a);clearForm();render();
  };
  /* paste parser: labelled lines from the WhatsApp registration message */
  document.getElementById('parse').onclick=function(){
    var txt=document.getElementById('paste').value||'';
    var map={'الاسم':'nm','السن':'ag','الجنس':'sx','الهاتف':'ph','رقم الواتساب':'ph','الطول':'ht','الوزن':'wt',
      'الهدف':'go','الحالة الصحية':'hl','التاريخ المرضي':'hs','الأدوية':'md','الحساسية':'al'};
    var hit=0;
    txt.split(/\r?\n/).forEach(function(line){
      var m=line.match(/^\s*([^:：]{2,20})\s*[:：]\s*(.*)$/);
      if(!m)return;
      var k=map[m[1].trim()];if(!k)return;
      var v=m[2].trim();
      if(k==='ht'||k==='wt'||k==='ag')v=num(v);
      if(k==='go')v=v.replace(/^أخرى\s*[:：]\s*/,'أخرى: ');
      document.getElementById(k).value=v;hit++;
    });
    err.textContent=hit?'تم قراءة '+hit.toLocaleString('ar-EG')+' حقلًا. راجعوا البيانات ثم اضغطوا «إضافة إلى القايمة».':'لم يتم التعرف على أي حقل في الرسالة.';
  };
  document.getElementById('prt').onclick=function(){window.print();};
  document.getElementById('cls').onclick=function(){R.close();};
  document.getElementById('wa').onclick=function(){
    var r=JSON.parse(document.getElementById('sheet').dataset.rec||'{}');
    window.open('https://wa.me/201064729530?text='+encodeURIComponent(R.message(r)),'_blank');
  };
  document.getElementById('exp').onclick=function(){
    var blob=new Blob([JSON.stringify(load(),null,1)],{type:'application/json'});
    var a=document.createElement('a');a.href=URL.createObjectURL(blob);
    a.download='dietcore-patients-'+new Date().toISOString().slice(0,10)+'.json';a.click();
  };
  document.getElementById('impf').onchange=function(e){
    var f=e.target.files[0];if(!f)return;
    var rd=new FileReader();
    rd.onload=function(){
      var inc=[];try{inc=JSON.parse(rd.result)||[]}catch(x){err.textContent='الملف غير صالح.';return;}
      if(!Array.isArray(inc)){err.textContent='الملف غير صالح.';return;}
      var a=load(),ids={};a.forEach(function(p){ids[p.id]=1});
      var added=0;inc.forEach(function(p){if(p&&p.id&&!ids[p.id]){a.push(p);ids[p.id]=1;added++;}});
      save(a);render();e.target.value='';
      err.textContent='تم استيراد '+added.toLocaleString('ar-EG')+' ملفًا.';
    };
    rd.readAsText(f);
  };
  render();
})();
</script>'''

PATIENTS_CSS = FORM_CSS.replace('</style>', '''.sm2{border:1px solid #ddd2bd;background:#fbf7ef;border-radius:40px;padding:10px 20px;font:inherit;
  font-size:14px;font-weight:700;cursor:pointer;color:#22332d}
body.pt .c{margin:0 0 16px}
body.pt h2{font-size:19px;margin:0 0 14px}
body.pt h2 small{font-size:14px;color:#7b8981;font-weight:400}
body.pt label{display:block;font-weight:700;font-size:14.5px;color:#22332d;margin:0 0 12px}
body.pt input,body.pt select,body.pt textarea{margin-top:5px;padding:10px 12px;border:1px solid #cdd8d2;
  border-radius:10px;font:inherit;font-size:15px;width:100%;background:#fff;font-weight:400;color:#55645d}
body.pt textarea{min-height:60px;resize:vertical;line-height:1.6}
body.pt .two{display:grid;grid-template-columns:1fr 1fr;gap:0 14px}
body.pt .btn{border:0;font:inherit;font-weight:700;cursor:pointer;font-size:15px;padding:12px 24px}
body.pt .err{color:#b4472f;font-weight:700;font-size:14px;margin:8px 0 0}
body.pt .hint{font-size:13.5px;color:#7b8981;margin:8px 0 0;line-height:1.7}
@media(max-width:700px){body.pt .two{grid-template-columns:1fr}}
</style>''')

(S / 'ar' / 'patients.html').write_text(
    head('قايمة المرضى',
         'صفحة خاصة بالعيادة لمتابعة ملفات المرضى محليًا.',
         PATIENTS_CSS, body=' class="pt"') + REC_JS + SHEET + PATIENTS_BODY,
    encoding='utf-8')

print('wrote intake.html, patients.html')
