#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Booking v1: public slot schedule + private (unlisted) bookings list.
Run AFTER gen.py. Writes site/ar/slots.js, site/ar/schedule.html, site/ar/bookings.html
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

# ---------------------------------------------------------------- slots.js
SLOTS_JS = r'''/* ===== إعدادات المواعيد — التعديل هنا فقط =====
   days   : أيام العمل، الأرقام من 0 (الأحد) إلى 6 (السبت)
   from   : بداية المواعيد (24 ساعة)
   to     : نهاية آخر موعد
   step   : مدة الجلسة بالدقائق
   weeks  : عدد الأسابيع المعروضة من اليوم
   lead   : أقل مدة قبل الموعد بالساعات (ما يظهرش موعد أقرب من كده)
   blocked: مواعيد محجوزة تُخفى من الموقع، بالشكل "2026-12-13T17:30"
   كل المواعيد بتوقيت القاهرة مهما كان مكان الزائر.
*/
window.DC = {
  wa: "201064729530",
  tz: "Africa/Cairo",
  days: [0, 1, 2, 3, 4, 6],
  from: "17:00",
  to: "22:00",
  step: 30,
  weeks: 2,
  lead: 3,
  blocked: []
};

(function () {
  var TZ = DC.tz || 'Africa/Cairo';
  function parts(ms) {
    var dtf = new Intl.DateTimeFormat('en-GB', { timeZone: TZ, hour12: false, year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', second: '2-digit' });
    var o = {};
    dtf.formatToParts(new Date(ms)).forEach(function (p) { o[p.type] = p.value; });
    var h = +o.hour; if (h === 24) h = 0;
    return { y: +o.year, mo: +o.month, d: +o.day, h: h, mi: +o.minute, s: +o.second };
  }
  function offset(ms) { var p = parts(ms); return Date.UTC(p.y, p.mo - 1, p.d, p.h, p.mi, p.s) - ms; }
  function wall(y, mo, d, h, mi) {
    var g = Date.UTC(y, mo - 1, d, h, mi, 0), o = offset(g), t = g - o, o2 = offset(t);
    if (o2 !== o) t = g - o2;
    return t;
  }
  function z(n) { return (n < 10 ? '0' : '') + n; }
  window.dcParts = parts;
  window.dcKey = function (ms) { var p = parts(ms); return p.y + '-' + z(p.mo) + '-' + z(p.d) + 'T' + z(p.h) + ':' + z(p.mi); };
  window.dcDayKey = function (ms) { var p = parts(ms); return p.y + '-' + z(p.mo) + '-' + z(p.d); };
  window.dcSlots = function () {
    var out = [], now = Date.now(), t0 = parts(now);
    var f = DC.from.split(':').map(Number), e = DC.to.split(':').map(Number);
    var startM = f[0] * 60 + f[1], endM = e[0] * 60 + e[1];
    for (var i = 0; i < DC.weeks * 7; i++) {
      var base = new Date(Date.UTC(t0.y, t0.mo - 1, t0.d + i));
      var y = base.getUTCFullYear(), mo = base.getUTCMonth() + 1, d = base.getUTCDate();
      if (DC.days.indexOf(base.getUTCDay()) < 0) continue;
      for (var m = startM; m + DC.step <= endM; m += DC.step) {
        var t = wall(y, mo, d, Math.floor(m / 60), m % 60);
        if (t < now + DC.lead * 3600e3) continue;
        var k = window.dcKey(t);
        if (DC.blocked.indexOf(k) > -1) continue;
        out.push({ t: t, k: k });
      }
    }
    return out;
  };
  window.dcFmtDay = function (ms) {
    try { return new Date(ms).toLocaleDateString('ar-EG', { weekday: 'long', day: 'numeric', month: 'long', timeZone: TZ }); }
    catch (e) { return new Date(ms).toDateString(); }
  };
  window.dcFmtTime = function (ms) {
    try { return new Date(ms).toLocaleTimeString('ar-EG', { hour: 'numeric', minute: '2-digit', timeZone: TZ }); }
    catch (e) { return ''; }
  };
  window.dcFmtSlot = function (ms) { return window.dcFmtDay(ms) + ' — ' + window.dcFmtTime(ms); };
})();
'''
(S / 'ar' / 'slots.js').write_text(SLOTS_JS, encoding='utf-8')

