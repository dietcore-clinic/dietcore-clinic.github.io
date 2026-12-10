# -*- coding: utf-8 -*-
import re, glob, os, io

CSS = """
<style>/* nav-unify 2026-12-09 */
.burger{display:none}
.mpanel{display:none}
@media(max-width:900px){
  .hd{flex-wrap:wrap}
  .hd .lo{order:1}
  .burger{order:2;display:inline-flex;flex-direction:column;justify-content:center;gap:5px;width:44px;height:44px;border:1px solid #eadfc9;border-radius:12px;background:#fff;cursor:pointer;padding:0 10px;margin-inline-start:auto}
  .burger span{display:block;height:2px;background:var(--navy);border-radius:2px;transition:transform .25s ease,opacity .2s ease}
  .burger[aria-expanded="true"] span:nth-child(1){transform:translateY(7px) rotate(45deg)}
  .burger[aria-expanded="true"] span:nth-child(2){opacity:0}
  .burger[aria-expanded="true"] span:nth-child(3){transform:translateY(-7px) rotate(-45deg)}
  .hd .pill{order:3}
  .mpanel{display:block;max-height:0;overflow:hidden;background:#fff;border-top:1px solid #efe6d3;transition:max-height .3s ease}
  .mpanel.open{max-height:76vh;overflow-y:auto;box-shadow:0 14px 26px #22332d14}
  .mpanel .w{padding:6px 22px 16px}
  .mpanel a{display:block;padding:13px 2px;font-weight:700;font-size:15.5px;color:var(--navy);border-bottom:1px solid #f2ebdc}
  .mpanel a.on{color:var(--dg)}
  .mpanel a.mpill{display:block;text-align:center;background:var(--gold);color:#fff;border:0;border-radius:40px;margin-top:14px;padding:13px 18px;font-size:14.5px}
}
.crumb{font-size:13px;color:#cfd8d2;margin:0 0 10px;display:flex;flex-wrap:wrap;gap:8px;justify-content:center;align-items:center}
.crumb a{color:#e9c9a8}.crumb a:hover{text-decoration:underline}
.crumb span.sep{opacity:.55}
.crumb .cur{color:#EBE2D0;font-weight:700}
.fsitemap{display:grid;grid-template-columns:repeat(4,1fr);gap:16px 26px;text-align:start;margin:22px 0 4px;padding-top:20px;border-top:1px solid #ffffff1f}
.fsitemap h4{color:#EBE2D0;font-size:14px;margin:0 0 8px;font-weight:700}
.fsitemap ul{list-style:none;margin:0;padding:0}
.fsitemap li{margin:0}
.fsitemap a{display:block;padding:3px 0;font-size:13.5px;color:#bfc9c3;line-height:1.5}
.fsitemap a:hover{color:#EBE2D0;text-decoration:underline}
@media(max-width:820px){.fsitemap{grid-template-columns:1fr 1fr;gap:14px 18px}}
</style>
"""

JS = """<script>/* nav-unify 2026-12-09 */(function(){var b=document.querySelector('.burger'),p=document.querySelector('.mpanel');if(!b||!p)return;
function set(o){p.classList.toggle('open',o);b.setAttribute('aria-expanded',o?'true':'false');}
b.addEventListener('click',function(e){e.preventDefault();set(!p.classList.contains('open'));});
p.addEventListener('click',function(e){if(e.target.closest('a'))set(false);});
document.addEventListener('keydown',function(e){if(e.key==='Escape')set(false);});})();</script>"""


def h1_of(s):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    if not m:
        return ''
    t = re.sub(r'<[^>]+>', '', m.group(1))
    return re.sub(r'\s+', ' ', t).strip()


def navitems(s):
    m = re.search(r'<nav>(.*?)</nav>', s, re.S)
    if not m:
        return []
    out = []
    for a in re.finditer(r'<a href="([^"]+)" class="([^"]*)">(.*?)</a>', m.group(1), re.S):
        out.append([a.group(1), a.group(2), a.group(3)])
    return out


