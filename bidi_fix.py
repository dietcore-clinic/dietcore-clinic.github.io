"""Arabic bidi cleanup for the site's Arabic pages.

Run after any page is (re)generated: python3 bidi_fix.py
- wraps long digit runs (5+) in <span dir="ltr"> so numbers never reorder with
  neighbouring punctuation;
- drops a sentence-final period that sits straight after such a number, which is
  what makes the number look like it starts with a dot;
- never touches <style>, <script> or JSON-LD blocks.
"""
import re, pathlib, glob

S = pathlib.Path('/downloads/site')
PROT = re.compile(r'(<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>)', re.S)


def fix_text(t):
    t = re.sub(r'(?<=\d)\.(?=\s*$)', '', t)
    t = re.sub(r'(?<![\d>])(\d{5,})(?![\d<])', r'<span dir="ltr">\1</span>', t)
    return t


def main():
    changed = []
    for f in sorted(glob.glob(str(S / 'ar' / '*.html'))):
        p = pathlib.Path(f)
        s = p.read_text(encoding='utf-8')
        o = s
        while True:
            t = re.sub(r'<span dir="ltr"><span dir="ltr">(\d+)</span></span>', r'<span dir="ltr">\1</span>', s)
            if t == s:
                break
            s = t
        parts = PROT.split(s)
        out = []
        for i, seg in enumerate(parts):
            if i % 2 == 1:
                out.append(seg)
            else:
                seg = re.sub(r'>([^<>]+)<', lambda m: '>' + fix_text(m.group(1)) + '<', seg)
                seg = re.sub(r'(<span dir="ltr">\d{5,}</span>)\.', r'\1', seg)
                out.append(seg)
        s = ''.join(out)
        if s != o:
            p.write_text(s, encoding='utf-8')
            changed.append(p.name)
    print('bidi cleanup:', len(changed), 'pages')


if __name__ == '__main__':
    main()
