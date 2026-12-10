import os, re, html

FILES = {
 'ar': [('ibs','/downloads/ar-01-ibs-cf3ffce9.md'),
        ('insulin-resistance','/downloads/ar-02-insulin-resistance-121b574c.md'),
        ('pregnancy','/downloads/ar-03-pregnancy-73f136d0.md'),
        ('emotional-eating','/downloads/ar-04-emotional-eating-cfadb9cc.md'),
        ('intermittent-fasting','/downloads/ar-05-intermittent-fasting-e92989f4.md')],
 'en': [('ibs','/downloads/en-01-ibs-07736c56.md'),
        ('insulin-resistance','/downloads/en-02-insulin-resistance-b1bae217.md'),
        ('pregnancy','/downloads/en-03-pregnancy-f9e753b4.md'),
        ('emotional-eating','/downloads/en-04-emotional-eating-adb8da21.md'),
        ('intermittent-fasting','/downloads/en-05-intermittent-fasting-bfe5d9c3.md')],
}

SRC_HEAD = re.compile(r'^(?:#+\s*)?(?:المصادر|المصدر|Sources?|References?)\s*[:：]?\s*$', re.I)
BULLET = re.compile(r'^([-*•]|[0-9]+[.)])\s+')
WARN = re.compile(r'^(معلومات عامة|General information)', re.I)


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)', r'<i>\1</i>', t)
    t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)',
               lambda m: '<a href="%s" target="_blank" rel="noopener">%s</a>' % (m.group(2), m.group(1)), t)
    return t


def _src_from_text(t):
    out = []
    links = re.findall(r'\[([^\]]+)\]\(([^)\s]+)\)', t)
    if links:
        for name, url in links:
            out.append((html.escape(name, quote=False), url))
        return out
    for part in re.split(r'[;؛]|\s\|\s', t):
        part = part.strip(' .')
        if not part:
            continue
        m = re.match(r'(.+?)\s*(https?://\S+)$', part)
        if m:
            out.append((html.escape(m.group(1).strip(), quote=False), m.group(2)))
        else:
            out.append((html.escape(part, quote=False), ''))
    return out


def parse(path):
    raw = open(path, encoding='utf-8').read().replace('\r', '')
    lines = raw.split('\n')
    title = ''
    idx = 0
    while idx < len(lines) and not lines[idx].strip():
        idx += 1
    if idx < len(lines):
        title = lines[idx].strip().lstrip('#').strip()
        idx += 1
    body, src = [], []
    para, items = [], []
    in_src = False

    def flushp():
        if items:
            for it in items:
                body.append(('li', inline(it)))
            del items[:]
        if para:
            t = ' '.join(para).strip()
            del para[:]
            if t:
                body.append(('p', inline(t)))

    for s0 in lines[idx:]:
        st = s0.strip()
        if in_src:
            if st:
                src.extend(_src_from_text(BULLET.sub('', st)))
            continue
        if not st:
            flushp()
            continue
        if SRC_HEAD.match(st):
            flushp()
            in_src = True
            continue
        if st.startswith('#'):
            flushp()
            body.append(('h', inline(st.lstrip('#').strip())))
            continue
        if BULLET.match(st):
            if para:
                flushp()
            items.append(BULLET.sub('', st))
            continue
        para.append(st)
    flushp()

    for k, (kind, x) in enumerate(body):
        if kind == 'p' and WARN.match(re.sub('<[^>]+>', '', x)):
            body[k] = ('w', x)

    intro = ''
    for k, (kind, x) in enumerate(body):
        if kind == 'p':
            intro = re.sub('<[^>]+>', '', x)
            body.pop(k)
            break
    return title, intro, body, src


def load():
    out = {}
    for lang, pairs in FILES.items():
        items = []
        for key, path in pairs:
            if not os.path.exists(path):
                continue
            title, intro, body, src = parse(path)
            if title:
                items.append((key, title, intro, body, src))
        out[lang] = items
    return out
