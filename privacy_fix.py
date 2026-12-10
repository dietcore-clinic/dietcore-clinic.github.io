import pathlib, re

S = pathlib.Path('/downloads/site')

AR = """<section><div class="w" style="max-width:820px"><p style="font-size:18px">توضّح هذه السياسة ما يجمعه موقع دايت كور وما لا يجمعه في الخدمة الحالية، وكيف يتعامل مع البيانات، وحقوق المريض في الطلب والتصحيح والحذف.</p>
<h2>من نحن</h2>
<p>دايت كور: استشارة ومتابعة تغذية علاجية أونلاين مع د. أميرة عبدالله، أخصائي التغذية العلاجية للسمنة والنحافة. التواصل عبر الواتساب على الرقم <span dir="ltr">01064729530</span></p>
<h2>كيف تعمل الخدمة حاليًا</h2>
<ul>
<li><strong>أول تواصل:</strong> رسالة واتساب للحجز والمواعيد، تحتوي الاسم والسن والموعد المناسب فقط.</li>
<li><strong>التفاصيل الصحية والتحاليل:</strong> تُناقش في المكالمة أو الفيديو مع الأخصائي، ولا تُطلب على الموقع ولا تُرسل في رسالة الحجز.</li>
<li><strong>التسجيل الإلكتروني:</strong> صفحة تسجيل البيانات وقائمة المرضى وقائمة الحجوزات نسخة تجريبية للاختبار ببيانات تجريبية فقط، وليست مسارًا لاستقبال بيانات مرضى حقيقيين.</li>
</ul>
<h2>ما الذي يجمعه الموقع</h2>
<p>لا يجمع الموقع أي بيانات صحية. رسالة الحجز تُفتح في واتساب ويرسلها المريض بنفسه، ولا تمر عبر الموقع. والصفحات التجريبية تحفظ ما يُدخل فيها في متصفح الجهاز فقط، ولا ترسله إلى أي سيرفر.</p>
<p><strong>خلاصة:</strong> لا يوجد حاليًا أي مسار إلكتروني لاستقبال بيانات مرضى حقيقيين. ومكان حفظ السجلات الطبية ومن يطّلع عليها لم يُحدَّد بعد، وسيُعلن هنا قبل تفعيل أي مسار من هذا النوع.</p>
<h2>الكوكيز والتتبع</h2>
<p>لا يستخدم الموقع كوكيز تتبع، ولا أدوات تحليل زيارات، ولا إعلانات، ولا أي تتبع لسلوك الزائر.</p>
<h2>خدمات خارجية</h2>
<ul>
<li><strong>الخطوط:</strong> تُحمّل خطوط جوجل (Google Fonts) من خوادم جوجل، وهذا يعني أن جوجل تعرف عنوان IP الخاص بالزائر ووقت التحميل حسب سياسة جوجل.</li>
<li><strong>الاستضافة:</strong> الموقع مستضاف على GitHub Pages، وهي تسجّل طلبات الوصول (مثل عنوان IP ووقت الطلب ونوع المتصفح) لأغراض التشغيل والأمان.</li>
<li><strong>روابط خارجية:</strong> روابط واتساب وفيسبوك وإنستغرام وتيك توك تفتح مواقع خارجية لها سياسات خصوصية خاصة بها.</li>
</ul>
<h2>الأساس القانوني والموافقة</h2>
<p>قانون حماية البيانات الشخصية المصري رقم ١٥١ لسنة ٢٠٢٠ يعتبر بيانات الصحة بيانات حساسة، ولذلك لا يجمعها الموقع ولا يخزّنها على سيرفره. وأي مسار إلكتروني للسجلات لن يُفعَّل قبل تحديد مكان الحفظ ومن يطّلع عليها وإعلان ذلك في هذه السياسة.</p>
<h2>حقوق المريض</h2>
<ul>
<li>الاطلاع على البيانات الموجودة في الأنظمة التي نتحكم فيها.</li>
<li>تصحيح أي بيانات غير دقيقة.</li>
<li>طلب حذف البيانات: يُطلب الحذف عبر واتساب العيادة، ويُنفَّذ في الأنظمة التي نتحكم فيها.</li>
<li>سحب الموافقة في أي وقت.</li>
</ul>
<p>تُطلب هذه الحقوق بالتواصل عبر واتساب العيادة على الرقم <span dir="ltr">01064729530</span></p>
<h2>الاحتفاظ بالبيانات</h2>
<p>الموقع لا يحتفظ بأي بيانات. ولا توجد حاليًا سجلات مرضى محفوظة على الموقع أو في أنظمة تابعة له. ومتى تم الاتفاق على نظام للسجلات، ستُعلن مدة الاحتفاظ وطريقة الحذف في هذه السياسة.</p>
<h2>الأطفال</h2>
<p>من هم أقل من ١٨ عامًا يُسجّلون بموافقة ولي الأمر.</p>
<h2>الأمان</h2>
<p>ما يُدخل في الصفحات التجريبية يبقى على جهاز المستخدم، ولذلك ننصح بحماية الجهاز بكلمة سر أو بصمة، وبعدم مشاركة أي بيانات مع جهة غير العيادة.</p>
<h2>تغييرات على هذه السياسة</h2>
<p>عند تحديث السياسة يُحدَّث تاريخ آخر تعديل أدناه، ويُعلن أي تغيير جوهري على الموقع.</p>
<p style="font-size:14.5px;color:#7b8981">آخر تحديث: ديسمبر ٢٠٢٦</p>
<h2>التواصل</h2>
<p>لأي سؤال عن الخصوصية أو لطلب حذف بيانات: واتساب <span dir="ltr">+20 106 472 9530</span>.</p></div></section>"""