# ------------------------------------------------------------- schedule.html
SCHED_CSS = '''<style>
.sched .days{display:grid;grid-template-columns:repeat(auto-fill,minmax(235px,1fr));gap:16px;margin:22px 0 26px}
.sched .day{background:#fff;border:1px solid #eadfc9;border-radius:16px;padding:14px 16px 16px;box-shadow:0 10px 26px #22332d10}
.sched .day h3{margin:0 0 2px;font-size:16px;color:#22332d}
.sched .day small{display:block;color:#7b8981;font-size:12.5px;margin-bottom:10px}
.sched .chips{display:flex;flex-wrap:wrap;gap:8px}
.sched .chip{border:1px solid #ddd2bd;background:#fbf7ef;border-radius:999px;padding:7px 13px;font:inherit;font-size:14px;font-weight:700;color:#2F3D38;cursor:pointer;transition:.15s}
.sched .chip:hover{border-color:#C17D45}
.sched .chip.on{background:#22332d;border-color:#22332d;color:#fff}
.sched .chip.on:after{content:" ✓"}
.sched .book{max-width:600px;scroll-margin-top:90px}
.sched .chosen{margin:0 0 14px;font-weight:700;color:#5f8a3f;line-height:1.9}
.sched .chosen .nw{white-space:nowrap}
.sched label{display:block;margin:0 0 12px;font-weight:700;color:#22332d;font-size:15px}
.sched label input{margin-top:6px;font-weight:400}
.sched .hint{font-size:13.5px;color:#7b8981;margin:10px 0 0}
.sched .empty{background:#fbf7ef;border:1px dashed #C17D45;border-radius:14px;padding:18px;color:#55645d}
.sched #err{color:#b4472f;font-weight:700;font-size:14px;margin:8px 0 0}
.schedp .wab{display:none}
.sched{padding-bottom:34px}
</style>'''

SCHED_BODY = r'''<div class="page"><div class="w"><h1>المواعيد المتاحة</h1></div></div>
<section class="sched"><div class="w" style="max-width:940px">
<p style="font-size:18px">اختاروا الموعد المناسب لكم من المواعيد المتاحة أدناه، ثم أرسلوا طلب الحجز عبر الواتساب. كل المواعيد بتوقيت القاهرة. يُعدّ الموعد محجوزًا بعد تأكيد الأخصائي عبر الواتساب.</p>
<div id="days" class="days"></div>
<div id="box" class="c book" hidden>
  <h2 style="margin-top:0;font-size:21px">تفاصيل طلب الحجز</h2>
  <p id="chosen" class="chosen"></p>
  <label>الاسم<input id="nm" type="text" autocomplete="name"></label>
  <label>السن<input id="ag" type="number" min="1" max="110" inputmode="numeric"></label>
  <p style="margin:0"><button id="send" class="btn" type="button" style="border:0;font:inherit;font-weight:700;cursor:pointer">إرسال طلب الحجز عبر الواتساب</button></p>
  <p id="err"></p>
  <p class="hint">تقتصر الرسالة الأولى على الاسم والسن والموعد، وتُناقش التفاصيل الطبية والتحاليل في المكالمة. لا يحفظ الموقع أي بيانات.</p>
</div>
</div></section>
<script src="slots.js"></script>
<script>
(function(){
  var list=window.dcSlots(), days=document.getElementById('days'), box=document.getElementById('box'),
      chosen=document.getElementById('chosen'), nm=document.getElementById('nm'), ag=document.getElementById('ag'),
      err=document.getElementById('err'), cur=null;
  if(!list.length){days.innerHTML='<p class="empty">لا توجد مواعيد متاحة حاليًا. يمكنكم التواصل عبر الواتساب لتحديد موعد.</p>';return;}
  var groups=[];
  list.forEach(function(s){var k=window.dcDayKey(s.t);
    var last=groups[groups.length-1];
    if(!last||last.k!==k){groups.push({k:k,s:[]});last=groups[groups.length-1];}
    last.s.push(s);});
  groups.forEach(function(g){
    var c=document.createElement('div');c.className='day';
    var full=window.dcFmtDay(g.s[0].t), wd=full.split(/[،,]/)[0], dm=full.split(/[،,]/).slice(1).join('،').trim();
    c.innerHTML='<h3>'+wd+'</h3><small>'+dm+'</small><div class="chips"></div>';
    var ch=c.querySelector('.chips');
    g.s.forEach(function(s){
      var b=document.createElement('button');b.type='button';b.className='chip';
      b.textContent=window.dcFmtTime(s.t);
      b.onclick=function(){
        [].forEach.call(document.querySelectorAll('.chip'),function(x){x.classList.remove('on');});
        b.classList.add('on');cur=s;
        chosen.innerHTML='الموعد المختار: <b>'+window.dcFmtDay(s.t)+'</b> · <b class="nw">'+window.dcFmtTime(s.t)+'</b>';
        box.hidden=false;
        box.scrollIntoView({behavior:'smooth',block:'center'});
      };
      ch.appendChild(b);
    });
    days.appendChild(c);
  });
  document.getElementById('send').onclick=function(){
    var n=nm.value.trim(), a=ag.value.trim();
    if(!cur){err.textContent='اختاروا الموعد أولًا.';return;}
    if(!n||!a){err.textContent='يُرجى كتابة الاسم والسن.';return;}
    err.textContent='';
    var msg='طلب حجز جديد — دايت كور\nالاسم: '+n+'\nالسن: '+a+'\nالموعد: '+window.dcFmtSlot(cur.t);
    window.open('https://wa.me/'+window.DC.wa+'?text='+encodeURIComponent(msg),'_blank');
  };
})();
</script>'''

