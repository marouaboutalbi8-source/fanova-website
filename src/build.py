# -*- coding: utf-8 -*-
"""FANOVA website generator.  python3 build.py  ->  ../site/{en,ar}/*.html + root files."""
import json, os, re, shutil, html
from content import *

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site')
VER = '20261222e'
SITE_URL = 'https://fanova.qa'  # final domain: confirm with client
MAN = json.load(open(os.path.join(HERE, 'img-manifest.json')))
MAN['night-sky'] = dict(w=3000, h=1849, sizes=[640, 1080, 1600, 2400])
MAN.update(json.load(open(os.path.join(HERE, 'keep-img-v1', 'manifest.json'))))
LOCK = {'en': open(os.path.join(HERE, 'lockup.svg')).read(), 'ar': open(os.path.join(HERE, 'lockup-ar.svg')).read()}
SYMBOL = open(os.path.join(HERE, 'fanova-symbol.svg')).read()
AR_DIGITS = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')

ALT = {
 'hc-doctor': ('A doctor in a hijab with a stethoscope.', 'طبيبة بالحجاب تحمل سمّاعة طبية.'),
 'ed-students': ('University students in hijabs study together.', 'طالبات جامعيات بالحجاب يدرسن معًا.'),
 'fb-handshake': ('Two businessmen, one in a thobe and ghutra, shake hands on a deal.', 'رجلا أعمال، أحدهما بالثوب والغترة، يتصافحان على اتفاق.'),
 'en-thobe-laptop': ('A young man in a white thobe works on his laptop.', 'شاب بالثوب الأبيض يعمل على حاسوبه.'),
 'ind-study': ('A young woman in a hijab studies online.', 'شابة بالحجاب تتعلّم عبر الإنترنت.'),
 'tr-presenter': ('A trainer in a headscarf presents results to her group.', 'مدرّبة تعرض النتائج على مجموعتها.'),
 'tr-whiteboard': ('A trainer in a hijab explains ideas at a whiteboard.', 'مدرّبة بالحجاب تشرح أفكارًا على السبورة.'),
 'ld-leader': ('A confident team leader stands in front of her team.', 'قائدة فريق واثقة تقف أمام فريقها.'),
 'co-charts': ('A consultant walks through charts on a flip board.', 'مستشار يشرح الرسوم البيانية على لوح العرض.'),
 'ld-documents': ('Colleagues review a report together.', 'زميلات يراجعن تقريرًا معًا.'),
 'od-sticky': ('A team maps ideas with sticky notes on a glass wall.', 'فريق يرسم أفكاره بأوراق لاصقة على جدار زجاجي.'),
 'od-taskboard': ('A manager organises work on a task board.', 'مدير ينظّم العمل على لوحة المهام.'),
 'hr-hire': ('A new hire shakes hands after a successful interview.', 'موظفة جديدة تصافح بعد مقابلة ناجحة.'),
 'gv-review': ('Women review policy documents around a table.', 'سيدات يراجعن وثائق السياسات حول طاولة.'),
 'cf-llc': ('Setting up a new company: a laptop and notes for an LLC.', 'تأسيس شركة جديدة: حاسوب وملاحظات لشركة ذات مسؤولية محدودة.'),
 'br-swatches': ('Colour swatches and design tools on a designer’s desk.', 'عيّنات ألوان وأدوات تصميم على مكتب مصمم.'),
 'br-team': ('Designers work on a brand with sketches and swatches.', 'مصممون يعملون على هوية بالمخططات وعيّنات الألوان.'),
 'mo-app': ('A hand holds a smartphone with an app open.', 'يد تحمل هاتفًا ذكيًا عليه تطبيق مفتوح.'),
 'ba-dashboard': ('A laptop shows a business dashboard with charts.', 'حاسوب يعرض لوحة بيانات أعمال برسوم بيانية.'),
 'mk-creator': ('A content creator in a hijab films for social media.', 'صانعة محتوى بالحجاب تصوّر لوسائل التواصل.'),
 'mk-vlog': ('A creator records a video with a ring light.', 'صانعة محتوى تسجّل فيديو بإضاءة دائرية.'),
 'ab-women': ('Three women in headscarves work together in an office.', 'ثلاث سيدات يعملن معًا في مكتب.'),
 'ac-workshop': ('A full room of participants at a training workshop.', 'قاعة ممتلئة بالمشاركين في ورشة تدريبية.'),
 'od-glass': ('A team plans together around a wall of notes.', 'فريق يخطط معًا حول جدار من الملاحظات.'),
 'vo-group': ('Smiling participants after a session.', 'مشاركات مبتسمات بعد جلسة.'),
 'cl-smile': ('A smiling professional in a headscarf.', 'مهنية مبتسمة بغطاء الرأس.'),
 'ih-room': ('An in-house session in a company meeting room.', 'جلسة داخلية في قاعة اجتماعات إحدى الشركات.'),
 'mashrabiya': ('Carved wooden mashrabiya screens filter soft light into a quiet hall.', 'مشربيات خشبية منقوشة تُدخل ضوءًا هادئًا إلى قاعة ساكنة.'),
 'pen-writing': ('A fountain pen writing by hand on lined paper.', 'قلم حبر يكتب بخط اليد على ورق مسطّر.'),
 'camera-notebook': ('A camera, notebook and pen on a clean white desk.', 'كاميرا ودفتر وقلم على مكتب أبيض.'),
 'stairs-figure': ('A man climbs a long, bright staircase.', 'رجل يصعد درجًا طويلًا مضيئًا.'),
 'grand-arches': ('A grand hall of arches with warm, ornate ceilings.', 'قاعة واسعة من الأقواس بسقوف مزخرفة دافئة.'),
 'cave-light': ('A figure stands where daylight enters a cave.', 'شخص يقف حيث يدخل ضوء النهار إلى كهف.'),
 'dunes-curves': ('Soft curves of sand dunes at first light.', 'انحناءات ناعمة لكثبان رملية مع أول الضوء.'),
 'arch-window': ('A tall white arched window in a classical facade.', 'نافذة مقوّسة بيضاء طويلة في واجهة كلاسيكية.'),
 'library-dome': ('Reading tables under the dome of a great library.', 'طاولات قراءة تحت قبة مكتبة كبيرة.'),
 'columns-umbrella': ('People pass stone columns on a rainy city street.', 'مارّة أمام أعمدة حجرية في شارع ممطر.'),
 'signing': ('A hand signs a document with a pen.', 'يد توقّع وثيقة بالقلم.'),
 'grand-hall': ('Armchairs in an elegant hall beneath gilded ceilings.', 'مقاعد في قاعة أنيقة تحت سقوف مذهّبة.'),
 'leader-window': ('A professional reads by a window full of morning light.', 'مهني يقرأ قرب نافذة يملؤها ضوء الصباح.'),
 'colonnade': ('A long corridor of marble arches.', 'ممر طويل من الأقواس الرخامية.'),
 'hands-bw': ('Hands turn the pages of a notebook, in black and white.', 'يدان تقلّبان صفحات دفتر، بالأبيض والأسود.'),
 'desert-walker': ('A walker leaves footprints across the desert.', 'سائر يترك آثار خطاه في الصحراء.'),
 'wood-curve': ('A curved wooden staircase seen through an arch.', 'درج خشبي منحنٍ يُرى عبر قوس.'),
 'library-classic': ('Floor-to-ceiling shelves in a classic library.', 'رفوف من الأرض إلى السقف في مكتبة كلاسيكية.'),
 'golden-stair': ('A figure on a sweeping golden staircase.', 'شخص على درج ذهبي منحنٍ.'),
 'blinds-light': ('Light and shadow fall across window blinds.', 'ضوء وظل على ستائر نافذة.'),
 'gov-amiri-diwan': ('The Amiri Diwan in Doha at dusk, seen from the Corniche.', 'الديوان الأميري في الدوحة عند الغروب، من جهة الكورنيش.'),
 'energy-raslaffan': ('Three gas flare towers and an LNG carrier at the Ras Laffan terminal, Qatar.', 'ثلاثة أبراج شعلة غاز وناقلة غاز مسال في ميناء راس لفان، قطر.'),
 'hero-presenting': ('A consultant in a headscarf presents findings to colleagues around a meeting table.', 'مستشارة تعرض نتائج على زملائها حول طاولة اجتماعات.'),
 'workshop-room': ('Participants follow a presentation during a training workshop.', 'مشاركون يتابعون عرضًا خلال ورشة تدريبية.'),
 'workshop-speaker': ('A facilitator speaks to an attentive group in a bright training hall.', 'مدرّبة تتحدث إلى مجموعة منصتة في قاعة تدريب مشرقة.'),
 'facilitator': ('A facilitator guides a group discussion beside a flipchart.', 'ميسّرة تدير نقاشًا جماعيًا بجانب لوح ورقي.'),
 'projector-workshop': ('A full room of professionals in a workshop facing a projected screen.', 'قاعة ممتلئة بمهنيين في ورشة عمل أمام شاشة عرض.'),
 'class-presentation': ('Professionals in a training room listen to a presenter.', 'مهنيون في قاعة تدريب يستمعون إلى المقدّم.'),
 'advisory-two': ('Two advisers review documents together at a table.', 'مستشاران يراجعان وثائق معًا على طاولة.'),
 'board-meeting': ('A leadership team listens during a board meeting.', 'فريق قيادي يستمع خلال اجتماع مجلس إدارة.'),
 'boardroom-flipchart': ('A leader presents at a flipchart to a team in a boardroom.', 'قائدة تعرض على لوح ورقي أمام فريق في قاعة اجتماعات.'),
 'whiteboard-agenda': ('A consultant walks a team through the agenda on a whiteboard.', 'مستشار يشرح جدول الأعمال لفريق على السبورة.'),
 'diverse-meeting': ('A diverse team in conversation in a bright office.', 'فريق متنوّع في حوار داخل مكتب مشرق.'),
 'coaching-two': ('Two women in a one-to-one coaching conversation.', 'امرأتان في جلسة إرشاد فردية.'),
 'hijab-documents': ('Two professionals in headscarves discuss a document.', 'مهنيتان بالحجاب تتناقشان حول وثيقة.'),
 'abaya-laptop': ('Two colleagues in abaya and headscarf work together on a laptop.', 'زميلتان بالعباءة والحجاب تعملان معًا على حاسوب.'),
 'abaya-window': ('Two colleagues review work on a laptop by an office window.', 'زميلتان تراجعان العمل على حاسوب بجانب نافذة المكتب.'),
 'gulf-man-portrait': ('Portrait of a Gulf professional in a white ghutra and agal.', 'صورة لرجل خليجي بالغترة البيضاء والعقال.'),
 'three-men-bisht': ('Three men in thobes and bishts at a formal event.', 'ثلاثة رجال بالثياب والبشوت في مناسبة رسمية.'),
 'four-women': ('Four smiling colleagues in headscarves standing together.', 'أربع زميلات مبتسمات بالحجاب يقفن معًا.'),
 'confident-hijab': ('A confident professional in a headscarf, with her team behind her.', 'مهنية واثقة بالحجاب وفريقها خلفها.'),
 'hijab-reading': ('A professional reads a report at her desk.', 'مهنية تقرأ تقريرًا على مكتبها.'),
 'two-hijab-office': ('Two colleagues work through papers in an office.', 'زميلتان تراجعان أوراقًا في المكتب.'),
 'hijab-laptop': ('A professional works on a laptop beside a results chart.', 'مهنية تعمل على حاسوب بجانب مخطط للنتائج.'),
 'whiteboard-women': ('Two colleagues plan ideas on a whiteboard.', 'زميلتان تخطّطان أفكارًا على السبورة.'),
 'laptop-office': ('Colleagues working on laptops in a calm office.', 'زميلات يعملن على الحواسيب في مكتب هادئ.'),
 'tablet-desk': ('A young professional at her desk with a tablet.', 'مهنية شابة على مكتبها مع جهاز لوحي.'),
 'team-phone': ('Colleagues coordinating work in an office.', 'زميلات ينسّقن العمل في المكتب.'),
 'seminar-notes': ('A participant takes notes during a seminar.', 'مشاركة تدوّن ملاحظات خلال ندوة.'),
 'laughing-table': ('Three colleagues laughing together over laptops.', 'ثلاثة زملاء يضحكون معًا حول الحواسيب.'),
 'mia-arches': ('The Doha skyline seen through the arches of the Museum of Islamic Art.', 'أفق الدوحة من خلال أقواس متحف الفن الإسلامي.'),
 'mia-dhows': ('Dhows on the water beside the Museum of Islamic Art, Doha.', 'سفن الداو بجانب متحف الفن الإسلامي في الدوحة.'),
 'katara-towers': ('Katara Towers on the Lusail waterfront.', 'أبراج كتارا على واجهة لوسيل البحرية.'),
 'westbay': ('The towers of West Bay, Doha.', 'أبراج الخليج الغربي في الدوحة.'),
 'souq-men': ('Two men in thobes walk through Souq Waqif, Doha.', 'رجلان بالثياب يسيران في سوق واقف بالدوحة.'),
 'doha-arch': ('The Doha skyline framed by a traditional archway.', 'أفق الدوحة داخل قوس تقليدي.'),
 'doha-dusk': ('Doha at dusk, with a dhow on the bay.', 'الدوحة عند الغروب، وسفينة داو في الخليج.'),
 'night-sky': ('A lone figure beneath the Milky Way at night.', 'شخص وحيد تحت مجرّة درب التبّانة في الليل.'),
 'fatima-aboud': ('Portrait of Fatima Aboud.', 'صورة فاطمة عبود.'),
 'fowziya': ('Portrait of Fawzia Al-Shamali.', 'صورة فوزية الشمالي.'),
 'heba-alabdullah': ('Portrait of Coach Heba Al-Abdullah.', 'صورة كوتش هبة العبدالله.'),
}