EN = """<section><div class="w" style="max-width:820px"><p style="font-size:18px">This policy explains what the Diet Core website does and does not collect in the current service, how it handles data, and the patient's rights to request, correct and delete it.</p>
<h2>Who we are</h2>
<p>Diet Core: online therapeutic nutrition consultation and follow-up with Dr. Amira Abdallah, therapeutic nutrition specialist for obesity and underweight. Contact is on WhatsApp at 01064729530.</p>
<h2>How the service works today</h2>
<ul>
<li><strong>First contact:</strong> a WhatsApp message for booking and appointments, carrying only your name, age and preferred time.</li>
<li><strong>Health details and test results:</strong> discussed in the call or video with the specialist. They are not requested on the website and not sent in the booking message.</li>
<li><strong>Online registration:</strong> the registration page, the patients list and the bookings list are a trial version, for test data only. They are not a route for receiving real patient data.</li>
</ul>
<h2>What the website collects</h2>
<p>The website collects no health data. The booking message opens in WhatsApp and the patient sends it, so it never passes through the website. The trial pages keep whatever is entered in the device's browser only and send it to no server.</p>
<p><strong>In short:</strong> there is currently no electronic route for receiving real patient data. Where medical records will be kept, and who can see them, has not been settled yet, and it will be stated here before any such route is switched on.</p>
<h2>Cookies and tracking</h2>
<p>The website uses no tracking cookies, no visit analytics, no advertising and no visitor behaviour tracking.</p>
<h2>Third-party services</h2>
<ul>
<li><strong>Fonts:</strong> Google Fonts are loaded from Google's servers, which means Google sees the visitor's IP address and the load time under Google's own policy.</li>
<li><strong>Hosting:</strong> the site is hosted on GitHub Pages, which logs access requests (such as IP address, request time and browser type) for operation and security.</li>
<li><strong>External links:</strong> WhatsApp, Facebook, Instagram and TikTok links open external sites with their own privacy policies.</li>
</ul>
<h2>Legal basis and consent</h2>
<p>Egypt's Personal Data Protection Law No. 151 of 2020 treats health data as sensitive, which is why the website neither collects it nor stores it on its server. Any electronic route for records will not be switched on before the place of storage and who can see it are settled and stated in this policy.</p>
<h2>Patient rights</h2>
<ul>
<li>To see the data held in the systems we control.</li>
<li>To correct any inaccurate data.</li>
<li>To request deletion: the request is made on the clinic's WhatsApp, and deletion is carried out in the systems we control.</li>
<li>To withdraw consent at any time.</li>
</ul>
<p>These rights are requested by messaging the clinic on WhatsApp at 01064729530.</p>
<h2>Data retention</h2>
<p>The website keeps nothing. There are currently no patient records held on the website or in systems attached to it. Once a records system is agreed, the retention period and the deletion method will be stated in this policy.</p>
<h2>Children</h2>
<p>Anyone under 18 is registered with a guardian's consent.</p>
<h2>Security</h2>
<p>What is entered in the trial pages stays on the user's own device, so we recommend protecting the device with a password or fingerprint and not sharing any data with anyone other than the clinic.</p>
<h2>Changes to this policy</h2>
<p>When the policy is updated, the last-updated date below changes, and any material change is announced on the site.</p>
<p style="font-size:14.5px;color:#7b8981">Last updated: December 2026.</p>
<h2>Contact</h2>
<p>For any privacy question or a deletion request: WhatsApp <span dir="ltr">+20 106 472 9530</span>.</p></div></section>"""


