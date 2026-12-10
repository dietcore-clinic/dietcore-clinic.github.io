import os, re, pathlib, urllib.parse, html

SITE = pathlib.Path('/downloads/site')
WA = '201064729530'
BASE = 'https://dietcore-clinic.github.io'

import sys
sys.path.insert(0, str(SITE))
import arts_md as AMD

CONDS = [
    ('obesity',      '/downloads/ar-cond-01-obesity-fe963c4d.md',      '/downloads/en-cond-01-obesity-26d4e72e.md'),
    ('underweight',  '/downloads/ar-cond-02-underweight-14fbef4e.md',  '/downloads/en-cond-02-underweight-a523b95f.md'),
    ('type2-diabetes','/downloads/ar-cond-03-type2-diabetes-54d29588.md','/downloads/en-cond-03-type2-diabetes-9eaee050.md'),
    ('hypertension', '/downloads/ar-cond-04-hypertension-48fe4cd2.md', '/downloads/en-cond-04-hypertension-7be168d4.md'),
    ('cholesterol',  '/downloads/ar-cond-05-cholesterol-50044c2b.md',  '/downloads/en-cond-05-cholesterol-e3e41c9a.md'),
    ('pcos',         '/downloads/ar-cond-06-pcos-e2030aaa.md',         '/downloads/en-cond-06-pcos-97f92d4b.md'),
    ('hypothyroidism','/downloads/ar-cond-07-hypothyroidism-e262796d.md','/downloads/en-cond-07-hypothyroidism-e1329830.md'),
    ('fatty-liver',  '/downloads/ar-cond-08-fatty-liver-0886c748.md',  '/downloads/en-cond-08-fatty-liver-14606ad9.md'),
    ('ckd',          '/downloads/ar-cond-09-ckd-0923073e.md',          '/downloads/en-cond-09-ckd-e17accd8.md'),
    ('children',     '/downloads/ar-cond-10-children-31919866.md',     '/downloads/en-cond-10-children-fd3eb808.md'),
]

TPL_TITLE = {
    'ar': 'القولون العصبي: ما يناسب الأمعاء وما يُفضَّل تجنّبه',
    'en': 'Irritable bowel syndrome: what suits the gut and what is better avoided',
}
CTA = {
    'ar': dict(text='للحجز والاستفسار عبر الواتساب',
               msg=lambda t: f'السلام عليكم دكتورة أميرة، اطلعت على صفحة {t} في موقع دايت كور، وأرغب في الاستفسار عن المتابعة.',
               src='المصادر', more='للمزيد'),
    'en': dict(text='Booking & Inquiries via WhatsApp',
               msg=lambda t: f'Hello Dr. Amira, I read the {t} page on the Diet Core website and would like to ask about follow-up.',
               src='Sources', more='Learn more'),
}


def wa(m):
    return f'https://wa.me/{WA}?text=' + urllib.parse.quote(m)


def render_body(body):
    out, inl = '', False
    for kind, x in body:
        if kind != 'li' and inl:
            out += '</ul>'
            inl = False
        if kind == 'li':
            if not inl:
                out += '<ul>'
                inl = True
            out += f'<li>{x}</li>'
        elif kind == 'h':
            out += f'<h3>{x}</h3>'
        elif kind == 'w':
            out += f'<p class="ph"><b>{x}</b></p>'
        else:
            out += f'<p>{x}</p>'
    if inl:
        out += '</ul>'
    return out


