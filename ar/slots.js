/* ===== إعدادات المواعيد — التعديل هنا فقط =====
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

/* ===== قراءة المواعيد من سكربت الحجز (تقويمها + المحجوزات) ===== */
window.DC.endpoint = "https://script.google.com/macros/s/AKfycbwDWOx9wAi_YvdPPgOHfB3sczJOhynPMHsvVUEPiuy_NuTtbJ87myvEooQvmmoTK16S/exec";
(function () {
  var seq = 0;
  function jsonp(params, cb, ms) {
    if (!window.DC.endpoint) { cb(null); return; }
    var name = 'dcCB' + (++seq) + Date.now();
    var done = false, s = document.createElement('script'), tm;
    function fin(o) {
      if (done) return; done = true;
      clearTimeout(tm);
      try { delete window[name]; } catch (e) { window[name] = undefined; }
      if (s.parentNode) s.parentNode.removeChild(s);
      cb(o);
    }
    tm = setTimeout(function () { fin(null); }, ms || 6000);
    window[name] = function (o) { fin(o); };
    var q = ['callback=' + name, '_=' + Date.now()];
    for (var k in params) { if (Object.prototype.hasOwnProperty.call(params, k)) q.push(encodeURIComponent(k) + '=' + encodeURIComponent(params[k])); }
    s.src = window.DC.endpoint + '?' + q.join('&');
    s.onerror = function () { fin(null); };
    document.head.appendChild(s);
  }
  window.dcRefCheck = function (ref, cb) {
    jsonp({ refCheck: ref }, function (res) { cb(res); }, 6000);
  };
  window.dcRemoteSlots = function (cb) {
    jsonp({}, function (res) {
      if (!res || !res.ok || !res.slots) { cb(null); return; }
      cb(res.slots.map(function (x) { return { t: new Date(x.iso).getTime(), k: x.key }; }));
    });
  };
  window.dcCheckSlot = function (iso, cb) {
    jsonp({ check: 1, slotIso: iso }, cb, 4000);
  };
})();