ARW = '<svg class="arw" viewBox="0 0 18 10" aria-hidden="true" focusable="false"><path d="M0 5h16.5M12.5 1l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.1"/></svg>'
_uid = [0]


def num(n, L):
    s = f'{n:02d}'
    return s.translate(AR_DIGITS) if L == 'ar' else s


def lockup(L, cls='brand-svg'):
    _uid[0] += 1
    p = f'u{_uid[0]}'
    svg = re.sub(r'(id="|url\(#)(g\d+-)', lambda m: m.group(1) + p + '-', LOCK[L])
    return svg.replace('<svg ', f'<svg class="{cls}" ', 1)


def mark(cls='mark'):
    _uid[0] += 1
    p = f'm{_uid[0]}'
    s = SYMBOL.replace('id="', f'id="{p}').replace('url(#', f'url(#{p}')
    s = re.sub(r'<title>.*?</title>', '', s)
    return s.replace('<svg ', f'<svg class="{cls}" aria-hidden="true" focusable="false" ', 1)


def hero_mark():
    """The v1 hero mark: foil FA, shine line, star with bloom."""
    _uid[0] += 1
    p = f'h{_uid[0]}'
    m = re.search(r'<path id="FA" d="([^"]+)"', SYMBOL).group(1)
    return f'''<svg class="hmark" role="img" aria-label="FANOVA" xmlns="http://www.w3.org/2000/svg" viewBox="0.58 13.24 227.43 158.77">
<defs><linearGradient id="{p}-foil" gradientUnits="userSpaceOnUse" x1="22.6" y1="35.2" x2="206.0" y2="150.0"><stop offset="0" stop-color="#B08A4B"/><stop offset=".3" stop-color="#C9A05A"/><stop offset=".5" stop-color="#EED39A"/><stop offset=".68" stop-color="#C9A05A"/><stop offset="1" stop-color="#A8823F"/></linearGradient><linearGradient id="{p}-shine" gradientUnits="userSpaceOnUse" x1="51" y1="0" x2="206" y2="0"><stop offset="0" stop-color="#EED39A"/><stop offset="0.273" stop-color="#EED39A"/><stop offset="0.497" stop-color="#EED39A"/><stop offset="1" stop-color="#EED39A" stop-opacity="0"/></linearGradient><radialGradient id="{p}-glow"><stop offset="0" stop-color="#EED39A" stop-opacity=".6"/><stop offset="1" stop-color="#EED39A" stop-opacity="0"/></radialGradient></defs>
<g><path class="FA" fill="url(#{p}-foil)" d="{m}"/>
<path class="shine-line" d="M51,105.25L114,105.2Q128,104.5 142,105.2L206,106L142,106.8Q128,107.5 114,106.8L51,106.75Z" fill="url(#{p}-shine)"/>
<circle class="bloom" cx="128" cy="106" r="58" fill="url(#{p}-glow)"/><circle class="star-glow" cx="128" cy="106" r="10.08" fill="url(#{p}-glow)"/>
<path class="star" d="M128,85C128.92,103.06 128.92,103.06 141.44,106C128.92,108.94 128.92,108.94 128,127C127.08,108.94 127.08,108.94 114.56,106C127.08,103.06 127.08,103.06 128,85Z" fill="#EED39A"/>
<circle class="star-core" cx="128" cy="106" r="1.43" fill="#FFFFFF"/></g></svg>'''


USED = set()


def img(name, L, sizes='100vw', cls='', eager=False, alt=None):
    USED.add(name)
    m = MAN[name]
    ws = m['sizes']
    src = f'../assets/img/{name}-{ws[min(1, len(ws)-1)]}.webp'
    srcset = ', '.join(f'../assets/img/{name}-{w}.webp {w}w' for w in ws)
    a = alt if alt is not None else ALT.get(name, ('', ''))[0 if L == 'en' else 1]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ''
    return (f'<img{c} src="{src}" srcset="{srcset}" sizes="{sizes}" width="{m["w"]}" height="{m["h"]}" '
            f'alt="{html.escape(a)}" {load} decoding="async">')


def t(d, L):
    return d[L]


def btn(href, label, cls='btn'):
    return f'<a class="{cls}" href="{href}"><span>{label}</span>{ARW}</a>'


WA_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><path fill="currentColor" d="M16 3C9 3 3.3 8.6 3.3 15.6c0 2.3.6 4.5 1.7 6.4L3 29l7.2-1.9c1.8 1 3.8 1.5 5.9 1.5 7 0 12.7-5.6 12.7-12.6S23 3 16 3zm0 23.1c-1.9 0-3.7-.5-5.3-1.4l-.4-.2-4.3 1.1 1.1-4.1-.3-.4c-1-1.6-1.5-3.5-1.5-5.4C5.3 9.9 10.1 5.2 16 5.2s10.6 4.7 10.6 10.5S21.9 26.1 16 26.1zm5.8-7.8c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.3-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.4.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.5c.2.2 2.4 3.6 5.8 5 .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg>'


def wa_url(num, L='en'):
    msg = 'Hello FANOVA, I would like to know more about your services.' if L == 'en' else 'مرحبًا فانوفا، أودّ معرفة المزيد عن خدماتكم.'
    from urllib.parse import quote
    return f'https://wa.me/{num.replace("+", "").replace(" ", "")}?text={quote(msg)}'


def wa_link(num, L, cls='wa-l'):
    return f'<a class="{cls}" href="{wa_url(num, L)}" target="_blank" rel="noopener" dir="ltr">{WA_SVG}<span>{num}</span></a>'


def wa_fab(L):
    lab = 'Chat with us on WhatsApp' if L == 'en' else 'تواصلوا معنا عبر واتساب'
    return f'<a class="wa-fab" href="{wa_url(CONTACT["whatsapp"][0], L)}" target="_blank" rel="noopener" aria-label="{lab}" title="{lab}">{WA_SVG}</a>'