def replace_section(path, new):
    p = pathlib.Path(path)
    s = p.read_text(encoding='utf-8')
    i = s.find('<section><div class="w" style="max-width:820px">')
    j = s.find('<section class="cta">')
    assert i > 0 and j > i, path
    p.write_text(s[:i] + new + s[j:], encoding='utf-8')
    print('privacy rewritten:', path)


replace_section(S / 'ar' / 'privacy.html', AR)
replace_section(S / 'en' / 'privacy.html', EN)

# ---------------- FAQ: items 12 and 13, visible text and JSON-LD ----------------
FAQ = {
    'ar': [
        ('لا. الموقع لا يخزّن أي بيانات على سيرفر. رسالة الحجز تحتوي الاسم والسن والموعد، ورسالة صفحة التسجيل تحتوي الاسم والسن فقط، أما بيانات التسجيل الصحية فتبقى في ملف على جهاز المريض وهو من يرسله للعيادة عبر واتساب.',
         'لا. الموقع لا يجمع ولا يخزّن أي بيانات صحية على سيرفر. رسالة الحجز تحتوي الاسم والسن والموعد المناسب فقط، والتفاصيل الصحية والتحاليل تُناقش في المكالمة أو الفيديو. صفحة تسجيل البيانات نسخة تجريبية ببيانات تجريبية فقط، وليست مسارًا لاستقبال بيانات مرضى حقيقيين.'),
        ('بالتواصل عبر واتساب العيادة على الرقم 01064729530. يمكن حذف الرسائل من المحادثة، وحذف ملف المريض من الجهاز، وحذف السجل من قائمة العيادة.',
         'يُطلب الحذف بالتواصل عبر واتساب العيادة على الرقم 01064729530، ويُنفَّذ في الأنظمة التي نتحكم فيها. ويمكن للمريض كذلك حذف الرسائل من محادثته على واتساب.'),
    ],
    'en': [
        ('No. The website stores nothing on a server. The booking message carries your name, age and chosen time; the registration page message carries your name and age only; your health data stays in a file on your own device and you send that file to the clinic on WhatsApp.',
         'No. The website collects and stores no health data on a server. The booking message carries your name, age and chosen time only, and health details and test results are discussed in the call or video. The registration page is a trial version with test data only, not a route for real patient data.'),
        ('By messaging the clinic on WhatsApp at 01064729530. You can delete the messages from the chat, delete the patient file from your device, and delete the record from the clinic list.',
         'Deletion is requested by messaging the clinic on WhatsApp at 01064729530, and it is carried out in the systems we control. You can also delete the messages from your own WhatsApp chat.'),
    ],
}

for lang, pairs in FAQ.items():
    p = S / lang / 'faq.html'
    s = p.read_text(encoding='utf-8')
    for old, new in pairs:
        n = s.count(old)
        assert n >= 1, (lang, old[:50], n)
        s = s.replace(old, new)
        print(f'{lang}/faq.html replaced x{n}:', old[:45], '->', new[:45])
    p.write_text(s, encoding='utf-8')

# the visible Arabic answer carries the number inside an LTR span, so patch that form too
p = S / 'ar' / 'faq.html'
s = p.read_text(encoding='utf-8')
old_vis = '<p>بالتواصل عبر واتساب العيادة على الرقم <span dir="ltr">01064729530</span>. يمكن حذف الرسائل من المحادثة، وحذف ملف المريض من الجهاز، وحذف السجل من قائمة العيادة.</p>'
new_vis = '<p>يُطلب الحذف بالتواصل عبر واتساب العيادة على الرقم <span dir="ltr">01064729530</span>، ويُنفَّذ في الأنظمة التي نتحكم فيها. ويمكن للمريض كذلك حذف الرسائل من محادثته على واتساب.</p>'
if old_vis in s:
    s = s.replace(old_vis, new_vis)
    p.write_text(s, encoding='utf-8')
    print('ar/faq.html visible deletion answer patched')
else:
    print('ar/faq.html: visible deletion answer not in span form, checking leftovers')
    print([m.group(0)[:120] for m in re.finditer(r'.{20}حذف ملف المريض من الجهاز.{40}', s)])