def build(lang):
    files = sorted(glob.glob(lang + '/*.html'))
    pages = {}
    for f in files:
        s = io.open(f, encoding='utf-8').read()
        pages[os.path.basename(f)] = {'h1': h1_of(s), 'nav': navitems(s), 'src': s}
    ref = next((p for p in pages.values() if p['nav']), None)
    nav = ref['nav']
    labels = {href: lbl for href, cls, lbl in nav}
    groups = {
        'main': ['index.html', 'about.html', 'conditions.html', 'services.html', 'articles.html',
                 'faq.html', 'schedule.html', 'book.html', 'contact.html', 'privacy.html'],
        'cond': sorted([k for k in pages if k.startswith('condition-')]),
        'serv': sorted([k for k in pages if k.startswith('service-')]),
        'art': sorted([k for k in pages if k.startswith('article-')]),
    }
    fam = {'condition-': 'conditions.html', 'service-': 'services.html', 'article-': 'articles.html'}
    T = {
        'ar': {'pages': 'صفحات الموقع', 'cond': 'الحالات', 'serv': 'الخدمات', 'art': 'المقالات', 'menu': 'القائمة', 'home': 'الرئيسية'},
        'en': {'pages': 'Site pages', 'cond': 'Conditions', 'serv': 'Services', 'art': 'Articles', 'menu': 'Menu', 'home': 'Home'},
    }[lang]
    stats = []
    for name, p in pages.items():
        s = p['src']
        if not p['nav']:
            stats.append((name, 'skip-no-nav'))
            continue
        cur = name
        hstart = s.find('<header>')
        hend = s.find('</header>')
        if hstart < 0:
            stats.append((name, 'skip-no-header'))
            continue
        old_h = s[hstart:hend + 9]
        lo = re.search(r'<a class="lo".*?</a>', old_h, re.S)
        lo_html = lo.group(0) if lo else ''
        pill = re.search(r'<a class="pill"[^>]*>(.*?)</a>', old_h, re.S)
        pill_label = pill.group(1) if pill else labels.get('book.html', 'Book')
        pill_href = 'book.html'
        nav_html = ''.join('<a href="%s" class="%s">%s</a>' % (h, 'on' if h == cur else '', l) for h, c, l in nav)
        pill_a = '<a class="pill" href="' + pill_href + '">' + pill_label + '</a>'
        mpill_a = '<a class="pill mpill" href="' + pill_href + '">' + pill_label + '</a>'
        burger = ('<button class="burger" type="button" aria-label="' + T['menu'] +
                  '" aria-expanded="false" aria-controls="mpanel">'
                  '<span></span><span></span><span></span></button>')
        new_h = ('<header><div class="hd">' + lo_html +
                 '<nav>' + nav_html + '</nav>' + pill_a + burger +
                 '</div><div class="mpanel" id="mpanel"><div class="w">' + nav_html + mpill_a +
                 '</div></div></header>')
        s = s[:hstart] + new_h + s[hend + 9:]
        s = re.sub(r'<div class="mnav">.*?</div></div><script>.*?</script>', '', s, flags=re.S)
        s = re.sub(r'<div class="mnav">.*?</div></div>', '', s, flags=re.S)
        for pre, hub in fam.items():
            if name.startswith(pre):
                crumb = ('<div class="crumb"><a href="index.html">%s</a><span class="sep">›</span>'
                         '<a href="%s">%s</a><span class="sep">›</span><span class="cur">%s</span></div>'
                         % (labels.get('index.html', T['home']), hub, labels.get(hub, ''), p['h1']))
                s = s.replace('<div class="page"><div class="w"><h1>', '<div class="page"><div class="w">' + crumb + '<h1>', 1)
                break

        def col(title, keys):
            lis = ''.join('<li><a href="%s">%s</a></li>' % (k, pages[k]['h1'] or labels.get(k, k)) for k in keys if k in pages)
            return '<div><h4>%s</h4><ul>%s</ul></div>' % (title, lis)

        sm = ('<div class="fsitemap">' + col(T['pages'], groups['main']) + col(T['cond'], groups['cond']) +
              col(T['serv'], groups['serv']) + col(T['art'], groups['art']) + '</div>')
        if '<footer>' in s and 'fsitemap' not in s:
            s = s.replace('</footer>', sm + '</footer>', 1)
        if 'nav-unify 2026-12-09' not in s:
            s = s.replace('</head>', CSS + '</head>', 1)
            s = s.replace('</body>', JS + '</body>', 1)
        io.open(lang + '/' + name, 'w', encoding='utf-8').write(s)
        stats.append((name, 'ok'))
    return stats


if __name__ == '__main__':
    for lang in ('ar', 'en'):
        st = build(lang)
        print(lang, len([x for x in st if x[1] == 'ok']), 'updated;', [x for x in st if x[1] != 'ok'])