(S / 'ar' / 'schedule.html').write_text(
    head('المواعيد المتاحة',
         'المواعيد المتاحة للحجز في عيادة دايت كور، وتأكيد الحجز عبر الواتساب.',
         SCHED_CSS, body=' class="schedp"') + CHROME_TOP + SCHED_BODY + CHROME_BOTTOM, encoding='utf-8')

# ------------------------------------------------------------ bookings.html
MG_CSS = '''<style>
body.mg{background:#fbf9f4}
.mg .w{max-width:1000px;padding:0 18px}
.mghead{padding:26px 0 6px}
.mghead h1{font-size:26px;margin:0 0 4px}
.mg .c{margin:18px 0;border-top:3px solid #C17D45}
.mg .c h2{font-size:19px;margin:0 0 14px}
.mg .c h2 small{font-size:14px;color:#7b8981;font-weight:400}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:12px 14px}
.mg label{display:block;font-weight:700;font-size:14.5px;color:#22332d}
.mg input,.mg select{margin-top:5px;padding:10px;border:1px solid #cdd8d2;border-radius:10px;font:inherit;font-size:15px;width:100%;background:#fff}
.mg .btn{border:0;font:inherit;font-weight:700;cursor:pointer;font-size:15px;padding:11px 22px}
.mg .err{color:#b4472f;font-weight:700;font-size:14px;margin:8px 0 0}
.mg .hint{font-size:13.5px;color:#7b8981;margin:6px 0 0}
.bk{border:1px solid #eadfc9;border-radius:14px;padding:14px 16px;margin:0 0 12px;background:#fff;display:grid;grid-template-columns:150px 1fr 150px;gap:14px;align-items:center}
.bk .when{font-weight:700;color:#22332d;line-height:1.4}
.bk .when .nw{display:block;white-space:nowrap;color:#5f8a3f;font-size:15px}
.bk .when small{display:block;color:#7b8981;font-weight:400;font-size:12.5px}
.bk .who b{display:block;color:#22332d;font-size:16px}
.bk .who span{font-size:13.5px;color:#55645d}
.bk .act{display:flex;flex-direction:column;gap:8px}
.bk select{padding:8px}
.bk .row{display:flex;gap:8px}
.bk .sm{border:1px solid #ddd2bd;background:#fbf7ef;border-radius:9px;padding:7px 10px;font:inherit;font-size:13px;font-weight:700;cursor:pointer;color:#22332d;flex:1}
.bk .sm.del{color:#b4472f;border-color:#e7c9c1}
.imp{display:inline-block;font-weight:700;font-size:14px;background:#fbf7ef;border:1px solid #ddd2bd;border-radius:40px;padding:11px 20px;cursor:pointer;margin-inline-start:8px}
.imp input{display:none}
.empty2{color:#7b8981;font-size:14.5px}
/* printable appointment file */
.sheet{position:fixed;inset:0;z-index:60;background:#fff;overflow:auto;padding:26px 22px 40px}
.sheet .in{max-width:720px;margin:auto}
.sheet .bar{display:flex;gap:10px;justify-content:flex-end;margin-bottom:18px}
.sheet .bar button{border:0;font:inherit;font-weight:700;cursor:pointer;border-radius:40px;padding:11px 20px;font-size:14px;background:#22332d;color:#fff}
.sheet .bar button.alt{background:#f0e9db;color:#22332d}
.sheet h1{font-size:24px;margin:0 0 2px;color:#22332d}
.sheet .hd{display:flex;gap:12px;align-items:center;border-bottom:2px solid #C17D45;padding-bottom:12px;margin-bottom:18px}
.sheet .hd img{width:52px;height:52px;object-fit:contain}
.sheet .hd b{display:block;font-size:19px;color:#22332d}
.sheet .hd small{color:#6d7a73;font-size:12.5px}
.sheet table{width:100%;border-collapse:collapse;margin:0 0 18px;font-size:15px}
.sheet th,.sheet td{border:1px solid #e2d8c4;padding:9px 12px;text-align:right;vertical-align:top}
.sheet th{background:#f7f2e7;color:#22332d;width:34%;font-weight:700}
.sheet h2{font-size:17px;margin:20px 0 8px;color:#22332d}
.sheet ul{margin:0;padding-inline-start:22px;font-size:15px}
.sheet li{margin:5px 0}
.sheet .pay{background:#f7f2e7;border:1px solid #eadfc9;border-radius:12px;padding:12px 14px;font-size:15px;margin:8px 0 0}
.sheet .ft{margin-top:22px;border-top:1px solid #eadfc9;padding-top:10px;font-size:12.5px;color:#7b8981}
@media(max-width:700px){.bk{grid-template-columns:1fr;gap:10px}.grid2{grid-template-columns:1fr}}
@media print{
  body{background:#fff}
  body>*:not(.sheet){display:none!important}
  .sheet{position:static;display:block!important;padding:0;overflow:visible}
  .noprint{display:none!important}
  .sheet .in{max-width:none}
  @page{margin:16mm}
}
</style>'''

