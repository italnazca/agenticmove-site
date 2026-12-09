# -*- coding: utf-8 -*-
"""สร้างหน้าชวนผู้ทดสอบ /slipstream/closedtesting/ (ไทย) และ /slipstream/closedtesting/en/ (อังกฤษ)
รัน: python3 -X utf8 tools/test_gen.py "$PWD"
ภาพอยู่ใน slipstream/closedtesting/img/ (แคปจาก emulator · ปิดชื่อ/อีเมลบัญชีทดสอบแล้ว) · ภาพที่ยังไม่มี = ไม่แสดง
"""
import sys, os

SITE = sys.argv[1]
GROUP = 'https://groups.google.com/g/slipstream-testers'
OPTIN = 'https://play.google.com/apps/testing/com.agenticmove.slipstream'
PLAY = 'https://play.google.com/store/apps/details?id=com.agenticmove.slipstream'
EMAIL = 'contact@agenticmove.in.th'


def ui(t):
    return f'<span class="ui">{t}</span>'


def shots(img_prefix, *items):
    figs = []
    for cap, f in items:
        if os.path.exists(os.path.join(SITE, 'slipstream/closedtesting/img', f)):
            figs.append(f'<figure><img src="{img_prefix}img/{f}" alt="{cap}" loading="lazy"><figcaption>{cap}</figcaption></figure>')
    return f'<div class="shot">{"".join(figs)}</div>' if figs else ''


def btn(href, label):
    return f'<a class="bigbtn" href="{href}" target="_blank" rel="noopener">{label} ↗</a>'


def step(n, sid, title, body):
    return (f'<section class="topic" id="{sid}"><h2><span class="ico num">{n}</span>{title}</h2>\n{body}\n</section>')


