import re, pathlib, sys, types

SITE = pathlib.Path('/downloads/site')
sys.path.insert(0, str(SITE))

# load the existing generator's helpers without running its main()
src = (SITE / 'conds_pages.py').read_text(encoding='utf-8')
src = re.sub(r'\nmain\(\)\s*$', '\n', src)
CP = types.ModuleType('cp')
CP.__dict__['__file__'] = str(SITE / 'conds_pages.py')
exec(compile(src, 'conds_pages.py', 'exec'), CP.__dict__)

NEW = [
    ('pregnancy-breastfeeding', '/downloads/ar-cond-12-pregnancy.md', '/downloads/en-cond-12-pregnancy.md'),
    ('athletes',               '/downloads/ar-cond-13-athletes.md',  '/downloads/en-cond-13-athletes.md'),
    ('older-adults',           '/downloads/ar-cond-14-older-adults.md','/downloads/en-cond-14-older-adults.md'),
    ('eating-disorders',       '/downloads/ar-cond-15-eating-disorders.md','/downloads/en-cond-15-eating-disorders.md'),
    ('ibs',                    '/downloads/ar-cond-11-ibs.md',        '/downloads/en-cond-11-ibs.md'),
]

def main():
    todo = [(s, a, e) for s, a, e in NEW if pathlib.Path(a).exists() and pathlib.Path(e).exists()]
    missing = [s for s, a, e in NEW if not (pathlib.Path(a).exists() and pathlib.Path(e).exists())]
    print('building:', [t[0] for t in todo], 'missing:', missing)
    pages = {}
    for slug, ar_p, en_p in todo:
        for lang, p in (('ar', ar_p), ('en', en_p)):
            title, intro, body, srcs = CP.AMD.parse(p)
            s = CP.build(lang, title, intro, body, srcs, slug)
            (SITE / lang / f'condition-{slug}.html').write_text(s, encoding='utf-8')
            pages.setdefault(slug, {})[lang] = (title, intro, len(body), len(srcs))
            print(f'  {lang}/condition-{slug}.html  title={title}  blocks={len(body)} sources={len(srcs)}')

    for lang in ('ar', 'en'):
        f = SITE / lang / 'conditions.html'
        s = f.read_text(encoding='utf-8')
        more = CP.CTA[lang]['more']
        new_cards = ''
        for slug, _, _ in todo:
            if f'href="condition-{slug}.html"' in s:
                continue
            title, intro = pages[slug][lang][0], pages[slug][lang][1]
            new_cards += (f'<a class="c" href="condition-{slug}.html"><h3>{title}</h3>'
                          f'<p>{CP.trim(re.sub("<[^>]+>", "", intro))}</p>'
                          f'<b style="color:var(--gold)">{more} ›</b></a>')
        if not new_cards:
            print(f'{lang}/conditions.html unchanged')
            continue
        anchor = f'<a class="c" href="condition-oncology.html">'
        assert s.count(anchor) == 1, (lang, s.count(anchor))
        s = s.replace(anchor, new_cards + anchor)
        f.write_text(s, encoding='utf-8')
        print(lang + "/conditions.html: added " + str(new_cards.count(chr(60)+"a class=")) + " card(s)")

main()