def build(lang, title, intro, body, src, slug):
    c = CTA[lang]
    tpl = (SITE / lang / 'article-ibs.html').read_text(encoding='utf-8')
    old = TPL_TITLE[lang]
    assert tpl.count(old) == 3, (lang, tpl.count(old))
    s = tpl.replace(old, title)

    i = s.find('<section><div class="w" style="max-width:780px">')
    j = s.find('<section class="cta">')
    assert i > 0 and j > i
    sl = ''.join((f'<li><a href="{u}" dir="ltr" style="color:var(--gold)">{n}</a></li>' if u else f'<li dir="auto">{n}</li>')
                 for n, u in src)
    sec = ('<section><div class="w" style="max-width:780px">'
           f'<p style="font-size:19px">{intro}</p>{render_body(body)}'
           f'<p><a class="btn" href="{wa(c["msg"](title))}">{c["text"]}</a></p>'
           f'<h3>{c["src"]}</h3><ul style="font-size:14px">{sl}</ul></div></section>')
    s = s[:i] + sec + s[j:]

    # nav: these are condition pages
    assert s.count('<a href="articles.html" class="on">') == 2
    assert s.count('<a href="conditions.html" class="">') == 2
    s = s.replace('<a href="articles.html" class="on">', '<a href="articles.html" class="">')
    s = s.replace('<a href="conditions.html" class="">', '<a href="conditions.html" class="on">')
    # language switch points at the other language's conditions list, like the existing condition pages
    s = s.replace(f'../{lang}/articles.html', f'../{lang}/conditions.html')
    other = 'en' if lang == 'ar' else 'ar'
    s = s.replace(f'../{other}/articles.html', f'../{other}/conditions.html')
    # hreflang alternates still point at the template article: retarget them at this page
    s = s.replace('article-ibs.html', f'condition-{slug}.html')
    return s


def trim(t, n=110):
    t = t[:n]
    k = t.rfind(' ')
    if k > 40:
        t = t[:k]
    t = t.rstrip('،,.;: ').rstrip('…')
    parts = t.split(' ')
    while parts and len(parts[-1]) <= 2:
        parts.pop()
    return ' '.join(parts).rstrip('،,.;: ') + '...'


def main():
    pages = {}
    for slug, ar_p, en_p in CONDS:
        for lang, p in (('ar', ar_p), ('en', en_p)):
            title, intro, body, src = AMD.parse(p)
            s = build(lang, title, intro, body, src, slug)
            (SITE / lang / f'condition-{slug}.html').write_text(s, encoding='utf-8')
            pages.setdefault(slug, {})[lang] = (title, intro, len(body), len(src))
            print(f'{lang}/condition-{slug}.html  title={title}  blocks={len(body)} sources={len(src)}')

    # ---- conditions.html cards: the ten in order, then the two existing cards with no new page
    for lang in ('ar', 'en'):
        f = SITE / lang / 'conditions.html'
        s = f.read_text(encoding='utf-8')
        more = CTA[lang]['more']
        keep = []
        for slug in ('oncology', 'nutrition-support'):
            m = re.search(rf'<a class="c" href="condition-{slug}\.html">.*?</a>', s)
            assert m, (lang, slug)
            keep.append(m.group(0))
        cards = ''.join(
            f'<a class="c" href="condition-{slug}.html"><h3>{pages[slug][lang][0]}</h3>'
            f'<p>{trim(re.sub("<[^>]+>", "", pages[slug][lang][1]))}</p>'
            f'<b style="color:var(--gold)">{more} ›</b></a>'
            for slug, _, _ in CONDS) + ''.join(keep)
        s2, n = re.subn(r'(<div class="w"><p>[^<]*</p><div class="g">)(.*?)(</div></div></section>)',
                        lambda m: m.group(1) + cards + m.group(3), s, count=1, flags=re.S)
        assert n == 1, lang
        f.write_text(s2, encoding='utf-8')
        print(f'{lang}/conditions.html cards updated')

    # ---- old single diabetes page becomes a pointer to the new type 2 page
    for lang in ('ar', 'en'):
        old = SITE / lang / 'condition-diabetes.html'
        if old.exists():
            label = {'ar': 'صفحة السكري', 'en': 'Diabetes page'}[lang]
            title = {'ar': 'السكري', 'en': 'Diabetes'}[lang]
            old.write_text(
                '<!doctype html><html lang="%s" dir="%s"><head><meta charset="utf-8">'
                '<meta name="robots" content="noindex,nofollow">'
                '<meta http-equiv="refresh" content="0; url=condition-type2-diabetes.html">'
                '<link rel="canonical" href="%s/%s/condition-type2-diabetes.html">'
                '<title>%s</title></head><body><p><a href="condition-type2-diabetes.html">%s</a></p></body></html>'
                % (lang, 'rtl' if lang == 'ar' else 'ltr', BASE, lang, title, label), encoding='utf-8')
            print(f'{lang}/condition-diabetes.html -> redirect')


main()
