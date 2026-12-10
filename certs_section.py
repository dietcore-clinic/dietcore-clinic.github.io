import re

CSS_OLD_START = '.certs{margin:34px 0 0'
NEW_CSS = (
 '.certs{margin:30px 0 0}'
 '.cg{display:flex;align-items:center;gap:12px;margin:32px 0 14px;font-size:14px;font-weight:700;color:#2F3D38}'
 '.cg:first-child{margin-top:0}'
 '.cg::before{content:"";width:26px;height:2px;background:#C17D45;flex:none}'
 '.cg::after{content:"";flex:1;height:1px;background:#e6ddcb}'
 '.cg-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}'
 '.cert-i{position:relative;display:flex;flex-direction:column;background:#fff;border:1px solid #eadfc9;'
 'border-radius:16px;padding:20px 22px;box-shadow:0 8px 22px #22332d0a;overflow:hidden}'
 '.cert-i::before{content:"";position:absolute;inset-inline-start:0;top:0;bottom:0;width:3px;background:#C17D45;opacity:.85}'
 '.cert-i .t{display:block;font-size:16.5px;line-height:1.6;font-weight:700;color:#22332d;margin:0 0 6px}'
 '.cert-i .o{display:block;font-size:14px;line-height:1.7;color:#6b7a73;margin-top:auto}'
 '@media(max-width:760px){.cg-grid{grid-template-columns:1fr;gap:14px}.cert-i{padding:17px 18px}.cg{margin:26px 0 12px}}')

LTR = 'style="unicode-bidi:isolate;display:inline-block"'
N = lambda d: f'<span dir="ltr" style="unicode-bidi:isolate">{d}</span>'

AR = [
 ('الماستر', [
   ('ماستر التغذية العلاجية — الأكاديمية الطبية العسكرية', f'<span dir="ltr" {LTR}>Master\'s in Clinical Nutrition — Military Medical Academy</span>'),
 ]),
 ('الدبلومات', [
   ('دبلومة التغذية العلاجية — جامعة المنصورة', f'<span dir="ltr" {LTR}>Clinical Nutrition Diploma — Mansoura University</span>'),
   ('دبلومة التغذية العلاجية — الجمعية الأمريكية للتعليم الطبي المستمر', f'<span dir="ltr" {LTR}>Clinical Nutrition Diploma — American Association of Continuing Medical Education</span>'),
   ('دبلومة إدارة المستشفيات — جامعة عين شمس', f'<span dir="ltr" {LTR}>Hospital Management Professional Diploma — Ain Shams University</span>'),
 ]),
 ('التدريب', [
   (f'دورة التغذية الأنبوبية والوريدية — مستشفى سرطان الأطفال {N("57357")}',
    f'<span dir="ltr" {LTR}>Enteral and Parenteral Nutrition — Children\'s Cancer Hospital Egypt 57357 · {N("26")} credit hours</span>'),
   ('تدريب عملي في التغذية العلاجية — <span dir="ltr" style="unicode-bidi:isolate">Better Life Clinics</span>',
    f'<span dir="ltr" {LTR}>Practical Training in Clinical Nutrition — Better Life Clinics</span>'),
 ]),
 ('المؤتمر', [
   ('حضور القمة العلمية المشتركة الأولى — <span dir="ltr" style="unicode-bidi:isolate">EASHTN</span> و<span dir="ltr" style="unicode-bidi:isolate">ENHCA</span>',
    '<span dir="ltr" style="unicode-bidi:isolate;display:inline-block">(Beating Obesity: Is It Possible?)</span>'),
 ]),
]
EN = [
 ("Master's", [
   ("Master's in Clinical Nutrition — Military Medical Academy", ''),
 ]),
 ('Diplomas', [
   ('Clinical Nutrition Diploma — Mansoura University', ''),
   ('Clinical Nutrition Diploma — American Association of Continuing Medical Education', ''),
   ('Hospital Management Professional Diploma — Ain Shams University', ''),
 ]),
 ('Training', [
   ("Enteral and Parenteral Nutrition Course — Children's Cancer Hospital Egypt 57357", '26 credit hours'),
   ('Practical Training in Clinical Nutrition — Better Life Clinics', ''),
 ]),
 ('Conference', [
   ('Attendance, EASHTN &amp; ENHCA First Joint Summit', '"Beating Obesity: Is It Possible?"'),
 ]),
]

for lang, groups in (('ar', AR), ('en', EN)):
    p = f'{lang}/about.html'
    s = open(p, encoding='utf-8').read()
    i = s.find(CSS_OLD_START); j = s.find('</style>', i)
    assert i > 0 and j > i, lang
    s = s[:i] + NEW_CSS + s[j:]
    a = s.find('<div class="certs">'); b = s.find('</div></div></section>', a)
    assert a > 0 and b > a, lang
    out, n = '', 0
    for label, items in groups:
        out += f'<div class="cg">{label}</div><div class="cg-grid">'
        for t, o in items:
            out += ('<div class="cert-i"><span class="t">' + t + '</span>'
                    + (f'<span class="o">{o}</span>' if o else '') + '</div>')
            n += 1
        out += '</div>'
    s = s[:a] + '<div class="certs">' + out + s[b:]
    open(p, 'w', encoding='utf-8').write(s)
    print(lang, 'cards:', n)

# trim the bio paragraph that repeated the credentials
for lang, old in (
    ('ar', '<p><b>المؤهلات:</b> دبلوم التغذية العلاجية من جامعة المنصورة، وماجستير في التغذية العلاجية من الأكاديمية الطبية العسكرية.</p>'),
    ('en', '<p><b>Qualifications:</b> a diploma in clinical nutrition from Mansoura University and an MSc in Clinical Nutrition from the Military Medical Academy.</p>'),
):
    p = f'{lang}/about.html'
    s = open(p, encoding='utf-8').read()
    print(lang, 'bio sentence found:', s.count(old))