def page(lang):
    th = lang == 'th'
    p = '' if th else '../'          # ทางไปโฟลเดอร์ img จากหน้านี้
    T = (lambda a, b: a if th else b)
    body = []
    body.append(f'''<div class="note"><strong>{T('ก่อนเริ่ม', 'Before you start')}</strong><ul>
<li>{T('ใช้มือถือ <strong>Android</strong> (iPhone ยังไม่รองรับ)', 'You need an <strong>Android</strong> phone (iPhone is not supported yet)')}</li>
<li>{T('เปิดหน้านี้และกดทุกปุ่ม <strong>บนมือถือเครื่องที่จะลงแอป</strong>', 'Open this page and tap every button <strong>on the phone you will install the app on</strong>')}</li>
<li>{T('ใช้ <strong>Gmail เดียวกับที่ใช้ใน Play Store</strong> ของมือถือ ทุกขั้น', 'Use <strong>the same Gmail as the Play Store</strong> on that phone in every step')}</li>
</ul></div>''')

    body.append(step(1, 'join', T('เข้ากลุ่มผู้ทดสอบ', 'Join the tester group'), f'''{btn(GROUP, T('เปิดหน้ากลุ่ม SlipStream Testers', 'Open the SlipStream Testers group'))}
<ol class="steps">
<li>{T(f'ถ้ามุมขวาบนมีปุ่ม {ui("Sign in")} ให้กดก่อน แล้วเลือก Gmail ของคุณ ({ui("Continue as …")})', f'If you see {ui("Sign in")} at the top right, tap it first and choose your Gmail ({ui("Continue as …")})')}</li>
<li>{T(f'กดปุ่ม {ui("Join group")} ด้านบน — <strong>ไม่ต้องสนใจ</strong>ข้อความ "You don&#39;t have permission…" (ขึ้นเพราะยังไม่ได้เข้ากลุ่ม)', f'Tap {ui("Join group")} at the top — <strong>ignore</strong> the "You don&#39;t have permission…" message (it shows because you have not joined yet)')}</li>
<li>{T(f'หน้ายืนยันจะขึ้นมา กด {ui("Join group")} อีกครั้งที่มุมขวา', f'A confirmation page appears — tap {ui("Join group")} again at the right')}</li>
<li>{T('เห็นคำว่า "No conversations yet" = เข้ากลุ่มแล้ว ✓', 'Seeing "No conversations yet" means you are in ✓')}</li>
<li><a href="#faq">{T('หากพบปัญหา', 'Having trouble?')}</a></li>
</ol>
{shots(p, (T('ถ้ามีหน้าต่างนี้ กด Continue', 'If this appears, tap Continue'), 'signin.jpg'), (T('กด Join group', 'Tap Join group'), 'join.jpg'), (T('กด Join group อีกครั้ง', 'Tap Join group again'), 'join-confirm.jpg'))}'''))

    body.append(step(2, 'tester', T('รับเป็นผู้ทดสอบ', 'Become a tester'), f'''{btn(OPTIN, T('เปิดหน้ารับเป็นผู้ทดสอบ', 'Open the tester sign-up page'))}
<ol class="steps">
<li>{T(f'กดปุ่มสีน้ำเงิน {ui("Become a tester")}', f'Tap the blue {ui("Become a tester")} button')}</li>
<li>{T('ขึ้นกล่องสีเขียว "You are a tester." = สำเร็จ ✓', 'A green "You are a tester." box means it worked ✓')}</li>
<li><a href="#faq">{T('หากพบปัญหา', 'Having trouble?')}</a></li>
</ol>
{shots(p, (T('กด Become a tester', 'Tap Become a tester'), 'become.jpg'), (T('สำเร็จ แล้วกดลิงก์ไป Google Play', 'Done — then tap the Google Play link'), 'tester-ok.jpg'))}'''))

    body.append(step(3, 'install', T('ติดตั้งแอปจาก Google Play', 'Install the app from Google Play'), f'''{btn(PLAY, T('เปิด SlipStream ใน Google Play', 'Open SlipStream on Google Play'))}
<ol class="steps">
<li>{T(f'กด {ui("ติดตั้ง")} / {ui("Install")} แล้วเปิดแอปได้เลย', f'Tap {ui("Install")}, then open the app')}</li>
<li>{T('ถ้าขึ้น "Item not found" (ไม่พบรายการ) — <a href="#notfound">ดูวิธีแก้ด้านล่าง</a> ส่วนใหญ่แค่ต้องรอสักครู่', 'If it says "Item not found", <a href="#notfound">see how to fix it below</a> — usually you just need to wait a little')}</li>
</ol>
{shots(p, (T('กด Install', 'Tap Install'), 'install.jpg'), (T('ถ้าเจอหน้านี้ = ยังไม่พร้อม รอสักครู่แล้วลองใหม่', 'If you see this, wait a while and try again'), 'not-found.jpg'))}'''))

    body.append(f'''<section class="topic" id="during"><h2><span class="ico">📅</span>{T('ระหว่างทดสอบ', 'During the test')}</h2>
<ul>
<li>{T('<strong>กรุณาเก็บแอปไว้ และอย่าออกจากกลุ่มหรือการทดสอบจนครบระยะเวลาที่แจ้งไว้</strong> — Google นับผู้ทดสอบที่อยู่ต่อเนื่อง ก่อนให้เปิดแอปกับทุกคน', '<strong>Please keep the app and stay in the group and the test for the whole period we told you</strong> — Google counts testers who stay throughout before the app can launch')}</li>
<li>{T('ถ้ามีอัปเดตหรือเรื่องที่อยากให้ลอง เราจะแจ้งในกลุ่ม', 'If there is an update or something we would like you to try, we will post it in the group')}</li>
<li>{T('อัปเดตมาทาง Play Store เอง ไม่ต้องทำอะไรเพิ่ม', 'Updates arrive through the Play Store automatically')}</li>
<li>{T('ใช้งานตามปกติได้เลย ข้อมูลทั้งหมดอยู่ในเครื่องของคุณเท่านั้น · วิธีใช้: <a href="/slipstream/help/th/">คู่มือ</a> (หรือกดปุ่ม ? ในแอป)', 'Use it as you normally would — all data stays on your phone · how-to: <a href="/slipstream/help/en/">help pages</a> (or tap ? in the app)')}</li>
</ul></section>''')

    faq = [
        (T('เปิดหน้ากลุ่มแล้วขึ้น "You don&#39;t have permission to access this content"', 'The group page says "You don&#39;t have permission to access this content"'),
         T(f'ปกติครับ — กด {ui("Sign in")} (ถ้ามี) แล้วกด {ui("Join group")} ด้านบน ข้อความนี้จะหายเมื่อเข้ากลุ่มแล้ว', f'That is normal — tap {ui("Sign in")} (if shown), then {ui("Join group")} at the top. The message goes away once you have joined.')),
        (T('Play Store ขึ้น "Item not found" / "ไม่พบรายการ"', 'Play Store says "Item not found"'),
         T('<ol><li><strong>เพิ่งกดสมัคร</strong> — รอ 10 นาทีถึง 1–2 ชั่วโมง แล้วลองใหม่</li>'
           '<li><strong>Gmail ไม่ตรงกัน</strong> — ใน Play Store แตะรูปโปรไฟล์มุมขวาบน ดูว่าเป็นบัญชีเดียวกับที่ใช้เข้ากลุ่มไหม (สลับบัญชีได้จากตรงนั้น)</li>'
           '<li><strong>ประเทศของบัญชีไม่ใช่ไทย</strong> (เช่น เคยใช้บัญชีในต่างประเทศ) — Play Store › รูปโปรไฟล์ › Settings › General › Account and device preferences › Country and profiles · ถ้ามีปุ่ม "Switch to the Thailand Play Store" แปลว่าบัญชียังเป็นประเทศอื่น (เปลี่ยนได้ปีละครั้ง) หรือแจ้งเรา</li></ol>',
           '<ol><li><strong>You just signed up</strong> — wait 10 minutes to 1–2 hours and try again</li>'
           '<li><strong>Different Gmail</strong> — in Play Store, tap your profile picture at the top right and check it is the account you used for the group (you can switch accounts there)</li>'
           '<li><strong>Your Play country is not Thailand</strong> — Play Store › profile › Settings › General › Account and device preferences › Country and profiles. If you see "Switch to the Thailand Play Store", your account is set to another country (you can change it once a year), or contact us</li></ol>')
         + shots(p, ('Item not found', 'not-found.jpg'))),
        (T('มีหลาย Gmail ในเครื่อง', 'I have several Gmail accounts on my phone'),
         T('ทำทุกขั้นด้วยบัญชีเดียวกัน · ใน Chrome ดูบัญชีที่ใช้อยู่จากรูปโปรไฟล์มุมขวาบนของหน้ากลุ่ม/หน้า Google Play', 'Use one account for every step · in Chrome, check the profile picture at the top right of the group and Google Play pages')),
        (T('ใช้ iPhone ได้ไหม', 'Can I use an iPhone?'), T('ยังไม่ได้ครับ ตอนนี้มีเฉพาะ Android', 'Not yet — Android only for now')),
        (T('อยากเลิกทดสอบ (หลังครบระยะเวลาทดสอบ)', 'I want to stop testing (after the test period)'),
         T(f'เปิดหน้าขั้นที่ 2 แล้วกด {ui("Leave the program")} จากนั้นถอนแอปได้', f'Open the step 2 page and tap {ui("Leave the program")}, then uninstall the app')),
    ]
    nf = lambda a: ' id="notfound"' if 'not-found.jpg' in a else ''
    faq_html = ''.join(f'<details{nf(a)}><summary>{q}</summary><div>{a}</div></details>' for q, a in faq)
    body.append(f'''<section class="topic" id="faq"><h2><span class="ico">❓</span>{T('ติดปัญหา?', 'Stuck?')}</h2>{faq_html}
<p>{T('ยังไม่ได้ / มีคำแนะนำ: ', 'Still stuck, or have feedback? ')}<a href="mailto:{EMAIL}">{EMAIL}</a></p></section>''')

    other = '/slipstream/closedtesting/en/' if th else '/slipstream/closedtesting/'
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{T('ร่วมทดสอบ SlipStream', 'Test SlipStream')}</title>
<meta name="description" content="{T('3 ขั้นตอนลงแอป SlipStream รุ่นทดสอบจาก Google Play', '3 steps to install the SlipStream test version from Google Play')}">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="stylesheet" href="/style.css">
</head>
<body class="help tester" id="top">
<!-- สร้างจาก tools/test_gen.py -->
<header class="top"><div class="in">
  <a class="brand" href="/slipstream/"><img src="/img/icon.png" alt="">SlipStream</a>
  <nav><a href="/slipstream/">{T('หน้าแอป', 'App')}</a><a href="/slipstream/help/{lang}/">{T('คู่มือ', 'Help')}</a></nav>