def para(text):
    return ''.join(f'<p>{html.escape(p).replace(chr(10), "<br>")}</p>' for p in text.split('\n\n'))


# ------------------------------------------------------------------ chrome
def header(L, slug):
    u = UI[L]
    links = ''.join(f'<li><a href="{s}.html"{" aria-current=\"page\"" if (slug == s or (s == "services" and slug.startswith("svc:"))) else ""}>{en if L == "en" else ar}</a></li>' for s, en, ar in NAV[:-1])
    mlinks = ''.join(f'<li><a href="{s}.html"><i>{num(i+1, L)}</i>{en if L == "en" else ar}</a></li>' for i, (s, en, ar) in enumerate([("index", "Home", "الرئيسية")] + NAV))
    other = 'ar' if L == 'en' else 'en'
    page = 'index' if slug == 'index' else slug.replace('svc:', '')
    return f'''<a class="skip" href="#main">{u["skip"]}</a>
<header class="hdr" data-hdr>
 <div class="wrap hdr-in">
  <a class="brand" href="index.html" aria-label="FANOVA">{lockup(L)}</a>
  <nav class="nav" aria-label="Primary"><ul>{links}</ul></nav>
  <div class="hdr-act">
   <a class="lang" href="../{other}/{page}.html" lang="{other}" hreflang="{other}">{u["other"]}</a>
   {btn("contact.html", u["cta"], "btn btn-sm")}
   <button class="burger" type="button" aria-expanded="false" aria-controls="menu" data-burger><span></span><span></span><b class="sr">{u["menu"]}</b></button>
  </div>
 </div>
</header>
<div class="menu" id="menu" data-menu hidden>
 <div class="wrap menu-in">
  <ul class="menu-l">{mlinks}</ul>
  <div class="menu-c"><a href="mailto:{CONTACT["email"]}">{CONTACT["email"]}</a>{"".join(wa_link(n, L) for n in CONTACT["whatsapp"])}<a href="../{other}/{page}.html" lang="{other}">{u["other"]}</a></div>
 </div>
</div>'''


def cta_band(L):
    u = UI[L]
    return f'''<section class="cta dark" aria-labelledby="cta-h">
 <div class="cta-bg">{img("doha-dusk", L, alt="")}</div>
 <div class="wrap cta-in">
  <span class="eyebrow rv">{u["cta_eyebrow"]}</span>
  <h2 class="d2 rv" id="cta-h">{u["cta_title"]}</h2>
  <p class="lead rv">{u["cta_text"]}</p>
  <div class="acts rv">{btn("contact.html", u["cta"])}{wa_link(CONTACT["whatsapp"][0], L, "tel wa-l")}<a class="tel" href="mailto:{CONTACT["email"]}">{CONTACT["email"]}</a></div>
 </div>
</section>'''


def footer(L, slug):
    u = UI[L]
    other = 'ar' if L == 'en' else 'en'
    page = 'index' if slug == 'index' else slug.replace('svc:', '')
    ex = ''.join(f'<li><a href="{s}.html">{en if L == "en" else ar}</a></li>' for s, en, ar in NAV)
    sv = ''.join(f'<li><a href="{s["slug"]}.html">{s[L]["name"]}</a></li>' for s in SERVICES[:6])
    sv2 = ''.join(f'<li><a href="{s["slug"]}.html">{s[L]["name"]}</a></li>' for s in SERVICES[6:])
    year = '٢٠٢٦' if L == 'ar' else '2026'
    return f'''<footer class="ftr dark">
 <div class="wrap">
  <div class="ftr-top">
   <div class="ftr-brand">{lockup(L, "ftr-svg")}<p class="ftr-tag">{u["tagline"]}</p></div>
   <nav class="ftr-cols" aria-label="Footer">
    <div><h3>{u["explore"]}</h3><ul>{ex}</ul></div>
    <div><h3>{PRACTICES[0][L]["name"]}</h3><ul>{sv}</ul></div>
    <div><h3>{PRACTICES[1][L]["name"]}</h3><ul>{sv2}</ul></div>
    <div><h3>{u["contact"]}</h3><ul>{"".join(f"<li>{wa_link(n, L)}</li>" for n in CONTACT["whatsapp"])}<li><a href="mailto:{CONTACT["email"]}">{CONTACT["email"]}</a></li><li>{CONTACT["addr"][L]}</li><li>{CONTACT["hours"][L]}</li></ul></div>
   </nav>
  </div>
  <div class="ftr-bot"><p>© {year} {u["rights"]}</p><p><a href="privacy.html">{u["privacy"]}</a> · <a href="sitemap.html">{"Sitemap" if L == "en" else "خريطة الموقع"}</a> · <a href="../{other}/{page}.html" lang="{other}">{u["other"]}</a> · <a href="#top" data-top>{u["back_top"]} ↑</a></p></div>
 </div>
</footer>'''


def page(L, slug, title, desc, body, og='mia-arches'):
    other = 'ar' if L == 'en' else 'en'
    p = 'index' if slug == 'index' else slug.replace('svc:', '')
    full = 'FANOVA' if slug == 'index' else f'{title} · FANOVA'
    if slug == 'index':
        full = 'FANOVA · ' + ('Management Consultancy & Training, Doha' if L == 'en' else 'للاستشارات الإدارية والتدريب، الدوحة')
    return f'''<!doctype html>
<html lang="{L}" dir="{"rtl" if L == "ar" else "ltr"}" id="top">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(full)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#2B0B2A">
<link rel="canonical" href="{SITE_URL}/{L}/{p}.html">
<link rel="alternate" hreflang="en" href="{SITE_URL}/en/{p}.html"><link rel="alternate" hreflang="ar" href="{SITE_URL}/ar/{p}.html"><link rel="alternate" hreflang="x-default" href="{SITE_URL}/en/{p}.html">
<meta property="og:title" content="{html.escape(full)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE_URL}/assets/img/{og}-1600.webp"><meta property="og:type" content="website"><meta property="og:url" content="{SITE_URL}/{L}/{p}.html"><meta property="og:locale" content="{"ar_QA" if L == "ar" else "en_GB"}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" href="../assets/logo/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="../apple-touch-icon.png"><link rel="manifest" href="../site.webmanifest">
<link rel="preload" href="../assets/fonts/{"amiri-400" if L == "ar" else "bodoni-moda"}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/css/site.css?v={VER}">
<script>document.documentElement.classList.add('js')</script>
</head>
<body class="pg-{p.split('-')[0] if not slug.startswith('svc:') else 'svc'}">
{header(L, slug)}
<main id="main">
{body}
</main>
{footer(L, slug)}
{wa_fab(L)}
<script src="../assets/js/site.js?v={VER}" defer></script>
</body>
</html>'''


def page_hero(L, eyebrow, title, lead, image, crumbs=None, extra=''):
    cr = ''
    if crumbs:
        cr = '<nav class="crumbs rv" aria-label="Breadcrumb"><a href="index.html">' + UI[L]['home'] + '</a>' + ''.join(
            f'<span>/</span>' + (f'<a href="{h}">{n}</a>' if h else f'<span aria-current="page">{n}</span>') for n, h in crumbs) + '</nav>'
    return f'''<section class="phero dark" aria-labelledby="ph-h">
 <div class="phero-img">{img(image, L, "(min-width: 900px) 50vw, 100vw", eager=True)}</div>
 <div class="wrap phero-in">
  {cr}
  <span class="eyebrow rv">{eyebrow}</span>
  <h1 class="d1 rv" id="ph-h">{title}</h1>
  <p class="lead rv">{lead}</p>
  {extra}
 </div>
</section>'''


def sec_head(L, eyebrow, title, text='', cls=''):
    tx = f'<p class="sec-text rv">{text}</p>' if text else ''
    return f'<div class="sec-head {cls}"><div><span class="eyebrow rv">{eyebrow}</span><h2 class="d2 rv">{title}</h2></div>{tx}</div>'


