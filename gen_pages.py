#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Phase A pages: privacy, FAQ, six service pages (AR+EN), sitemap, robots, hreflang, schema, footer links.
Run AFTER gen.py / gen_booking.py / gen_intake.py.
"""
import re, json, pathlib

S = pathlib.Path('/downloads/site')
SITE = 'https://dietcore-clinic.github.io'

def chrome(lang, fname):
    src = (S / lang / 'book.html').read_text(encoding='utf-8')
    style = re.search(r'<style>.*?</style>', src, re.S).group(0)
    top = src[src.index('<div class="lg">'):src.index('<div class="page">')]
    bottom = src[src.index('<section class="cta">'):]
    top = top.replace('../ar/book.html', '../ar/' + fname).replace('../en/book.html', '../en/' + fname)
    return style, top, bottom

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Noto+Naskh+Arabic:wght@400;600;700'
         '&family=Noto+Sans+Arabic:wght@400;600;700&display=swap" rel="stylesheet">')

def head(lang, fname, title, desc, style, extra=''):
    d = 'rtl' if lang == 'ar' else 'ltr'
    alts = ''
    if (S / ('en' if lang == 'ar' else 'ar') / fname).exists():
        other = 'en' if lang == 'ar' else 'ar'
        alts = (f'<link rel="alternate" hreflang="{lang}" href="{SITE}/{lang}/{fname}">'
                f'<link rel="alternate" hreflang="{other}" href="{SITE}/{other}/{fname}">'
                f'<link rel="alternate" hreflang="x-default" href="{SITE}/ar/{fname}">')
    return ('<!doctype html><html lang="%s" dir="%s"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="robots" content="noindex,nofollow">'
            '<title>%s</title><meta name="description" content="%s">'
            '<meta property="og:type" content="website"><meta property="og:title" content="%s">'
            '<meta property="og:description" content="%s">'
            '<meta property="og:image" content="%s/og.png">'
            '<meta property="og:locale" content="%s">'
            % (lang, d, title, desc, title, desc, SITE, 'ar_EG' if lang == 'ar' else 'en_US')
            + alts + FONTS + style + extra + '</head><body>')

def page(lang, fname, title, desc, body, extra=''):
    style, top, bottom = chrome(lang, fname)
    return head(lang, fname, title, desc, style, extra) + top + body + bottom

def hero(t):
    return f'<div class="page"><div class="w"><h1>{t}</h1></div></div>'

def sec(inner):
    return f'<section><div class="w" style="max-width:820px">{inner}</div></section>'

def cta(lang):
    a = 'للحجز والاستفسار عبر الواتساب' if lang == 'ar' else 'Booking &amp; Inquiries via WhatsApp'
    return (f'<div class="c" style="margin:26px 0 0"><p style="margin:0 0 12px">'
            + ('ابدأوا بالتواصل عبر الواتساب: الرسالة الأولى تقتصر على الاسم والسن والموعد المناسب، وتُناقش التفاصيل الطبية والتحاليل في المكالمة.'
               if lang == 'ar' else
               'Start on WhatsApp: the first message is only your name, age and preferred time. Medical details and test results are discussed in the call.')
            + '</p><p style="margin:0"><a class="btn" href="book.html">' + a + '</a></p></div>')

# ------------------------------------------------------------------ content
SERVICES = [
    dict(slug='service-first-consultation.html',
         ar_t='الاستشارة الأولى أونلاين', en_t='First online consultation',
         ar_d='جلسة أولى لتقييم الحالة مع أخصائي التغذية العلاجية، تُعقد أونلاين بالفيديو أو الهاتف.',
         en_d='A first session to assess your case with the therapeutic nutrition specialist, held online by video or phone.',
         ar_b='''<h2>ما هي الاستشارة الأولى؟</h2>
<p>جلسة أولى لتقييم الحالة مع أخصائي التغذية العلاجية، تُعقد أونلاين بالفيديو أو الهاتف، وتُبنى عليها الخطة الغذائية والمتابعة.</p>
<h2>لمن تُناسب؟</h2>
<ul><li>من يبدأ متابعة غذائية لأول مرة.</li><li>من لديه تحاليل أو أدوية أو حالة مزمنة تحتاج مراجعة قبل وضع الخطة.</li><li>من يريد تقييمًا هادئًا لأهداف واقعية قبل الالتزام ببرنامج.</li></ul>
<h2>كيف تسير الجلسة؟</h2>
<ol><li>رسالة أولى عبر الواتساب: الاسم والسن والموعد المناسب فقط.</li><li>تحديد مكالمة فيديو أو هاتفية، وتُناقش فيها التفاصيل الطبية والتحاليل والأدوية والنمط الغذائي الحالي.</li><li>بعد المكالمة تُرسل خطة غذائية مكتوبة ومفصلة تناسب الحالة.</li></ol>
<h2>ماذا تحصلون عليه؟</h2>
<ul><li>تقييم للحالة الحالية ووضع أهداف واضحة.</li><li>خطة غذائية مكتوبة، لا قائمة عامة جاهزة.</li><li>خط أساس للمتابعة الأسبوعية بعد ذلك.</li></ul>
<p style="font-size:14.5px;color:#7b8981">الخطة تُحدَّد لكل حالة على حدة أثناء المتابعة، ولا تُعطى وعود بنتائج محددة.</p>''',
         en_b='''<h2>What is the first consultation?</h2>
<p>A first session to assess your case with the therapeutic nutrition specialist, held online by video or phone. The meal plan and follow-up are built on it.</p>
<h2>Who is it for?</h2>
<ul><li>Anyone starting nutrition follow-up for the first time.</li><li>Anyone with test results, medication or a chronic condition that should be reviewed before a plan is set.</li><li>Anyone who wants a calm assessment of realistic goals before committing to a programme.</li></ul>
<h2>How it runs</h2>
<ol><li>A first WhatsApp message: name, age and preferred time only.</li><li>A video or phone call to discuss medical details, test results, medication and current eating pattern.</li><li>After the call, a written, detailed meal plan that fits the case.</li></ol>
<h2>What you get</h2>
<ul><li>An assessment of the current situation and clear goals.</li><li>A written meal plan, not a generic ready-made list.</li><li>A starting point for the weekly follow-up that follows.</li></ul>
<p style="font-size:14.5px;color:#7b8981">The plan is set for each case during follow-up. No specific results are promised.</p>'''),

    dict(slug='service-meal-plan.html',
         ar_t='خطة غذائية مكتوبة بعد الجلسة', en_t='A written meal plan after the session',
         ar_d='خطة غذائية مكتوبة ومفصلة تُرسل بعد المكالمة، تراعي الحالة الصحية والتحاليل والأدوية والميزانية.',
         en_d='A written, detailed meal plan sent after the call, taking into account your health condition, test results, medication and budget.',
         ar_b='''<h2>ما هي الخطة الغذائية؟</h2>
<p>خطة غذائية مكتوبة ومفصلة تُرسل بعد المكالمة، وتراعي الحالة الصحية والتحاليل والأدوية والميزانية، وتُبنى على ما يُناقش في الجلسة.</p>
<h2>ماذا تراعي؟</h2>
<ul><li>الحالة الصحية والتحاليل والأدوية الحالية.</li><li>الأطعمة المتاحة والميزانية، بدون قوائم مستحيلة التنفيذ.</li><li>نمط اليوم والوجبات المعتادة، حتى تكون الخطة قابلة للاستمرار.</li></ul>
<h2>كيف تُعدَّل؟</h2>
<p>تُراجع الخطة دوريًا أثناء المتابعة، وتُعدَّل التوصيات بحسب ما يظهر من وزن أو تحاليل أو تغيّر في الحالة أو الأدوية.</p>
<h2>ما ليست عليه الخطة</h2>
<ul><li>ليست قائمة عامة تُرسل لأي شخص.</li><li>ليست بديلًا عن تشخيص أو علاج طبي.</li><li>لا تعتمد على مكمّلات أو منتجات للبيع.</li></ul>''',
         en_b='''<h2>What is the meal plan?</h2>
<p>A written, detailed meal plan sent after the call. It takes your health condition, test results, medication and budget into account, and is built on what is discussed in the session.</p>
<h2>What it accounts for</h2>
<ul><li>Your health condition, test results and current medication.</li><li>The food available to you and your budget, with no impossible lists.</li><li>Your daily pattern and usual meals, so the plan can actually be kept.</li></ul>
<h2>How it is adjusted</h2>
<p>The plan is reviewed during follow-up, and recommendations are adjusted according to weight, new test results, changes in your condition or medication.</p>
<h2>What it is not</h2>
<ul><li>Not a generic list sent to everyone.</li><li>Not a substitute for medical diagnosis or treatment.</li><li>It does not rely on supplements or products for sale.</li></ul>'''),

    dict(slug='service-weekly-followup.html',
         ar_t='المتابعة الأسبوعية', en_t='Weekly follow-up',
         ar_d='مراجعة الوزن والوجبات مع أخصائي التغذية العلاجية بشكل دوري، مع تعديل التوصيات.',
         en_d='Regular review of weight and meals with the therapeutic nutrition specialist, with recommendations adjusted along the way.',
         ar_b='''<h2>ما هي المتابعة الأسبوعية؟</h2>
<p>مراجعة دورية للوزن والوجبات مع أخصائي التغذية العلاجية، هدفها تثبيت ما تحقّق وتعديل ما يحتاج تعديلًا بدل ترك الخطة وحدها.</p>
<h2>ماذا تشمل؟</h2>
<ul><li>مراجعة الوزن والوجبات مع الأخصائي.</li><li>مناقشة ما يعوق الالتزام: السفر، العمل، المناسبات، الأكل خارج المنزل.</li><li>تعديل التوصيات خطوة بخطوة.</li></ul>
<h2>كيف تُدار؟</h2>
<p>أونلاين عبر الواتساب، بنفس قناة التواصل التي بدأت منها المتابعة، وبتوقيت يناسب الحالة.</p>''',
         en_b='''<h2>What is weekly follow-up?</h2>
<p>A regular review of weight and meals with the therapeutic nutrition specialist. Its purpose is to consolidate what is working and adjust what is not, instead of leaving the plan on its own.</p>
<h2>What it covers</h2>
<ul><li>Reviewing weight and meals with the specialist.</li><li>Discussing what gets in the way: travel, work, occasions, eating out.</li><li>Adjusting recommendations step by step.</li></ul>
<h2>How it runs</h2>
<p>Online on WhatsApp, on the same channel the follow-up started on, at a pace that suits the case.</p>'''),

    dict(slug='service-plan-review.html',
         ar_t='تعديل الخطة والتوصيات', en_t='Plan and recommendation review',
         ar_d='تعديل الخطة الغذائية والتوصيات أثناء المتابعة بحسب الوزن والتحاليل والأدوية والظروف.',
         en_d='Adjusting the meal plan and recommendations during follow-up according to weight, test results, medication and circumstances.',
         ar_b='''<h2>لماذا تُعدَّل الخطة؟</h2>
<p>الخطة الغذائية ليست نصًا ثابتًا. تُعدَّل أثناء المتابعة بحسب ما يظهر من وزن أو تحاليل أو أدوية جديدة أو تغيّر في الظروف اليومية.</p>
<h2>متى يُراجع التعديل؟</h2>
<ul><li>عند ثبات الوزن أو تغيّره بشكل غير متوقع.</li><li>عند ظهور تحاليل جديدة أو تغيّر في الأدوية.</li><li>عند تغيّر النمط: سفر، عمل، صيام، مناسبات.</li><li>عندما تصبح بعض الوجبات غير قابلة للاستمرار.</li></ul>
<h2>كيف يتم؟</h2>
<p>مراجعة مع الأخصائي عبر الواتساب، ثم تعديل التوصيات في الخطة بما يناسب الحالة في تلك المرحلة.</p>''',
         en_b='''<h2>Why the plan gets adjusted</h2>
<p>A meal plan is not a fixed text. It is adjusted during follow-up according to weight, new test results, new medication or changes in daily circumstances.</p>
<h2>When a review is due</h2>
<ul><li>When weight stalls or changes unexpectedly.</li><li>When new test results arrive or medication changes.</li><li>When the pattern changes: travel, work, fasting, occasions.</li><li>When parts of the plan stop being sustainable.</li></ul>
<h2>How it happens</h2>
<p>A review with the specialist on WhatsApp, then the recommendations in the plan are adjusted to suit the case at that stage.</p>'''),

    dict(slug='service-nutrition-guidance.html',
         ar_t='التوعية الغذائية الموثّقة', en_t='Evidence-based nutrition guidance',
         ar_d='إرشادات غذائية لكل حالة، موثّقة بمصادرها، بعيدًا عن الوعود والإعلانات.',
         en_d='Nutrition guidance for each condition, with its sources, away from promises and advertising.',
         ar_b='''<h2>ما هي التوعية الغذائية الموثّقة؟</h2>
<p>إرشادات غذائية مكتوبة لكل حالة، موثّقة بمصادرها، وتُستخدم إلى جانب الخطة الغذائية حتى يكون القرار اليومي واضحًا.</p>
<h2>ماذا تتضمن؟</h2>
<ul><li>شرح مبسّط لما يناسب الحالة وما يحتاج حذرًا.</li><li>مصادر مذكورة مع كل إرشاد، في المقالات وفي المتابعة.</li><li>محتوى توعوي بلا وعود بالشفاء وبلا منتجات أو مكمّلات للبيع.</li></ul>
<h2>أين تجدونها؟</h2>
<p>في <a href="articles.html" style="color:var(--gold)">المقالات</a>، وفي الإرشادات التي تُرسل مع الخطة.</p>''',
         en_b='''<h2>What is evidence-based guidance?</h2>
<p>Written nutrition guidance for each condition, with its sources, used alongside the meal plan so day-to-day decisions are clear.</p>
<h2>What it includes</h2>
<ul><li>A plain explanation of what suits the condition and what needs care.</li><li>Sources named with each piece of guidance, in the articles and in follow-up.</li><li>Educational content with no promises of a cure and no products or supplements for sale.</li></ul>
<h2>Where to find it</h2>
<p>In the <a href="articles.html" style="color:var(--gold)">articles</a>, and in the guidance sent with the plan.</p>'''),

    dict(slug='service-video-or-phone.html',
         ar_t='الاستشارة بالفيديو أو الهاتف لجميع الدول العربية', en_t='Consultation by video or phone, across the Arab world',
         ar_d='استشارة ومتابعة تغذية علاجية أونلاين بالفيديو أو الهاتف لجميع الدول العربية، والمواعيد بتوقيت القاهرة.',
         en_d='Online therapeutic nutrition consultation and follow-up by video or phone across the Arab world. Appointments are in Cairo time.',
         ar_b='''<h2>الاستشارة أونلاين</h2>
<p>المتابعة تُعقد أونلاين، وتُحدَّد المكالمة فيديو أو هاتفية حسب ما يناسب الحالة، ولا يوجد كشف حضوري.</p>
<h2>لجميع الدول العربية</h2>
<p>الخدمة متاحة للمرضى داخل مصر وخارجها. المواعيد المعروضة بتوقيت القاهرة، ويُرجى مراعاة فرق التوقيت عند اختيار الموعد.</p>
<h2>الحجز والدفع</h2>
<ul><li>الحجز عبر الواتساب: الاسم والسن والموعد المناسب فقط.</li><li>قيمة الجلسة ٤٠٠ جنيه مصري، ويتم الدفع عبر إنستاباي على الرقم 01064729530.</li><li>من خارج مصر، يُرجى التواصل عبر الواتساب لتنسيق تفاصيل الموعد.</li></ul>
<h2>ماذا تحتاجون قبل المكالمة؟</h2>
<ul><li>أحدث التحاليل المتاحة إن وُجدت.</li><li>قائمة الأدوية أو المكمّلات الحالية.</li><li>مكان هادئ وتوقيت بلا مقاطعات.</li></ul>''',
         en_b='''<h2>Consultation online</h2>
<p>Follow-up is held online, by video or phone depending on what suits the case. There is no in-person visit.</p>
<h2>Across the Arab world</h2>
<p>The service is available to patients inside and outside Egypt. Appointments are shown in Cairo time; please allow for the time difference when choosing one.</p>
<h2>Booking and payment</h2>
<ul><li>Booking is on WhatsApp: name, age and preferred time only.</li><li>The session fee is 400 EGP, paid via InstaPay to 01064729530.</li><li>From outside Egypt, please get in touch on WhatsApp to arrange the appointment details.</li></ul>
<h2>What to have before the call</h2>
<ul><li>Your most recent test results, if any.</li><li>A list of current medication or supplements.</li><li>A quiet place and an uninterrupted time.</li></ul>'''),
]

FAQ_AR = [
    ('هل الاستشارة أونلاين؟', 'نعم، تتم الاستشارة والمتابعة عن بُعد لجميع الدول العربية، بالفيديو أو الهاتف، ولا يوجد كشف حضوري.'),
    ('من تقدّم الخدمة؟', 'د. أميرة عبدالله، أخصائي التغذية العلاجية للسمنة والنحافة.'),
    ('كيف أبدأ؟', 'أرسلوا رسالة على واتساب على الرقم 01064729530 تتضمن الاسم والسن والموعد المناسب فقط، وتُناقش التفاصيل الطبية والتحاليل في المكالمة.'),
    ('هل تُرسل التفاصيل الطبية والتحاليل في الرسالة الأولى؟', 'لا. تقتصر الرسالة الأولى على الاسم والسن والموعد المناسب، وتُناقش التفاصيل الطبية والتحاليل في المكالمة.'),
    ('ما مواعيد الحجز المتاحة؟', 'من السبت إلى الخميس، من الخامسة مساءً إلى العاشرة مساءً بتوقيت القاهرة، والمواعيد كل نصف ساعة، والجمعة مغلقة.'),
    ('هل المواعيد بتوقيت القاهرة؟', 'نعم، كل المواعيد المعروضة بتوقيت القاهرة مهما كان بلد الزائر، ويُرجى مراعاة فرق التوقيت عند اختيار الموعد.'),
    ('ما الحالات التي تتم متابعتها؟', 'السمنة وإنقاص الوزن، والنحافة، والسكري ومقاومة الأنسولين، وارتفاع ضغط الدم، واضطراب الدهون والكوليسترول، ومتلازمة تكيس المبايض، ومشاكل الغدة الدرقية، ومشاكل الجهاز الهضمي، ونقص الفيتامينات والمعادن، ودعم مرضى الأورام والعلاج الكيماوي بالتنسيق مع الدكتور عند الحاجة.'),
    ('هل تُرسل خطة غذائية؟', 'نعم، تُرسل خطة غذائية مكتوبة ومفصلة بعد المكالمة، تراعي الحالة الصحية والتحاليل والأدوية والميزانية، ولا تُعطى وعود بنتائج محددة.'),
    ('هل هناك متابعة بعد الجلسة؟', 'نعم، متابعة دورية للوزن والوجبات مع الأخصائي، وتُعدَّل التوصيات بحسب ما يظهر من وزن أو تحاليل أو تغيّر في الحالة.'),
    ('ما قيمة الجلسة وكيف يتم الدفع؟', 'قيمة الجلسة ٤٠٠ جنيه مصري، ويتم الدفع عبر إنستاباي على الرقم 01064729530.'),
    ('هل الخدمة متاحة خارج مصر؟', 'نعم، لجميع الدول العربية، والمواعيد بتوقيت القاهرة، ويُرجى التواصل عبر الواتساب لتنسيق تفاصيل الموعد.'),
    ('هل الموقع يجمع بيانات طبية؟', 'لا. الموقع لا يخزّن أي بيانات على سيرفر. رسالة الحجز تحتوي الاسم والسن والموعد، ورسالة صفحة التسجيل تحتوي الاسم والسن فقط، أما بيانات التسجيل الصحية فتبقى في ملف على جهاز المريض وهو من يرسله للعيادة عبر واتساب.'),
    ('كيف يتم حذف البيانات؟', 'بالتواصل عبر واتساب العيادة على الرقم 01064729530. يمكن حذف الرسائل من المحادثة، وحذف ملف المريض من الجهاز، وحذف السجل من قائمة العيادة.'),
    ('هل تُستخدم مكمّلات أو منتجات للبيع؟', 'لا. المحتوى توعوي، ولا يتضمن إعلانات عن منتجات أو مكمّلات، ولا وعودًا بالشفاء.'),
]
FAQ_EN = [
    ('Is the consultation online?', 'Yes. Consultation and follow-up are remote across the Arab world, by video or phone. There is no in-person visit.'),
    ('Who provides the service?', 'Dr. Amira Abdallah, therapeutic nutrition specialist for obesity and underweight.'),
    ('How do I start?', 'Send a WhatsApp message to 01064729530 with your name, age and preferred time only. Medical details and test results are discussed in the call.'),
    ('Should I send medical details and test results in the first message?', 'No. The first message is only your name, age and preferred time. Medical details and test results are discussed in the call.'),
    ('When are appointments available?', 'Saturday to Thursday, 5 pm to 10 pm Cairo time, in half-hour slots. Friday is closed.'),
    ('Are appointments in Cairo time?', 'Yes. Every appointment shown is in Cairo time wherever the visitor is, so please allow for the time difference when choosing one.'),
    ('Which conditions are followed?', 'Obesity and weight loss, underweight, diabetes and insulin resistance, high blood pressure, lipid and cholesterol disorders, polycystic ovary syndrome, thyroid disorders, digestive problems, vitamin and mineral deficiencies, and support for cancer patients and chemotherapy, coordinated with the treating physician when needed.'),
    ('Is a meal plan provided?', 'Yes. A written, detailed meal plan is sent after the call, taking your health condition, test results, medication and budget into account. No specific results are promised.'),
    ('Is there follow-up after the session?', 'Yes. Regular review of weight and meals with the specialist, with recommendations adjusted according to weight, test results or changes in your condition.'),
    ('What is the session fee and how do I pay?', 'The session fee is 400 EGP, paid via InstaPay to 01064729530.'),
    ('Is the service available outside Egypt?', 'Yes, across the Arab world. Appointments are in Cairo time; please get in touch on WhatsApp to arrange the details.'),
    ('Does the website collect medical data?', 'No. The website stores nothing on a server. The booking message carries your name, age and chosen time; the registration page message carries your name and age only; your health data stays in a file on your own device and you send that file to the clinic on WhatsApp.'),
    ('How is data deleted?', 'By messaging the clinic on WhatsApp at 01064729530. You can delete the messages from the chat, delete the patient file from your device, and delete the record from the clinic list.'),
    ('Are supplements or products sold?', 'No. The content is educational, with no advertising of products or supplements and no promises of a cure.'),
]

PRIV_AR = '''<p style="font-size:18px">توضّح هذه السياسة ما يجمعه موقع دايت كور وما لا يجمعه، وأين تُحفظ البيانات، وحقوق المريض في الاطلاع والتصحيح والحذف.</p>
<h2>من نحن</h2>
<p>دايت كور: استشارة ومتابعة تغذية علاجية أونلاين مع د. أميرة عبدالله، أخصائي التغذية العلاجية للسمنة والنحافة. التواصل عبر الواتساب على الرقم 01064729530.</p>
<h2>ما الذي يجمعه الموقع</h2>
<ul>
<li><strong>رسالة الحجز من صفحة المواعيد:</strong> الاسم والسن والموعد المختار فقط، وتُرسل برسالة واتساب يفتحها المريض بنفسه.</li>
<li><strong>رسالة صفحة تسجيل البيانات:</strong> الاسم والسن فقط، وإشارة إلى أن بيانات التسجيل كاملة في ملف المريض المرفق. لا تُرسل أي بيانات صحية في نص الرسالة أو في رابطها.</li>
<li><strong>نموذج تسجيل بيانات المريض:</strong> البيانات تُكتب في ملف على جهاز المريض، ولا تُرسل إلى أي سيرفر تابع للموقع. المريض هو من يحفظ الملف ويرسله إلى العيادة عبر واتساب.</li>
<li><strong>قائمة الحجوزات وقائمة المرضى:</strong> تُحفظ في متصفح جهاز العيادة فقط، ولا تُرسل إلى أي سيرفر.</li>
</ul>
<p><strong>خلاصة:</strong> الموقع لا يخزّن أي بيانات صحية على سيرفر، ولا يطلب من المريض إدخال بياناته في نموذج يُرسلها إلى خادم.</p>
<h2>الكوكيز والتتبع</h2>
<p>لا يستخدم الموقع كوكيز تتبع، ولا أدوات تحليل زيارات، ولا إعلانات، ولا أي تتبع لسلوك الزائر.</p>
<h2>خدمات خارجية</h2>
<ul>
<li><strong>الخطوط:</strong> تُحمّل خطوط جوجل (Google Fonts) من خوادم جوجل، وهذا يعني أن جوجل تعرف عنوان IP الخاص بالزائر ووقت التحميل حسب سياسة جوجل.</li>
<li><strong>الاستضافة:</strong> الموقع مستضاف على GitHub Pages، وهي تسجّل طلبات الوصول (مثل عنوان IP ووقت الطلب ونوع المتصفح) لأغراض التشغيل والأمان.</li>
<li><strong>روابط خارجية:</strong> روابط واتساب وفيسبوك وإنستغرام وتيك توك تفتح مواقع خارجية لها سياسات خصوصية خاصة بها.</li>
</ul>
<h2>الأساس القانوني والموافقة</h2>
<p>لا يُنشأ ملف المريض إلا بموافقة صريحة على الصفحة نفسها قبل الإنشاء. وقانون حماية البيانات الشخصية المصري رقم ١٥١ لسنة ٢٠٢٠ يعتبر بيانات الصحة بيانات حساسة، ولذلك لا تُخزَّن على سيرفر الموقع، وتبقى على جهاز المريض ثم في محادثة واتساب العيادة.</p>
<h2>حقوق المريض</h2>
<ul>
<li>الاطلاع على البيانات الموجودة في ملفه.</li>
<li>تصحيح أي بيانات غير دقيقة.</li>
<li>حذف البيانات: حذف الملف من جهازه، وحذف الرسائل من محادثة واتساب، وطلب حذف السجل من قائمة العيادة.</li>
<li>سحب الموافقة في أي وقت.</li>
</ul>
<p>تُطلب هذه الحقوق بالتواصل عبر واتساب العيادة على الرقم 01064729530.</p>
<h2>مدة الاحتفاظ</h2>
<p>الموقع لا يحتفظ بأي بيانات. أما ما يبقى على جهاز المريض أو في محادثة واتساب العيادة فيبقى بيد صاحبه، ويُحذف عند طلبه.</p>
<h2>الأطفال</h2>
<p>من هم أقل من ١٨ عامًا يُسجّلون بموافقة ولي الأمر.</p>
<h2>الأمان</h2>
<p>البيانات موجودة على أجهزة المستخدمين، ولذلك ننصح بحماية الجهاز بكلمة سر أو بصمة، وبعدم إرسال ملف المريض إلى أي جهة غير العيادة، وبأخذ نسخة احتياطية من قائمة المرضى على جهاز أو فلاشة أو درايف خاص.</p>
<h2>تغييرات على هذه السياسة</h2>
<p>عند تحديث السياسة يُحدَّث تاريخ آخر تعديل أدناه، ويُعلن أي تغيير جوهري على الموقع.</p>
<p style="font-size:14.5px;color:#7b8981">آخر تحديث: ديسمبر ٢٠٢٦.</p>
<h2>التواصل</h2>
<p>لأي سؤال عن الخصوصية أو لطلب حذف بيانات: واتساب <span dir="ltr">+20 106 472 9530</span>.</p>'''

PRIV_EN = '''<p style="font-size:18px">This policy explains what the Diet Core website does and does not collect, where data is kept, and the patient's rights to access, correct and delete it.</p>
<h2>Who we are</h2>
<p>Diet Core: online therapeutic nutrition consultation and follow-up with Dr. Amira Abdallah, therapeutic nutrition specialist for obesity and underweight. Contact is on WhatsApp at 01064729530.</p>
<h2>What the website collects</h2>
<ul>
<li><strong>The booking message from the appointments page:</strong> only your name, age and chosen appointment, sent as a WhatsApp message you open yourself.</li>
<li><strong>The registration page message:</strong> only your name and age, plus a line saying the full registration data is in the attached patient file. No health data is sent in the message text or in its link.</li>
<li><strong>The patient registration form:</strong> the data is written into a file on your own device and is not sent to any server belonging to the website. You save the file and send it to the clinic on WhatsApp.</li>
<li><strong>The bookings list and the patients list:</strong> kept in the clinic device's browser only, and not sent to any server.</li>
</ul>
<p><strong>In short:</strong> the website stores no health data on a server, and does not ask patients to submit their data to a form that sends it to a server.</p>
<h2>Cookies and tracking</h2>
<p>The website uses no tracking cookies, no visit analytics, no advertising and no visitor behaviour tracking.</p>
<h2>Third-party services</h2>
<ul>
<li><strong>Fonts:</strong> Google Fonts are loaded from Google's servers, which means Google sees the visitor's IP address and the load time under Google's own policy.</li>
<li><strong>Hosting:</strong> the site is hosted on GitHub Pages, which logs access requests (such as IP address, request time and browser type) for operation and security.</li>
<li><strong>External links:</strong> WhatsApp, Facebook, Instagram and TikTok links open external sites with their own privacy policies.</li>
</ul>
<h2>Legal basis and consent</h2>
<p>A patient file is created only after explicit consent on the page itself, before creation. Egypt's Personal Data Protection Law No. 151 of 2020 treats health data as sensitive, which is why it is never stored on a website server: it stays on the patient's device and then in the clinic's WhatsApp conversation.</p>
<h2>Patient rights</h2>
<ul>
<li>To see the data in your file.</li>
<li>To correct any inaccurate data.</li>
<li>To delete data: delete the file from your device, delete the messages from the WhatsApp chat, and ask for the record to be deleted from the clinic list.</li>
<li>To withdraw consent at any time.</li>
</ul>
<p>These rights are requested by messaging the clinic on WhatsApp at 01064729530.</p>
<h2>Retention</h2>
<p>The website keeps nothing. What remains on the patient's device or in the clinic's WhatsApp conversation stays with its owner and is deleted on request.</p>
<h2>Children</h2>
<p>Anyone under 18 is registered with a guardian's consent.</p>
<h2>Security</h2>
<p>The data lives on users' own devices, so we recommend protecting the device with a password or fingerprint, not sending the patient file to anyone other than the clinic, and keeping a backup of the patients list on a device, flash drive or private drive.</p>
<h2>Changes to this policy</h2>
<p>When the policy is updated, the last-updated date below changes, and any material change is announced on the site.</p>
<p style="font-size:14.5px;color:#7b8981">Last updated: December 2026.</p>
<h2>Contact</h2>
<p>For any privacy question or a deletion request: WhatsApp <span dir="ltr">+20 106 472 9530</span>.</p>'''

# --------------------------------------------------------------- write pages
written = []
for lang in ('ar', 'en'):
    for sv in SERVICES:
        t = sv['ar_t'] if lang == 'ar' else sv['en_t']
        d = sv['ar_d'] if lang == 'ar' else sv['en_d']
        b = sv['ar_b'] if lang == 'ar' else sv['en_b']
        title = f'{t} | دايت كور' if lang == 'ar' else f'{t} | Diet Core'
        body = hero(t) + sec(b + cta(lang))
        (S / lang / sv['slug']).write_text(page(lang, sv['slug'], title, d, body), encoding='utf-8')
        written.append(f'{lang}/{sv["slug"]}')

    # privacy
    t = 'سياسة الخصوصية' if lang == 'ar' else 'Privacy Policy'
    d = ('ما يجمعه موقع دايت كور وما لا يجمعه، وأين تُحفظ البيانات، وحقوق المريض في الحذف.'
         if lang == 'ar' else
         'What the Diet Core website does and does not collect, where data is kept, and the patient right to deletion.')
    title = f'{t} | دايت كور' if lang == 'ar' else f'{t} | Diet Core'
    body = hero(t) + sec(PRIV_AR if lang == 'ar' else PRIV_EN)
    (S / lang / 'privacy.html').write_text(page(lang, 'privacy.html', title, d, body), encoding='utf-8')
    written.append(f'{lang}/privacy.html')

    # faq
    faqs = FAQ_AR if lang == 'ar' else FAQ_EN
    t = 'الأسئلة الشائعة' if lang == 'ar' else 'Frequently Asked Questions'
    d = ('أسئلة شائعة عن الاستشارة أونلاين والحجز والمواعيد والدفع والخصوصية في دايت كور.'
         if lang == 'ar' else
         'Common questions about the online consultation, booking, appointments, payment and privacy at Diet Core.')
    title = f'{t} | دايت كور' if lang == 'ar' else f'{t} | Diet Core'
    inner = ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in faqs)
    schema = {'@context': 'https://schema.org', '@type': 'FAQPage',
              'mainEntity': [{'@type': 'Question', 'name': q,
                              'acceptedAnswer': {'@type': 'Answer', 'text': re.sub(r'<[^>]+>', '', a)}}
                             for q, a in faqs]}
    extra = '<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False) + '</script>'
    body = hero(t) + sec(f'<p style="font-size:18px">{d}</p>' + inner + cta(lang))
    (S / lang / 'faq.html').write_text(page(lang, 'faq.html', title, d, body, extra), encoding='utf-8')
    written.append(f'{lang}/faq.html')

# ------------------------------------------------- clinic schema on home
CLINIC = {
    '@context': 'https://schema.org',
    '@type': ['MedicalClinic', 'Physician'],
    'name': 'دايت كور',
    'alternateName': 'Diet Core',
    'url': SITE + '/ar/',
    'description': 'استشارة ومتابعة تغذية علاجية أونلاين مع د. أميرة عبدالله لجميع الدول العربية.',
    'medicalSpecialty': 'Nutrition',
    'availableService': {'@type': 'MedicalTherapy', 'name': 'استشارة ومتابعة تغذية علاجية أونلاين'},
    'telephone': '+201064729530',
    'areaServed': [{'@type': 'Country', 'name': 'مصر'}, {'@type': 'Place', 'name': 'الدول العربية'}],
    'availableLanguage': ['ar', 'en'],
    'sameAs': ['https://www.facebook.com/share/1CDuKBshPW/',
               'https://www.instagram.com/dr.amiraabdallah',
               'https://www.tiktok.com/@dr.amiraabdallah88'],
}
CLINIC_EN = dict(CLINIC)
CLINIC_EN.update({'url': SITE + '/en/',
                  'description': 'Online therapeutic nutrition consultation and follow-up with Dr. Amira Abdallah across the Arab world.',
                  'availableService': {'@type': 'MedicalTherapy', 'name': 'Online therapeutic nutrition consultation and follow-up'},
                  'areaServed': [{'@type': 'Country', 'name': 'Egypt'}, {'@type': 'Place', 'name': 'Arab world'}]})

def add_schema(path, obj):
    p = S / path
    s = p.read_text(encoding='utf-8')
    if 'application/ld+json' in s:
        return False
    block = '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'
    s = s.replace('</body>', block + '</body>')
    p.write_text(s, encoding='utf-8')
    return True

add_schema('ar/index.html', CLINIC)
add_schema('en/index.html', CLINIC_EN)

# --------------------------------------------- footer links + hreflang pass
FOOT_AR = ('<p style="margin:10px 0 0;font-size:13.5px">'
           '<a href="privacy.html" style="border-bottom:1px solid #C17D45;padding-bottom:1px">سياسة الخصوصية</a>'
           '<span style="opacity:.55"> · </span>'
           '<a href="faq.html" style="border-bottom:1px solid #C17D45;padding-bottom:1px">الأسئلة الشائعة</a></p>')
FOOT_EN = ('<p style="margin:10px 0 0;font-size:13.5px">'
           '<a href="privacy.html" style="border-bottom:1px solid #C17D45;padding-bottom:1px">Privacy Policy</a>'
           '<span style="opacity:.55"> · </span>'
           '<a href="faq.html" style="border-bottom:1px solid #C17D45;padding-bottom:1px">FAQ</a></p>')
SKIP = ('bookings.html', 'patients.html', 'intake.html', 'portal.html', 'calculator.html',
        'test-book.html', 'test-confirm.html', 'test-doctor.html', 'test-assessment.html')

patched_footer = patched_alt = 0
for lang in ('ar', 'en'):
    for f in sorted((S / lang).glob('*.html')):
        if f.name in SKIP:
            continue
        s = f.read_text(encoding='utf-8')
        orig = s
        # footer links
        if '</div>© Diet Core</div></footer>' in s and '>سياسة الخصوصية</a>' not in s and '>Privacy Policy</a>' not in s:
            s = s.replace('</div>© Diet Core</div></footer>',
                          '</div>' + (FOOT_AR if lang == 'ar' else FOOT_EN) + '© Diet Core</div></footer>')
            patched_footer += 1
        # hreflang
        other = 'en' if lang == 'ar' else 'ar'
        if 'rel="alternate" hreflang' not in s and (S / other / f.name).exists():
            alts = (f'<link rel="alternate" hreflang="{lang}" href="{SITE}/{lang}/{f.name}">'
                    f'<link rel="alternate" hreflang="{other}" href="{SITE}/{other}/{f.name}">'
                    f'<link rel="alternate" hreflang="x-default" href="{SITE}/ar/{f.name}">')
            s = s.replace('<meta name="robots" content="noindex,nofollow">',
                          '<meta name="robots" content="noindex,nofollow">' + alts, 1)
            patched_alt += 1
        if s != orig:
            f.write_text(s, encoding='utf-8')

# ------------------------------------------- link service pages from services.html
for lang in ('ar', 'en'):
    p = S / lang / 'services.html'
    s = p.read_text(encoding='utf-8')
    if 'service-first-consultation.html' in s:
        continue
    cards = ''.join(
        '<a class="c" href="%s" style="display:block"><h3>%s</h3><p>%s</p></a>'
        % (sv['slug'], sv['ar_t'] if lang == 'ar' else sv['en_t'],
           sv['ar_d'] if lang == 'ar' else sv['en_d']) for sv in SERVICES)
    title = 'تفاصيل الخدمات' if lang == 'ar' else 'Service details'
    block = f'<section class="alt"><div class="w"><h2>{title}</h2><div class="g">{cards}</div></div></section>'
    s = s.replace('<section class="cta">', block + '<section class="cta">', 1)
    p.write_text(s, encoding='utf-8')
    print('services linked:', lang)

# ------------------------------------------------------------ sitemap/robots
pages = []
for lang in ('ar', 'en'):
    for f in sorted((S / lang).glob('*.html')):
        if f.name in SKIP:
            continue
        pages.append((lang, f.name))
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for lang, name in pages:
    other = 'en' if lang == 'ar' else 'ar'
    sm.append('  <url>')
    sm.append(f'    <loc>{SITE}/{lang}/{name}</loc>')
    sm.append(f'    <xhtml:link rel="alternate" hreflang="{lang}" href="{SITE}/{lang}/{name}"/>')
    if (S / other / name).exists():
        sm.append(f'    <xhtml:link rel="alternate" hreflang="{other}" href="{SITE}/{other}/{name}"/>')
        sm.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/ar/{name}"/>')
    sm.append('  </url>')
sm.append('</urlset>')
(S / 'sitemap.xml').write_text('\n'.join(sm) + '\n', encoding='utf-8')

robots = S / 'robots.txt'
r = robots.read_text(encoding='utf-8') if robots.exists() else 'User-agent: *\nAllow: /\n'
if 'Sitemap:' not in r:
    r = r.rstrip('\n') + '\n\nSitemap: ' + SITE + '/sitemap.xml\n'
robots.write_text(r, encoding='utf-8')

print('pages written:', len(written))
print('footer patched:', patched_footer, 'hreflang patched:', patched_alt)
print('sitemap urls:', len(pages))