MG_BODY = r'''<div class="w">
<div class="mghead"><h1>قايمة الحجوزات</h1><p class="hint">صفحة خاصة بالعيادة. تُحفظ البيانات في هذا المتصفح فقط، ولا تُرسل إلى أي سيرفر. يُنصح بتنزيل نسخة احتياطية بعد كل يوم عمل.</p></div>

<div class="c"><h2>إضافة حجز</h2>
  <div class="grid2">
    <label>الموعد<select id="sl"></select></label>
    <label>الاسم<input id="nm" type="text" autocomplete="off"></label>
    <label>السن<input id="ag" type="number" min="1" max="110" inputmode="numeric"></label>
    <label>الهاتف<input id="ph" type="tel" dir="ltr" autocomplete="off"></label>
    <label>نوع الجلسة<select id="tp"><option>جلسة أولى</option><option>متابعة</option></select></label>
    <label>ملاحظات<input id="nt" type="text" autocomplete="off"></label>
  </div>
  <p style="margin:14px 0 0"><button class="btn" id="add" type="button">إضافة إلى القايمة</button></p>
  <p id="err" class="err"></p>
</div>

<div class="c"><h2>الحجوزات <small id="cnt"></small></h2><div id="list"></div></div>

<div class="c"><h2>نسخة احتياطية</h2>
  <p style="margin:0"><button class="btn o" id="exp" type="button">تنزيل نسخة (JSON)</button><label class="imp">استيراد نسخة<input type="file" id="impf" accept="application/json,text/plain"></label></p>
  <p class="hint">الاستيراد يضيف الحجوزات الجديدة فقط ولا يحذف الموجود.</p>
</div>
</div>

<div id="sheet" class="sheet" hidden><div class="in">
  <div class="bar noprint"><button id="prt" type="button">طباعة أو حفظ PDF</button><button class="alt" id="cls" type="button">إغلاق</button></div>
  <div class="hd"><img src="../logo-mark.png" alt=""><span><b>دايت كور</b><small>أخصائي التغذية العلاجية للسمنة والنحافة</small></span></div>
  <h1>ملف موعد</h1>
  <table>
    <tr><th>الاسم</th><td id="f-nm"></td></tr>
    <tr><th>السن</th><td id="f-ag"></td></tr>
    <tr><th>الهاتف</th><td id="f-ph" dir="ltr" style="text-align:right"></td></tr>
    <tr><th>الموعد (بتوقيت القاهرة)</th><td id="f-when"></td></tr>
    <tr><th>نوع الجلسة</th><td id="f-tp"></td></tr>
    <tr><th>ملاحظات</th><td id="f-nt"></td></tr>
  </table>
  <h2>قبل الجلسة</h2>
  <ul>
    <li>إحضار أحدث نتائج التحاليل المتاحة، إن وُجدت.</li>
    <li>كتابة قائمة الأدوية أو المكمّلات الحالية، إن وُجدت.</li>
    <li>تدوين ما يُتناول من طعام وشراب خلال اليوم السابق للجلسة.</li>
    <li>تجهيز ميزان أو شريط قياس لأخذ الوزن ومحيط الخصر قبل المكالمة.</li>
    <li>اختيار مكان هادئ وتوقيت مناسب بلا مقاطعات لمدة المكالمة.</li>
  </ul>
  <h2>قيمة الجلسة والدفع</h2>
  <p class="pay">قيمة الجلسة: ٤٠٠ جنيه مصري، ويتم الدفع عبر إنستاباي على الرقم 01064729530.</p>
  <h2>التواصل</h2>
  <p style="font-size:15px;margin:0">واتساب: <span dir="ltr">+20 106 472 9530</span></p>
  <p class="ft">هذا الملف لتنسيق الموعد فقط، ولا يتضمن تفاصيل طبية أو خطة غذائية. المحتوى للتوعية العامة ولا يغني عن استشارة أخصائي التغذية العلاجية.</p>
</div></div>
<script src="slots.js"></script>
<script>
(function(){
  var KEY='dc_bookings_v1', list=document.getElementById('list'), cnt=document.getElementById('cnt'),
      sl=document.getElementById('sl'), err=document.getElementById('err');
  var STAT=['بانتظار التأكيد','مؤكد','تم','ملغي'];
  function load(){try{return JSON.parse(localStorage.getItem(KEY)||'[]')}catch(e){return[]}}
  function save(a){localStorage.setItem(KEY,JSON.stringify(a))}
  function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  /* slots select, grouped by day */
  var slots=window.dcSlots(), groups=[];
  slots.forEach(function(s){var k=window.dcDayKey(s.t);
    var last=groups[groups.length-1];
    if(!last||last.k!==k){groups.push({k:k,s:[]});last=groups[groups.length-1];}
    last.s.push(s);});
  if(!groups.length){var o=document.createElement('option');o.textContent='لا توجد مواعيد في الإعدادات الحالية';o.value='';sl.appendChild(o);}
  groups.forEach(function(g){
    var og=document.createElement('optgroup');og.label=window.dcFmtDay(g.s[0].t);
    g.s.forEach(function(s){var o=document.createElement('option');o.value=String(s.t);o.textContent=window.dcFmtTime(s.t);og.appendChild(o);});
    sl.appendChild(og);
  });
  function render(){
    var a=load().sort(function(x,y){return x.t-y.t});
    cnt.textContent=a.length?('('+a.length+')'):'';
    if(!a.length){list.innerHTML='<p class="empty2">لا توجد حجوزات بعد.</p>';return;}
    list.innerHTML=a.map(function(b){
      return '<div class="bk"><div class="when">'+esc(window.dcFmtDay(b.t))+'<span class="nw">'+esc(window.dcFmtTime(b.t))+'</span><small>'+esc(b.tp||'جلسة أولى')+'</small></div>'+
      '<div class="who"><b>'+esc(b.name)+'</b><span>السن: '+esc(b.age)+(b.phone?(' · <span dir="ltr">'+esc(b.phone)+'</span>'):'')+(b.note?(' · '+esc(b.note)):'')+'</span></div>'+
      '<div class="act"><select data-st="'+esc(b.id)+'">'+STAT.map(function(s){return '<option'+(s===(b.status||STAT[0])?' selected':'')+'>'+s+'</option>'}).join('')+'</select>'+
      '<div class="row"><button class="sm" data-file="'+esc(b.id)+'" type="button">ملف الموعد</button><button class="sm del" data-del="'+esc(b.id)+'" type="button">حذف</button></div></div></div>';
    }).join('');
    [].forEach.call(list.querySelectorAll('[data-st]'),function(el){el.onchange=function(){
      var a=load();a.forEach(function(b){if(b.id===el.getAttribute('data-st'))b.status=el.value;});save(a);};});
    [].forEach.call(list.querySelectorAll('[data-del]'),function(el){el.onclick=function(){
      if(!confirm('حذف هذا الحجز؟'))return;
      save(load().filter(function(b){return b.id!==el.getAttribute('data-del')}));render();};});
    [].forEach.call(list.querySelectorAll('[data-file]'),function(el){el.onclick=function(){
      var b=load().filter(function(x){return x.id===el.getAttribute('data-file')})[0];if(b)openFile(b);};});
  }
  document.getElementById('add').onclick=function(){
    var name=document.getElementById('nm').value.trim(), age=document.getElementById('ag').value.trim(),
        phone=document.getElementById('ph').value.trim(), note=document.getElementById('nt').value.trim(),
        tp=document.getElementById('tp').value, t=Number(sl.value);
    if(!t){err.textContent='اختاروا الموعد أولًا.';return;}
    if(!name||!age){err.textContent='الاسم والسن مطلوبان.';return;}
    err.textContent='';
    var a=load();
    a.push({id:'b'+Date.now()+Math.floor(Math.random()*1000),t:t,name:name,age:age,phone:phone,note:note,tp:tp,status:STAT[0],created:Date.now()});
    save(a);
    document.getElementById('nm').value='';document.getElementById('ag').value='';
    document.getElementById('ph').value='';document.getElementById('nt').value='';
    render();
  };
  var sheet=document.getElementById('sheet');
  function openFile(b){
    document.getElementById('f-nm').textContent=b.name;
    document.getElementById('f-ag').textContent=b.age;
    document.getElementById('f-ph').textContent=b.phone||'—';
    document.getElementById('f-when').innerHTML=esc(window.dcFmtDay(b.t))+' — <span style="white-space:nowrap">'+esc(window.dcFmtTime(b.t))+'</span>';
    document.getElementById('f-tp').textContent=b.tp||'جلسة أولى';
    document.getElementById('f-nt').textContent=b.note||'—';
    sheet.hidden=false;document.body.style.overflow='hidden';
    window.scrollTo(0,0);
  }
  document.getElementById('cls').onclick=function(){sheet.hidden=true;document.body.style.overflow='';};
  document.getElementById('prt').onclick=function(){window.print();};
  document.getElementById('exp').onclick=function(){
    var blob=new Blob([JSON.stringify(load(),null,1)],{type:'application/json'});
    var a=document.createElement('a');a.href=URL.createObjectURL(blob);
    a.download='dietcore-bookings-'+new Date().toISOString().slice(0,10)+'.json';a.click();
  };
  document.getElementById('impf').onchange=function(e){
    var f=e.target.files[0];if(!f)return;
    var r=new FileReader();
    r.onload=function(){
      var inc=[];try{inc=JSON.parse(r.result)||[]}catch(x){err.textContent='الملف غير صالح.';return;}
      if(!Array.isArray(inc)){err.textContent='الملف غير صالح.';return;}
      var a=load(),ids={};a.forEach(function(b){ids[b.id]=1});
      inc.forEach(function(b){if(b&&b.id&&!ids[b.id]){a.push(b);ids[b.id]=1}});
      save(a);render();e.target.value='';
    };
    r.readAsText(f);
  };
  render();
})();
</script>'''

(S / 'ar' / 'bookings.html').write_text(
    head('قايمة الحجوزات',
         'صفحة خاصة بالعيادة لمتابعة الحجوزات وإعداد ملف الموعد.',
         MG_CSS, body=' class="mg"') + MG_BODY, encoding='utf-8')

print('wrote slots.js, schedule.html, bookings.html')