# ------------------------------------------------------------------ shared blocks
def signature_block(L):
    en = L == 'en'
    steps = [('Discover', 'Your identity as a trainer: values, voice and the audience you serve best.'),
             ('Distinguish', 'What makes you different, read from your own experience, with an AI assistant that analyses your CV to surface strengths, competencies and growth areas.'),
             ('Imprint', 'Your professional fingerprint: a clear specialism, a defined audience and a plan to take it further.')]
    steps_ar = [('اكتشاف', 'هويتك كمدرّب: قيمك، وصوتك، والجمهور الذي تخدمه على أفضل وجه.'),
                ('تميّز', 'ما يجعلك مختلفًا، مقروءًا من تجربتك أنت، بمساعدة وكيل ذكي يحلّل سيرتك الذاتية ليُبرز نقاط القوة والكفاءات وفرص التطوير.'),
                ('بصمة', 'بصمتك المهنية: تخصص واضح، وجمهور محدّد، وخطة تمضي بها أبعد.')]
    st = steps if en else steps_ar
    lis = ''.join(f'<li class="rv"><i>{num(i+1, L)}</i><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(st))
    q = VOICES[0]
    return f'''<section class="sig dark" aria-labelledby="sig-h">
 <div class="wrap sig-in">
  <div class="sig-art" aria-hidden="true">{fingerprint()}</div>
  <div class="sig-copy">
   <span class="eyebrow rv">{"Signature workshop" if en else "ورشتنا المميّزة"}</span>
   <h2 class="d2 rv" id="sig-h">{"The Trainer’s<br><em>Fingerprint.</em>" if en else "بصمة<br><em>المدرب.</em>"}</h2>
   <p class="lead rv">{"A guided journey for trainers and coaches: from discovering who you are in the room, to understanding what makes you distinctive, to crafting a professional fingerprint that is yours alone." if en else "رحلة موجَّهة للمدربين والكوتشز: من اكتشاف من أنت في القاعة، إلى فهم ما يميّزك، وصولًا إلى صناعة بصمة مهنية لا تشبه أحدًا سواك."}</p>
   <ol class="sig-steps">{lis}</ol>
   <figure class="sig-quote rv" lang="ar" dir="rtl"><blockquote>«{q["pull"]}»</blockquote><figcaption>{q["name"]}</figcaption></figure>
   <div class="acts rv">{btn("contact.html", UI[L]["cta"])}<a class="link" href="voices.html">{"Read what participants said" if en else "اقرؤوا ما قاله المشاركون"} {ARW}</a></div>
  </div>
 </div>
</section>'''


def fingerprint():
    """Broken concentric rings drawn in gold on scroll: a quiet fingerprint."""
    import math
    cx, cy, paths = 200, 236, []
    for i in range(15):
        r = 12 + i * 12.5
        gc = math.radians((i * 53 + 200) % 360)          # where this ring breaks
        gw = math.radians(28 + (i * 17) % 34)            # how wide the break is
        segs = [(gc + gw / 2, gc + 2 * math.pi - gw / 2)]
        if i % 4 == 2:                                   # a second small break on some rings
            m = (segs[0][0] + segs[0][1]) / 2
            segs = [(segs[0][0], m - .16), (m + .16, segs[0][1])]
        for a0, a1 in segs:
            n = max(12, int((a1 - a0) * r / 6))
            pts = [(cx + r * .8 * math.cos(a0 + (a1 - a0) * k / n), cy + r * 1.06 * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
            paths.append('<path d="M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" style="--i:{i}"/>')
    return (f'<svg class="fp" viewBox="0 0 400 470" fill="none" stroke="currentColor" stroke-width="1.15" stroke-linecap="round">{"".join(paths)}'
            '<g class="fp-star"><path d="M336,60C337,80 337,80 351,83C337,86 337,86 336,106C335,86 335,86 321,83C335,80 335,80 336,60Z" fill="currentColor" stroke="none"/></g></svg>')


def founders_block(L, full=False):
    """The two founders (main block). Home shows the first bio paragraph; About shows all."""
    en = L == 'en'
    cards = ''
    for f in TEAM[:2]:
        d = f[L]
        paras = d['bio'] if full else d['bio'][:1]
        bio = ''.join(f'<p class="fnd-bio">{p}</p>' for p in paras)
        cards += f'''<article class="fnd rv">
   <div class="fnd-img arch">{img(f["img"], L, "(min-width: 900px) 30vw, 80vw", alt=d["name"])}</div>
   <h3 class="fnd-name">{d["name"]}</h3><p class="fnd-role">{d["role"]}</p>
   {bio}
  </article>'''
    more = '' if full else f'<div class="acts rv">{btn("about.html", "Read our story" if en else "اقرؤوا قصتنا", "link")}</div>'
    return f'''<section class="founders" aria-labelledby="fn-h">
 <div class="wrap fn-in">
  <div class="fn-copy">
   <span class="eyebrow rv">{"The founders" if en else "المؤسِّستان"}</span>
   <h2 class="d2 rv" id="fn-h">{"Founded in Doha<br><em>by two women.</em>" if en else "أسّستها في الدوحة<br><em>امرأتان.</em>"}</h2>
   <p class="sec-text rv">{"FANOVA takes its name from theirs: <b>FA</b>tima and <b>FA</b>wzia. Two names that begin with the same two letters, and one shared conviction: that organisations grow when their people do." if en else "يحمل اسم فانوفا اسميهما: فاطمة (<bdi dir='ltr'><b>FA</b>tima</bdi>) وفوزية (<bdi dir='ltr'><b>FA</b>wzia</bdi>). اسمان يبدآن بالحرفين نفسيهما، وقناعة واحدة: أن المؤسسات تكبر حين يكبر أهلها."}</p>
   {more}
  </div>
  <div class="fn-cards{"" if full else " short"}">{cards}</div>
 </div>
</section>'''


def coaches_block(L, full=True):
    """Our coaches: the experts & consultants who work alongside the founders."""
    en = L == 'en'
    cards = ''
    for f in TEAM[2:]:
        d = f[L]
        paras = d['bio'] if full else d['bio'][:2]
        bio = ''.join(f'<p class="fnd-bio">{p}</p>' for p in paras)
        cards += f'''<article class="coach rv">
   <div class="coach-img arch">{img(f["img"], L, "(min-width: 900px) 18vw, 40vw", alt=d["name"])}</div>
   <div class="coach-b"><h3 class="fnd-name">{d["name"]}</h3><p class="fnd-role">{d["role"]}</p>{bio}</div>
  </article>'''
    return f'''<section class="coaches" aria-labelledby="co-h">
 <div class="wrap">
  {sec_head(L, "Our coaches" if en else "الكوتشز", "Experts &amp; consultants<br><em>beside the founders.</em>" if en else "فريق الخبراء والمستشارين<br><em>إلى جانب المؤسِّستين.</em>", "Certified coaches and trainers who deliver FANOVA programmes and one-to-one sessions with the same care for people." if en else "كوتشز ومدربون معتمدون يقدّمون برامج فانوفا وجلساتها الفردية بالعناية نفسها بالإنسان.", "row")}
  <div class="coach-list">{cards}</div>
 </div>
</section>'''


def voice_card(v, L, clamp=True, idx=0):
    who = v['name']
    ctx = v['ctx_en'] if L == 'en' else v['ctx_ar']
    av = f'<span class="v-av">{img(v["img"], L, "64px")}</span>' if v.get('img') else f'<span class="v-av v-ini" aria-hidden="true">{who.replace("د. ", "").replace("كوتش ", "")[0]}</span>'
    en_name = f'<span class="v-en" lang="en" dir="ltr">{v["en_name"]}</span>' if L == 'en' else ''
    cl = ' clamp' if clamp else ''
    more = f'<a class="v-more" href="voices.html#v{idx}">{UI[L]["read_more"]} {ARW}</a>' if clamp else ''
    return f'''<figure class="voice{cl}" id="v{idx}">
  <span class="v-q" aria-hidden="true">”</span>
  <blockquote lang="ar" dir="rtl">{para(v["text"])}</blockquote>
  {more}
  <figcaption>{av}<span class="v-who"><b lang="ar" dir="rtl">{who}</b>{en_name}<span class="v-ctx">{ctx}</span></span></figcaption>
 </figure>'''


def voices_rail(L):
    en = L == 'en'
    cards = ''.join(f'<li class="rail-i">{voice_card(v, L, True, i)}</li>' for i, v in enumerate(VOICES) if v.get('feat'))
    return f'''<section class="voices" aria-labelledby="vo-h">
 <div class="wrap">
  <div class="sec-head row">
   <div><span class="eyebrow rv">{"Voices" if en else "شهادات"}</span>
   <h2 class="d2 rv" id="vo-h">{"In their<br><em>own words.</em>" if en else "بكلماتهم<br><em>هم.</em>"}</h2></div>
   <div class="rail-ctl rv"><p class="sec-text">{"Trainers, coaches and professionals who have worked with FANOVA. Shared in Arabic, as they wrote them." if en else "مدربون وكوتشز ومهنيون عملوا مع فانوفا. ننشر كلماتهم كما كتبوها."}</p>
    <div class="rail-btns"><button type="button" class="rbtn prev" data-rail-prev aria-label="{"Previous" if en else "السابق"}">{ARW}</button><button type="button" class="rbtn" data-rail-next aria-label="{"Next" if en else "التالي"}">{ARW}</button></div></div>
  </div>
 </div>
 <ul class="rail" data-rail>{cards}</ul>
 <div class="wrap"><div class="acts rv">{btn("voices.html", "All testimonials" if en else "كل الشهادات", "link")}</div></div>
</section>'''


def practice_cards(L):
    out = ''
    for i, pr in enumerate(PRACTICES):
        d = pr[L]
        items = ''.join(f'<li><a href="{s["slug"]}.html"><i>{num(j+1 + i*6, L)}</i><span>{s[L]["name"]}</span>{ARW}</a></li>' for j, s in enumerate([x for x in SERVICES if x['p'] == pr['key']]))
        out += f'''<article class="prac rv">
   <div class="prac-img">{img(pr["img"], L, "(min-width: 900px) 46vw, 100vw")}<span class="prac-n">{num(i+1, L)}</span></div>
   <div class="prac-body"><h3 class="d3">{d["name"]}</h3><p>{d["text"]}</p><ul class="svc-list">{items}</ul></div>
  </article>'''
    return out


def steps_block(L, detailed=False):
    en = L == 'en'
    lis = ''
    for i, s in enumerate(STEPS):
        a, b, c = s[L]
        rec = f'<p class="rcv"><span>{"You receive" if en else "تحصلون على"}</span>{c}</p>' if detailed else ''
        lis += f'<li class="step rv" style="--d:{i}"><i>{num(i+1, L)}</i><h3>{a}</h3><p>{b}</p>{rec}</li>'
    return f'<ol class="steps">{lis}</ol>'


# ------------------------------------------------------------------ pages
def home(L):
    en = L == 'en'
    u = UI[L]
    hero = f'''<section class="hero dark" aria-labelledby="hero-h">
 <div class="hero-bg">{img("night-sky", L, "100vw", eager=True)}</div>
 <div class="wrap hero-in">
  <div class="hero-copy">
   <span class="eyebrow rv">{"Management Consultancy & Training · Doha" if en else "للاستشارات الإدارية والتدريب · الدوحة"}</span>
   <h1 class="d0" id="hero-h"><span class="ln"><span>{"Your light," if en else "نوركم،"}</span></span><span class="ln"><em>{"reaching further." if en else "يصل أبعد."}</em></span></h1>
   <p class="lead rv">{"FANOVA is a Qatari management consultancy and training centre that puts people first. We develop individuals, and through them, organisations grow." if en else "فانوفا مركز قطري للاستشارات الإدارية والتدريب يضع الإنسان أولًا. نطوّر الأفراد، ومن خلالهم تنمو المؤسسات."}</p>
   <div class="acts rv">{btn("contact.html", u["cta"])}<a class="link" href="services.html">{"Explore our services" if en else "اكتشفوا خدماتنا"} {ARW}</a></div>
  </div>
  <div class="hero-art">{hero_mark()}</div>
 </div>
 <div class="wrap"><ul class="creds">{"".join(f"<li>{x}</li>" for x in (["Consulting", "Training", "Coaching", "Arabic & English", "West Bay, Doha"] if en else ["استشارات", "تدريب", "إرشاد", "بالعربية والإنجليزية", "الخليج الغربي، الدوحة"]))}</ul></div>
</section>'''

    statement = f'''<section class="intro" aria-labelledby="in-h">
 <div class="wrap intro-in">
  <div class="intro-copy">
   <span class="eyebrow rv">{"What we believe" if en else "ما نؤمن به"}</span>
   <h2 class="statement" id="in-h" data-lit>{"An organisation is only as bright as the people inside it. So we begin with the person: we listen, we develop, and we stay until the change holds." if en else "لا تلمع مؤسسة إلا بقدر ما يلمع أهلها. لذلك نبدأ من الإنسان: نُصغي، ونطوّر، ونبقى حتى يثبت التغيير."}</h2>
   <p class="sign rv">{"When you shine, everyone around you shines." if en else "حين تلمع أنت، يلمع كلّ من حولك."}</p>
  </div>
  <div class="collage one">
   <div class="c1 arch rv">{img("abaya-window", L, "(min-width: 900px) 32vw, 90vw")}</div>
  </div>
 </div>
</section>'''

    practices = f'''<section class="practices" aria-labelledby="pr-h">
 <div class="wrap">
  {sec_head(L, "What we do" if en else "ما نقدّمه", "Two practices.<br><em>One standard of care.</em>" if en else "مساران،<br><em>ومعيار واحد من العناية.</em>", "Twelve services, from leadership programmes to company formation and bilingual websites. Each one is delivered with the same attention to people." if en else "اثنتا عشرة خدمة، من برامج القيادة إلى تأسيس الشركات والمواقع ثنائية اللغة. وكلّها تُقدَّم بالعناية نفسها بالإنسان.", "row")}
  <div class="pracs">{practice_cards(L)}</div>
 </div>
</section>'''

    approach = f'''<section class="approach" aria-labelledby="ap-h">
 <div class="wrap">
  {sec_head(L, "How we work" if en else "كيف نعمل", "We find the light in a person,<br><em>then carry it further.</em>" if en else "نكشف النور في الإنسان،<br><em>ثم نمدّه أبعد.</em>", "", "row")}
  {steps_block(L)}
  <div class="acts rv">{btn("approach.html", "See our approach" if en else "تعرّفوا على منهجيتنا", "link")}</div>
 </div>
</section>'''

    why_items = ''.join(f'<li class="rv"><i>{num(i+1, L)}</i><h3>{w[L][0]}</h3><p>{w[L][1]}</p></li>' for i, w in enumerate(WHY))
    doha = f'''<section class="doha dark" aria-labelledby="dh-h">
 <div class="doha-bg">{img("mia-arches", L)}</div>
 <div class="wrap doha-in">
  <span class="eyebrow rv">{"Why FANOVA" if en else "لماذا فانوفا"}</span>
  <h2 class="d1 rv" id="dh-h">{"Rooted in Doha.<br><em>Fluent in two languages.</em>" if en else "جذورنا في الدوحة،<br><em>ولغتنا لغتان.</em>"}</h2>
  <ol class="why">{why_items}</ol>
 </div>
</section>'''

    ind_cards = ''.join(f'''<li class="ind rv"><a href="industries.html#i{i+1}">{img(x["img"], L, "(min-width: 900px) 24vw, 50vw")}<span class="ind-t"><i>{num(i+1, L)}</i>{x[L][0]}</span></a></li>''' for i, x in enumerate(INDUSTRIES))
    industries = f'''<section class="industries" aria-labelledby="id-h">
 <div class="wrap">
  {sec_head(L, "Where we work" if en else "أين نعمل", "Eight sectors.<br><em>One approach, adapted.</em>" if en else "ثمانية قطاعات،<br><em>ومنهج واحد يتكيّف معها.</em>", "", "row")}
  <ul class="inds">{ind_cards}</ul>
 </div>
</section>'''
    body = hero + statement + practices + signature_block(L) + founders_block(L) + voices_rail(L) + approach + coaches_block(L, False) + doha + industries + cta_band(L)
    return page(L, 'index', 'Home', "FANOVA is a Qatari management consultancy and training centre in West Bay, Doha. Consulting, training and coaching that put people first, in Arabic and English." if en else "فانوفا مركز قطري للاستشارات الإدارية والتدريب في الخليج الغربي بالدوحة. استشارات وتدريب وإرشاد تضع الإنسان أولًا، بالعربية والإنجليزية.", body)


def about(L):
    en = L == 'en'
    h = page_hero(L, "About FANOVA" if en else "عن فانوفا", "People first,<br><em>then the organisation.</em>" if en else "الإنسان أولًا،<br><em>ثم مؤسسته.</em>",
                  "FANOVA is a Qatari management consultancy and training centre. We develop individuals, and through them, organisations grow." if en else "فانوفا مركز قطري للاستشارات الإدارية والتدريب. نطوّر الأفراد، ومن خلالهم تنمو المؤسسات.",
                  'ab-women', [("About" if en else "من نحن", None)])
    who = f'''<section class="who" aria-labelledby="wh-h">
 <div class="wrap two">
  <div><span class="eyebrow rv">{"Who we are" if en else "من نحن"}</span><h2 class="d2 rv" id="wh-h">{"A consultancy and training centre, <em>built around people.</em>" if en else "مركز للاستشارات والتدريب، <em>يضع الإنسان في قلب عمله.</em>"}</h2></div>
  <div class="prose rv">{"<p>FANOVA was founded to do one thing well: help people grow, so that the organisations they belong to grow with them. We bring management consulting and professional training together, because advice only matters when people are able to act on it.</p><p>We work with government entities, companies and family businesses, and with individuals at every stage of their careers. Our work is practical, bilingual and quietly thorough.</p>" if en else "<p>تأسست فانوفا لتتقن أمرًا واحدًا: أن تساعد الإنسان على أن يكبر، فتكبر معه المؤسسة التي ينتمي إليها. نجمع الاستشارات الإدارية والتدريب المهني، لأن النصيحة لا قيمة لها ما لم يكن الناس قادرين على العمل بها.</p><p>نعمل مع الجهات الحكومية، والشركات، والأعمال العائلية، ومع الأفراد في كل مراحل مسيرتهم المهنية. عملنا عمليّ، وثنائي اللغة، ومتقن بهدوء.</p>"}</div>
 </div>
 <div class="wrap vm">
  <div class="vm-c rv"><span class="eyebrow">{"Our vision" if en else "رؤيتنا"}</span><p class="d3">{"To be the most trusted name in Qatar and the Gulf for developing people and organisations." if en else "أن نكون الاسم الأكثر ثقة في قطر والخليج في تطوير الإنسان والمؤسسات."}</p></div>
  <div class="vm-img rv">{img("mia-dhows", L, "(min-width: 900px) 33vw, 100vw")}</div>
  <div class="vm-c rv"><span class="eyebrow">{"Our mission" if en else "رسالتنا"}</span><p class="d3">{"To reveal and develop the potential in people and organisations, through practical consulting and training that create lasting impact." if en else "أن نكشف الإمكانات الكامنة في الأفراد والمؤسسات ونطوّرها، عبر استشارات وتدريب عمليّ يصنع أثرًا يدوم."}</p></div>
 </div>
</section>'''
    story = f'''<section class="story dark" aria-labelledby="st-h">
 <div class="wrap story-in">
  <div class="story-mark">{mark("mark big")}</div>
  <div class="story-copy">
   <span class="eyebrow rv">{"The name" if en else "قصة الاسم"}</span>
   <h2 class="d2 rv" id="st-h">{"Why <em>FANOVA?</em>" if en else "لماذا <em>فانوفا؟</em>"}</h2>
   {"".join(f'<p class="rv">{p}</p>' for p in NAME_STORY[L])}
  </div>
 </div>
</section>'''
    vals = ''.join(f'<li class="rv"><i>{num(i+1, L)}</i><h3>{v[L][0]}</h3><p>{v[L][1]}</p></li>' for i, v in enumerate(VALUES))
    values = f'''<section class="values" aria-labelledby="va-h">
 <div class="wrap">
  {sec_head(L, "Our values" if en else "قيمنا", "Five values<br><em>we hold ourselves to.</em>" if en else "خمس قيم<br><em>نحاسب أنفسنا عليها.</em>", "Wise, warm, refined, confident, inspiring: the character we bring into every room. Calm, never loud. Clear, never complicated. Encouraging, never superior." if en else "حكيمة، دافئة، راقية، واثقة، مُلهِمة: هذه هي الشخصية التي نحملها إلى كل قاعة. هادئة لا صاخبة، واضحة لا معقّدة، مشجّعة لا متعالية.", "row")}
  <ol class="vals">{vals}</ol>
 </div>
</section>'''
    body = h + who + founders_block(L, True) + coaches_block(L) + story + values + voices_rail(L) + cta_band(L)
    return page(L, 'about', 'About' if en else 'من نحن', "FANOVA was founded in Doha by Fatima Aboud and Fawzia Al-Shamali to bring management consulting and professional training together, with people first." if en else "أسّست فاطمة عبود وفوزية الشمالي فانوفا في الدوحة لتجمع الاستشارات الإدارية والتدريب المهني، والإنسان أولًا.", body, 'ab-women')


def services(L):
    en = L == 'en'
    h = page_hero(L, "Services" if en else "خدماتنا", "Twelve services.<br><em>Two practices.</em>" if en else "اثنتا عشرة خدمة،<br><em>في مسارين.</em>",
                  "Whether you are developing leaders, restructuring a department or launching a new venture, we start with the same question: what do your people need to succeed?" if en else "سواء كنتم تُعدّون قادة، أو تعيدون هيكلة إدارة، أو تطلقون مشروعًا جديدًا، نبدأ بالسؤال نفسه: ماذا يحتاج فريقكم لينجح؟",
                  'westbay', [("Services" if en else "خدماتنا", None)])
    blocks = ''
    for pi, pr in enumerate(PRACTICES):
        cards = ''
        for j, s in enumerate([x for x in SERVICES if x['p'] == pr['key']]):
            n = j + 1 + pi * 6
            cards += f'''<li class="scard rv"><a href="{s["slug"]}.html">
     <span class="scard-img">{img(s["img"], L, "(min-width: 1100px) 30vw, (min-width: 700px) 45vw, 100vw")}</span>
     <span class="scard-b"><i>{num(n, L)}</i><h3>{s[L]["name"]}</h3><p>{s[L]["short"]}</p><span class="scard-go">{UI[L]["read_more"]} {ARW}</span></span></a></li>'''
        blocks += f'''<section class="svc-group" aria-labelledby="pg{pi}">
 <div class="wrap">
  <div class="sec-head row"><div><span class="eyebrow rv">{UI[L]["practice"]} {num(pi+1, L)}</span><h2 class="d2 rv" id="pg{pi}">{pr[L]["name"]}</h2></div><p class="sec-text rv">{pr[L]["text"]}</p></div>
  <ul class="scards">{cards}</ul>
 </div>
</section>'''
    body = h + blocks + cta_band(L)
    return page(L, 'services', 'Services' if en else 'خدماتنا', "Twelve FANOVA services across Management & Development and Business & Digital: training, leadership, consulting, HR, governance, company formation, branding, websites, apps and marketing." if en else "اثنتا عشرة خدمة من فانوفا في مساري الإدارة والتطوير والأعمال والحلول الرقمية.", body, 'westbay')


def service_page(L, s):
    en = L == 'en'
    d = s[L]
    idx = SERVICES.index(s)
    pr = next(p for p in PRACTICES if p['key'] == s['p'])
    nxt = SERVICES[(idx + 1) % len(SERVICES)]
    h = page_hero(L, f'{UI[L]["service"]} {num(idx+1, L)} · {pr[L]["name"]}', d['name'], d['short'], s['img'],
                  [("Services" if en else "خدماتنا", "services.html"), (d['name'], None)])
    fors = ''.join(f'<li>{x}</li>' for x in d['for_'])
    inc = ''.join(f'<li class="rv"><i>{num(i+1, L)}</i>{x}</li>' for i, x in enumerate(d['inc']))
    rel = [x for x in SERVICES if x['p'] == s['p'] and x is not s][:3]
    rels = ''.join(f'''<li class="scard rv"><a href="{r["slug"]}.html"><span class="scard-img">{img(r["img"], L, "(min-width: 900px) 30vw, 100vw")}</span><span class="scard-b"><i>{num(SERVICES.index(r)+1, L)}</i><h3>{r[L]["name"]}</h3><p>{r[L]["short"]}</p><span class="scard-go">{UI[L]["read_more"]} {ARW}</span></span></a></li>''' for r in rel)
    body = h + f'''<section class="svc-intro" aria-label="{d["name"]}">
 <div class="wrap two">
  <div class="prose big rv"><p>{d["long"]}</p></div>
  <aside class="for rv"><h2 class="eyebrow">{UI[L]["for_whom"]}</h2><ul>{fors}</ul></aside>
 </div>
</section>
<section class="svc-inc" aria-labelledby="inc-h">
 <div class="wrap two">
  <div class="svc-inc-img arch rv">{img(s["img2"], L, "(min-width: 900px) 40vw, 100vw")}</div>
  <div><span class="eyebrow rv">{UI[L]["includes"]}</span><h2 class="d2 rv" id="inc-h">{"Four parts,<br><em>one result.</em>" if en else "أربعة عناصر،<br><em>ونتيجة واحدة.</em>"}</h2><ol class="inc">{inc}</ol></div>
 </div>
</section>
<section class="outcome dark" aria-label="{UI[L]["outcome"]}">
 <div class="wrap"><span class="eyebrow rv">{UI[L]["outcome"]}</span><p class="d1 rv">{d["out"]}</p><div class="acts rv">{btn("contact.html", UI[L]["discuss"])}</div></div>
</section>
<section class="approach compact" aria-labelledby="ap-h">
 <div class="wrap">{sec_head(L, "How we work" if en else "كيف نعمل", "Listen, diagnose,<br><em>design, accompany.</em>" if en else "نُصغي، نُشخّص،<br><em>نُصمّم، نُرافق.</em>", "", "row")}{steps_block(L)}</div>
</section>
<section class="related" aria-labelledby="rl-h">
 <div class="wrap">
  <div class="sec-head row"><div><span class="eyebrow rv">{pr[L]["name"]}</span><h2 class="d2 rv" id="rl-h">{UI[L]["related"]}</h2></div>
  <a class="nextsvc rv" href="{nxt["slug"]}.html"><span>{UI[L]["next"]}</span><b>{nxt[L]["name"]}</b>{ARW}</a></div>
  <ul class="scards">{rels}</ul>
 </div>
</section>''' + cta_band(L)
    return page(L, 'svc:' + s['slug'], d['name'], d['short'] + ' ' + d['out'], body, s['img'])


def academy(L):
    en = L == 'en'
    h = page_hero(L, "FANOVA Academy" if en else "أكاديمية فانوفا", "Learning that<br><em>stays with you.</em>" if en else "تعلّمٌ<br><em>يبقى معكم.</em>",
                  "Workshops, in-house programmes and one-to-one coaching, in Arabic and English. Every programme starts from a real need and ends with something you can use the next day." if en else "ورش، وبرامج داخلية، وإرشاد فردي، بالعربية والإنجليزية. كل برنامج يبدأ من احتياج حقيقي، وينتهي بما يمكنكم استخدامه في اليوم التالي.",
                  'ac-workshop', [("Academy" if en else "الأكاديمية", None)])
    fm = ''.join(f'''<li class="fmt rv"><div class="fmt-img">{img(f["img"], L, "(min-width: 900px) 30vw, 100vw")}</div><i>{num(i+1, L)}</i><h3>{f[L][0]}</h3><p>{f[L][1]}</p></li>''' for i, f in enumerate(FORMATS))
    formats = f'''<section class="formats" aria-labelledby="fm-h">
 <div class="wrap">{sec_head(L, "Formats" if en else "أشكال التعلّم", "Three ways<br><em>to learn with us.</em>" if en else "ثلاث طرق<br><em>للتعلّم معنا.</em>", "", "row")}<ul class="fmts">{fm}</ul></div>
</section>'''
    pg = ''.join(f'<li class="rv"><i>{num(i+1, L)}</i><h3>{p[L][0]}</h3><span>{p[L][1]}</span></li>' for i, p in enumerate(PROGRAMMES))
    progs = f'''<section class="progs" aria-labelledby="pg-h">
 <div class="wrap two">
  <div><span class="eyebrow rv">{"Programmes" if en else "البرامج"}</span><h2 class="d2 rv" id="pg-h">{"Programmes we<br><em>design and deliver.</em>" if en else "برامج<br><em>نصمّمها ونقدّمها.</em>"}</h2>
  <p class="sec-text rv">{"Each programme is shaped around your team after a short needs analysis, and can run at your premises, at our centre in West Bay, or online. Tell us what you need and we will propose a format and timing." if en else "يُصاغ كل برنامج حول فريقكم بعد تحليل مختصر للاحتياج، ويمكن تقديمه في مقرّكم، أو في مركزنا بالخليج الغربي، أو عن بُعد. أخبرونا بما تحتاجونه وسنقترح الشكل والتوقيت."}</p>
  <div class="acts rv">{btn("contact.html", UI[L]["cta"])}</div></div>
  <ol class="plist">{pg}</ol>
 </div>
</section>'''
    body = h + signature_block(L) + formats + coaches_block(L, False) + progs + voices_rail(L) + cta_band(L)
    return page(L, 'academy', 'Academy' if en else 'الأكاديمية', "FANOVA Academy: The Trainer’s Fingerprint signature workshop, in-house programmes and one-to-one coaching in Arabic and English." if en else "أكاديمية فانوفا: ورشة بصمة المدرب، والبرامج الداخلية، والإرشاد الفردي بالعربية والإنجليزية.", body, 'ac-workshop')


def approach(L):
    en = L == 'en'
    h = page_hero(L, "Our approach" if en else "منهجيتنا", "Listen first.<br><em>Then stay until it holds.</em>" if en else "نُصغي أولًا،<br><em>ونبقى حتى يثبت الأثر.</em>",
                  "Four phases, the same in every engagement, whether we are designing a leadership programme or a governance framework. What changes is what we find, and what your people need." if en else "أربع مراحل ثابتة في كل مشروع، سواء صمّمنا برنامجًا للقيادة أو إطارًا للحوكمة. ما يتغيّر هو ما نكتشفه، وما يحتاجه فريقكم.",
                  'od-glass', [("Approach" if en else "منهجيتنا", None)])
    pr = [("We say it simply.", "If a recommendation cannot be explained in one page, it is not ready."), ("We build capability, not dependency.", "Every engagement leaves your people more able than before."), ("We measure what remains.", "Success is judged months later, not on the day of the final presentation.")] if en else [("نقولها ببساطة.", "إن لم تُشرح التوصية في صفحة واحدة، فهي ليست جاهزة بعد."), ("نبني القدرة، لا الاعتماد علينا.", "كل مشروع يترك فريقكم أقدر مما كان."), ("نقيس ما يبقى.", "يُقاس النجاح بعد أشهر، لا في يوم العرض الأخير.")]
    prl = ''.join(f'<li class="rv"><i>{num(i+1, L)}</i><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(pr))
    ways = [("Advisory engagement", "A defined project with a clear scope, timeline and deliverables."), ("Training programme", "Workshops or in-house programmes designed around your teams."), ("Retained partnership", "Ongoing access to senior advice, month by month, as your needs evolve."), ("Individual coaching", "One-to-one development for leaders and professionals who want to grow.")] if en else [("مشروع استشاري", "مشروع محدد النطاق والمدة والمخرجات."), ("برنامج تدريبي", "ورش أو برامج داخلية مصمّمة حول فرقكم."), ("شراكة مستمرة", "وصول دائم إلى المشورة، شهرًا بعد شهر، مع تطوّر احتياجاتكم."), ("إرشاد فردي", "تطوير فردي للقادة والمهنيين الذين يريدون أن يكبروا.")]
    wl = ''.join(f'<li class="rv"><i>{num(i+1, L)}</i><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(ways))
    faq = ''.join(f'<details class="faq rv"><summary>{f[L][0]}<span aria-hidden="true"></span></summary><p>{f[L][1]}</p></details>' for f in FAQ)
    body = h + f'''<section class="approach" aria-labelledby="ap-h">
 <div class="wrap">{sec_head(L, "The four phases" if en else "المراحل الأربع", "One path,<br><em>walked together.</em>" if en else "طريق واحد،<br><em>نسلكه معًا.</em>", "", "row")}{steps_block(L, True)}</div>
</section>
<section class="principles dark" aria-labelledby="pp-h">
 <div class="pp-bg">{img("doha-arch", L, alt="")}</div>
 <div class="wrap">{sec_head(L, "Principles" if en else "مبادئنا", "Three rules<br><em>we do not bend.</em>" if en else "ثلاث قواعد<br><em>لا نتنازل عنها.</em>")}<ol class="why">{prl}</ol></div>
</section>
<section class="ways" aria-labelledby="wy-h">
 <div class="wrap">{sec_head(L, "Ways to work with us" if en else "طرق العمل معنا", "Choose the shape<br><em>that fits.</em>" if en else "اختاروا الشكل<br><em>الذي يناسبكم.</em>", "", "row")}<ol class="vals four">{wl}</ol></div>
</section>
<section class="faqs" aria-labelledby="fq-h">
 <div class="wrap two"><div>{sec_head(L, "Questions" if en else "أسئلة", "Before<br><em>we begin.</em>" if en else "قبل<br><em>أن نبدأ.</em>")}</div><div class="faq-l">{faq}</div></div>
</section>''' + cta_band(L)
    return page(L, 'approach', 'Approach' if en else 'منهجيتنا', "How FANOVA works: listen, diagnose, design and accompany, until the change holds." if en else "كيف تعمل فانوفا: نُصغي، نُشخّص، نُصمّم، ونُرافق حتى يثبت التغيير.", body, 'od-glass')


def industries(L):
    en = L == 'en'
    h = page_hero(L, "Industries" if en else "القطاعات", "Different sectors.<br><em>The same respect for people.</em>" if en else "قطاعات مختلفة،<br><em>واحترام واحد للإنسان.</em>",
                  "Every sector has its own language, pressures and rules. We take the time to learn them, so that our advice fits the reality you work in." if en else "لكلّ قطاع لغته وضغوطه وقواعده. نأخذ الوقت لنتعلّمها، حتى تناسب مشورتنا الواقع الذي تعملون فيه.",
                  'katara-towers', [("Industries" if en else "القطاعات", None)])
    rows = ''.join(f'''<li class="irow rv" id="i{i+1}"><div class="irow-img">{img(x["img"], L, "(min-width: 900px) 30vw, 100vw")}</div><div class="irow-b"><i>{num(i+1, L)}</i><h2 class="d3">{x[L][0]}</h2><p>{x[L][1]}</p><a class="link" href="contact.html">{"Discuss your sector" if en else "تحدّثوا إلينا عن قطاعكم"} {ARW}</a></div></li>''' for i, x in enumerate(INDUSTRIES))
    body = h + f'<section class="irows-s"><div class="wrap"><ol class="irows">{rows}</ol></div></section>' + cta_band(L)
    return page(L, 'industries', 'Industries' if en else 'القطاعات', "FANOVA works across government, energy, banking, healthcare, education, family business, new ventures and individuals in Qatar." if en else "تعمل فانوفا مع الجهات الحكومية والطاقة والبنوك والرعاية الصحية والتعليم والشركات العائلية والمشاريع الناشئة والأفراد في قطر.", body, 'katara-towers')


def voices(L):
    en = L == 'en'
    h = page_hero(L, "Voices" if en else "شهادات", "In their<br><em>own words.</em>" if en else "بكلماتهم<br><em>هم.</em>",
                  ("What trainers, coaches and professionals wrote after working with FANOVA. We publish their messages in Arabic, as they were written, with their permission." if en else "ما كتبه مدربون وكوتشز ومهنيون بعد عملهم مع فانوفا. ننشر رسائلهم كما كُتبت، بإذن أصحابها."),
                  'vo-group', [("Voices" if en else "شهادات", None)])
    cards = ''.join(f'<li class="rv">{voice_card(v, L, False, i)}</li>' for i, v in enumerate(VOICES))
    body = h + f'<section class="vwall-s"><div class="wrap"><ul class="vwall">{cards}</ul></div></section>' + signature_block(L) + cta_band(L)
    return page(L, 'voices', 'Voices' if en else 'شهادات', "Testimonials from trainers, coaches and professionals who worked with FANOVA and Coach Fatima Aboud." if en else "شهادات مدربين وكوتشز ومهنيين عملوا مع فانوفا ومع كوتش فاطمة عبود.", body, 'vo-group')


def contact(L):
    en = L == 'en'
    h = page_hero(L, "Contact" if en else "تواصلوا معنا", "Begin with<br><em>a conversation.</em>" if en else "لنبدأ<br><em>بمحادثة.</em>",
                  "Tell us a little about what you need. We read every message ourselves, and reply personally." if en else "أخبرونا قليلًا عمّا تحتاجونه. نقرأ كلّ رسالة بأنفسنا، ونردّ عليها شخصيًا.",
                  'mia-arches', [("Contact" if en else "تواصلوا معنا", None)])
    topics = ["Management consulting", "Training & academy", "The Trainer’s Fingerprint", "Coaching", "Business & digital", "Something else"] if en else ["الاستشارات الإدارية", "التدريب والأكاديمية", "بصمة المدرب", "الإرشاد الفردي", "الأعمال والحلول الرقمية", "موضوع آخر"]
    chips = ''.join(f'<label class="chip"><input type="radio" name="topic" value="{x}"{" checked" if i == 0 else ""}><span>{x}</span></label>' for i, x in enumerate(topics))
    f = lambda n, lab, typ='text', req=False, ac='': f'<label class="fld"><span>{lab}{" *" if req else ""}</span><input name="{n}" type="{typ}"{" required" if req else ""}{f" autocomplete=\"{ac}\"" if ac else ""}></label>'
    form = f'''<form class="form rv" data-form data-to="{CONTACT["email"]}" novalidate>
   <fieldset class="chips"><legend>{"I would like to talk about" if en else "أودّ الحديث عن"}</legend>{chips}</fieldset>
   <div class="grid2">{f("name", "Full name" if en else "الاسم الكامل", req=True, ac="name")}{f("org", "Organisation" if en else "الجهة", ac="organization")}{f("email", "Email" if en else "البريد الإلكتروني", "email", True, "email")}{f("phone", "Phone" if en else "الهاتف", "tel", ac="tel")}</div>
   <label class="fld"><span>{"How can we help?" if en else "كيف يمكننا المساعدة؟"} *</span><textarea name="msg" rows="5" required></textarea></label>
   <div class="form-end"><button class="btn" type="submit"><span>{"Send message" if en else "أرسلوا الرسالة"}</span>{ARW}</button><p class="note">{"We use your details only to reply to you." if en else "نستخدم بياناتكم للرد عليكم فقط."} <a href="privacy.html">{"Privacy notice" if en else "إشعار الخصوصية"}</a></p></div>
   <p class="form-msg" data-msg role="status"></p>
  </form>'''
    body = h + f'''<section class="contact" aria-label="{"Contact form" if en else "نموذج التواصل"}">
 <div class="wrap contact-in">
  {form}
  <aside class="cinfo rv">
   <dl>
    <div><dt>{"Address" if en else "العنوان"}</dt><dd>{CONTACT["addr"][L]}</dd></div>
    <div><dt>{"WhatsApp" if en else "واتساب"}</dt><dd class="wa-dd">{"".join(wa_link(n, L) for n in CONTACT["whatsapp"])}</dd></div>
    <div><dt>{"Email" if en else "البريد الإلكتروني"}</dt><dd><a href="mailto:{CONTACT["email"]}">{CONTACT["email"]}</a></dd></div>
    <div><dt>{"Hours" if en else "ساعات العمل"}</dt><dd>{CONTACT["hours"][L]}</dd></div>
   </dl>
   <a class="visit" href="{CONTACT["maps"]}" target="_blank" rel="noopener">{img("westbay", L, "(min-width: 900px) 30vw, 100vw")}<span>{"West Bay, Doha. Open in maps" if en else "الخليج الغربي، الدوحة. افتحوا الخريطة"} {ARW}</span></a>
  </aside>
 </div>
</section>'''
    return page(L, 'contact', 'Contact' if en else 'تواصلوا معنا', "Contact FANOVA in West Bay, Doha, about consulting, training, coaching or The Trainer’s Fingerprint." if en else "تواصلوا مع فانوفا في الخليج الغربي بالدوحة بشأن الاستشارات أو التدريب أو الإرشاد أو بصمة المدرب.", body, 'mia-arches')


def privacy(L):
    en = L == 'en'
    h = page_hero(L, "Privacy & credits" if en else "الخصوصية والاعتمادات", "Your details,<br><em>handled with care.</em>" if en else "بياناتكم،<br><em>بعناية.</em>",
                  "What we collect, why, and who made the photographs on this site." if en else "ما الذي نجمعه، ولماذا، ومن التقط الصور في هذا الموقع.", 'signing', [("Privacy" if en else "الخصوصية", None)])
    txt = ["<h2 class='d3'>What we collect</h2><p>When you write to us, we receive the details you choose to share: your name, organisation, email, phone and message. We use them only to reply to you and to prepare any proposal you request.</p>",
           "<h2 class='d3'>What we do not do</h2><p>We do not sell or share your details, and this site does not use advertising or tracking cookies.</p>",
           f"<h2 class='d3'>Your choices</h2><p>You can ask us at any time to see, correct or delete the details we hold about you by writing to <a href='mailto:{CONTACT['email']}'>{CONTACT['email']}</a>.</p>",
           "<h2 class='d3'>Testimonials</h2><p>Testimonials are published with the permission of the people who wrote them, in their original words.</p>"] if en else [
           "<h2 class='d3'>ما الذي نجمعه</h2><p>عندما تراسلوننا، نتلقى البيانات التي تختارون مشاركتها: الاسم، والجهة، والبريد الإلكتروني، والهاتف، والرسالة. ونستخدمها فقط للرد عليكم وإعداد أي مقترح تطلبونه.</p>",
           "<h2 class='d3'>ما الذي لا نفعله</h2><p>لا نبيع بياناتكم ولا نشاركها، ولا يستخدم هذا الموقع ملفات تعريف ارتباط إعلانية أو للتتبّع.</p>",
           f"<h2 class='d3'>خياراتكم</h2><p>يمكنكم في أي وقت طلب الاطلاع على بياناتكم أو تصحيحها أو حذفها بمراسلتنا على <a href='mailto:{CONTACT['email']}'>{CONTACT['email']}</a>.</p>",
           "<h2 class='d3'>الشهادات</h2><p>تُنشر الشهادات بإذن أصحابها، وبكلماتهم الأصلية.</p>"]
    cr = ''.join(f'<li><span>{ALT[k][0 if en else 1]}</span><b>{v[0]} · {v[1]}</b></li>' for k, v in CREDITS.items() if not USED or k in USED)
    body = h + f'''<section class="legal"><div class="wrap two"><div class="prose">{"".join(txt)}</div>
 <div><h2 class="d3">{"Photography" if en else "الصور"}</h2><p class="sec-text">{"Photographs are used under the free Pexels and Unsplash licences. Portraits of the FANOVA team are their own." if en else "تُستخدم الصور وفق رخصتي Pexels وUnsplash المجانيتين. صور فريق فانوفا خاصة بهن."}</p><ul class="credits">{cr}</ul></div></div></section>'''
    return page(L, 'privacy', 'Privacy & credits' if en else 'الخصوصية والاعتمادات', "FANOVA privacy notice and photography credits." if en else "إشعار الخصوصية واعتمادات الصور في موقع فانوفا.", body, 'signing')


def sitemap_page(L):
    en = L == 'en'
    h = page_hero(L, "Sitemap" if en else "خريطة الموقع", "Every page,<br><em>in one place.</em>" if en else "كل الصفحات،<br><em>في مكان واحد.</em>",
                  "A simple index of the FANOVA website, in English and Arabic." if en else "فهرس بسيط لموقع فانوفا، بالعربية والإنجليزية.", 'mia-arches', [("Sitemap" if en else "خريطة الموقع", None)])
    main_pages = [('index', 'Home', 'الرئيسية')] + list(NAV) + [('voices', 'Voices', 'آراء العملاء'), ('privacy', 'Privacy & credits', 'الخصوصية والاعتمادات')]
    seen, mp = set(), []
    for slug, e, a in main_pages:
        if slug not in seen: seen.add(slug); mp.append((slug, e, a))
    col = lambda title, items: f'<div class="smap-col"><h2 class="d3">{title}</h2><ul>' + ''.join(f'<li><a href="{s}.html">{t}</a></li>' for s, t in items) + '</ul></div>'
    cols = col("Pages" if en else "الصفحات", [(s, e if en else a) for s, e, a in mp])
    cols += col(PRACTICES[0][L]['name'], [(sv['slug'], sv[L]['name']) for sv in SERVICES[:6]])
    cols += col(PRACTICES[1][L]['name'], [(sv['slug'], sv[L]['name']) for sv in SERVICES[6:]])
    other = 'ar' if en else 'en'
    cols += f'<p class="smap-alt"><a href="../{other}/sitemap.html" lang="{other}">{"النسخة العربية من خريطة الموقع" if en else "English sitemap"}</a></p>'
    body = h + f'<section class="legal smap"><div class="wrap smap-grid">{cols}</div></section>'
    return page(L, 'sitemap', 'Sitemap' if en else 'خريطة الموقع', "All pages of the FANOVA website: consulting, training, academy and contact." if en else "جميع صفحات موقع فانوفا: الاستشارات والتدريب والأكاديمية والتواصل.", body, 'mia-arches')


# ------------------------------------------------------------------ build
def main():
    for L in ('en', 'ar'):
        os.makedirs(os.path.join(SITE, L), exist_ok=True)
        pages = {'index': home(L), 'about': about(L), 'services': services(L), 'academy': academy(L), 'approach': approach(L),
                 'industries': industries(L), 'voices': voices(L), 'contact': contact(L), 'privacy': privacy(L), 'sitemap': sitemap_page(L)}
        for s in SERVICES:
            pages[s['slug']] = service_page(L, s)
        for k, v in pages.items():
            open(os.path.join(SITE, L, k + '.html'), 'w').write(v)
    for L in ('en', 'ar'):  # re-render privacy so credits list only photos in use
        open(os.path.join(SITE, L, 'privacy.html'), 'w').write(privacy(L))
    # assets
    a = os.path.join(SITE, 'assets')
    for sub in ('css', 'js', 'fonts', 'logo'):
        os.makedirs(os.path.join(a, sub), exist_ok=True)
    shutil.copy(os.path.join(HERE, 'site.css'), os.path.join(a, 'css', 'site.css'))
    shutil.copy(os.path.join(HERE, 'site.js'), os.path.join(a, 'js', 'site.js'))
    rec = os.path.join(HERE, '..', 'recovered-v1')
    for f in os.listdir(os.path.join(HERE, 'keep-img')):
        shutil.copy(os.path.join(HERE, 'keep-img', f), os.path.join(a, 'img', f))
    for f in os.listdir(os.path.join(HERE, 'keep-img-v1')):
        if f.endswith('.webp'): shutil.copy(os.path.join(HERE, 'keep-img-v1', f), os.path.join(a, 'img', f))
    for f in os.listdir(os.path.join(rec, 'assets', 'fonts')):
        shutil.copy(os.path.join(rec, 'assets', 'fonts', f), os.path.join(a, 'fonts', f))
    for f in os.listdir(os.path.join(HERE, 'fonts-new')):
        shutil.copy(os.path.join(HERE, 'fonts-new', f), os.path.join(a, 'fonts', f))
    for f in os.listdir(os.path.join(rec, 'assets', 'logo')):
        shutil.copy(os.path.join(rec, 'assets', 'logo', f), os.path.join(a, 'logo', f))
    for f in ('favicon.ico', 'apple-touch-icon.png', 'android-chrome-192x192.png', 'android-chrome-512x512.png', 'site.webmanifest'):
        shutil.copy(os.path.join(rec, f), os.path.join(SITE, f))
    open(os.path.join(SITE, 'index.html'), 'w').write('''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>FANOVA</title><meta name="viewport" content="width=device-width, initial-scale=1">
<script>location.replace((navigator.language||'').toLowerCase().startsWith('ar')?'ar/index.html':'en/index.html')</script>
<noscript><meta http-equiv="refresh" content="0; url=en/index.html"></noscript></head><body style="background:#2B0B2A"><a href="en/index.html">FANOVA</a> · <a href="ar/index.html">فانوفا</a></body></html>''')
    open(os.path.join(SITE, '404.html'), 'w').write('''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Not found · FANOVA</title><meta name="viewport" content="width=device-width, initial-scale=1"><link rel="stylesheet" href="/assets/css/site.css"></head><body class="nf dark"><main class="wrap" style="min-height:100vh;display:grid;place-content:center;text-align:center;gap:1rem"><h1 class="d1">This page has moved on.</h1><p><a class="btn" href="/en/index.html"><span>FANOVA home</span></a> &nbsp; <a class="btn" href="/ar/index.html"><span>الرئيسية</span></a></p></main></body></html>''')
    import datetime
    today = datetime.date.today().isoformat()
    slugs = ['index', 'about', 'services', 'academy', 'approach', 'industries', 'voices', 'contact'] + [s['slug'] for s in SERVICES] + ['privacy', 'sitemap']
    urls = [f'{L}/{p}.html' for L in ('en', 'ar') for p in slugs]
    def entry(L, p):
        alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE_URL}/{t}/{p}.html"/>' for h, t in (('en', 'en'), ('ar', 'ar'), ('x-default', 'en')))
        return f'\n <url><loc>{SITE_URL}/{L}/{p}.html</loc><lastmod>{today}</lastmod>{alts}</url>'
    open(os.path.join(SITE, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
        + ''.join(entry(L, p) for L in ('en', 'ar') for p in slugs) + '\n</urlset>\n')
    open(os.path.join(SITE, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n')
    print(len(urls), 'pages')


if __name__ == '__main__':
    main()
