import re, pathlib, glob

S = pathlib.Path('/downloads/site')
log = []

# ---------- 1. articles: unify external doctor references ----------
AR_PAT = [(r'الطبيب(?! المعالج)', 'الطبيب المعالج'),
          (r'الدكتور', 'الطبيب المعالج'),
          (r'دكتوره(?!\w)', 'الطبيب المعالج'),
          (r'(?<![ء-ي])طبيب(?! المعالج)', 'الطبيب المعالج')]
EN_PAT = [(r'\b(your|their|the|a) doctor\b', 'the treating physician'),
          (r'\bdoctors\b', 'physicians')]

for f in sorted(glob.glob(str(S / 'ar' / 'article-*.html'))):
    p = pathlib.Path(f); s = p.read_text(encoding='utf-8')
    # protect the doctor's own name/title
    s = s.replace('دكتورة أميرة', '@@NAME@@')
    o = s
    for pat, rep in AR_PAT:
        s, n = re.subn(pat, rep, s)
        if n:
            log.append((p.name, pat, rep, n))
    s = s.replace('@@NAME@@', 'دكتورة أميرة')
    if s != o:
        p.write_text(s, encoding='utf-8')

for f in sorted(glob.glob(str(S / 'en' / 'article-*.html'))):
    p = pathlib.Path(f); s = p.read_text(encoding='utf-8')
    o = s
    for pat, rep in EN_PAT:
        s, n = re.subn(pat, rep, s)
        if n:
            log.append((p.name, pat, rep, n))
    if s != o:
        p.write_text(s, encoding='utf-8')

print('article wording changes:')
for row in log:
    print('  ', row)

# ---------- 2. arabic pages: keep phone numbers LTR-clean ----------
def fix_node(t):
    # a sentence-final period straight after a long number is what flips to the left of the digits
    t = re.sub(r'(?<=\d)\.(?=\s*$)', '', t)
    # isolate long digit runs so they never reorder with neighbouring punctuation
    t = re.sub(r'(?<![\d>])(\d{5,})(?![\d<])', r'<span dir="ltr">\1</span>', t)
    return t

changed = []
for f in sorted(glob.glob(str(S / 'ar' / '*.html'))):
    p = pathlib.Path(f); s = p.read_text(encoding='utf-8')
    o = s
    s = re.sub(r'>([^<>]+)<', lambda m: '>' + fix_node(m.group(1)) + '<', s)
    if s != o:
        p.write_text(s, encoding='utf-8')
        changed.append(p.name)
print('arabic pages with number isolation:', len(changed))
print(' ', changed)