</div></header>
<main>
<div class="lang"><a href="{other}">{T('English', 'ภาษาไทย')}</a></div>
<div class="titlerow"><h1>{T('ร่วมทดสอบ SlipStream', 'Test SlipStream')}</h1><a class="appinfo" href="/slipstream/"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 11v6M12 7.5v.01" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>{T('ข้อมูลแอปพลิเคชัน', 'About the app')}</a></div>
<p class="lead">{T('ขอบคุณที่ช่วยทดสอบ 🙏 ทำ 3 ขั้นด้านล่างบนมือถือ ใช้เวลาประมาณ 3 นาที', 'Thank you for helping 🙏 Do the 3 steps below on your phone — about 3 minutes')}</p>
{''.join(body)}
</main>
<script>
// กดลิงก์ไปคำถามไหน ให้กางคำตอบนั้นเลย
function op(){{var d=location.hash&&document.querySelector(location.hash);if(d&&d.tagName==='DETAILS')d.open=true}}addEventListener('hashchange',op);op();
</script>
<footer><div class="in">
  © 2026 <a href="/">Agentic Move</a> · <a href="/slipstream/">SlipStream</a> · <a href="/slipstream/privacy/">{T('นโยบายความเป็นส่วนตัว', 'Privacy policy')}</a>
</div></footer>
</body>
</html>
'''


for lang, path in (('th', 'slipstream/closedtesting/index.html'), ('en', 'slipstream/closedtesting/en/index.html')):
    full = os.path.join(SITE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf8') as f:
        f.write(page(lang))
print('ok')
