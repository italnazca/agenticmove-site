# -*- coding: utf-8 -*-
"""สร้าง /slipstream/help/th/ และ /en/ จากเนื้อหาชุดเดียว (anchor ต้องตรงกันทั้งสองภาษา — แอปลิงก์มาที่ชื่อเหล่านี้)"""
import sys, os

SITE = sys.argv[1]

def ui(t):
    return f'<span class="ui">{t}</span>'

def ph(caption, file=None):
    """ช่องภาพหน้าจอ — file = ชื่อไฟล์ใน /slipstream/help/img/<lang>/ (ยังไม่มีครบทั้งสองภาษา = กล่องว่าง)"""
    # ภาพแยกภาษา: img/th/<file> และ img/en/<file> · @LANG@ ถูกแทนด้วยภาษาของหน้าใน page()
    if file and all(os.path.exists(os.path.join(SITE, 'slipstream/help/img', l, file)) for l in ('th', 'en')):
        img = f'<img src="../img/@LANG@/{file}" alt="{caption}" loading="lazy">'
    else:
        img = f'<div class="ph">{caption}</div>'
    return f'<figure>{img}<figcaption>{caption}</figcaption></figure>'

def shots(*items):
    return '<div class="shot">' + ''.join(ph(*i) for i in items) + '</div>'

L = {
 'th': dict(
  lang='th', title='คู่มือการใช้งาน — SlipStream', h1='คู่มือการใช้งาน',
  lead='วิธีใช้ SlipStream ทีละหัวข้อ · กดปุ่ม ? ในแอปจะพามาที่หัวข้อของหน้าจอนั้น',
  nav=('หน้าแอป', 'คู่มือ', 'ความเป็นส่วนตัว', 'ติดต่อ'), other='English', totop='↑ กลับบนสุด',
  privacy='นโยบายความเป็นส่วนตัว',
 ),
 'en': dict(
  lang='en', title='Help — SlipStream', h1='Help',
  lead='How to use SlipStream, topic by topic · the ? button in the app opens the topic for that screen',
  nav=('App', 'Help', 'Privacy', 'Contact'), other='ไทย', totop='↑ Back to top',
  privacy='Privacy policy',
 ),
}

# (anchor, icon, {lang: (title, body)})
S = []

S.append(('start', '🚀', {
 'th': ('เริ่มใช้งาน', f'''
<p>SlipStream บันทึกรายรับ รายจ่าย และการโอนเงิน แยกตามบัญชีของคุณ ข้อมูลทั้งหมดอยู่ในเครื่องนี้เท่านั้น แอปไม่ใช้อินเทอร์เน็ต</p>
<ol class="steps">
<li>ตั้งบัญชีของคุณก่อน (บัญชีธนาคาร เงินสด บัตรเครดิต ฯลฯ) ที่ {ui('ตั้งค่า › บัญชี')} พร้อมยอดยกมา — ดู<a href="#accounts">บัญชี</a></li>
<li>กดปุ่ม {ui('+')} มุมขวาล่าง แล้วเลือกสิ่งที่จะทำ: {ui('เพิ่มรายจ่าย')} {ui('เพิ่มรายรับ')} {ui('โอนเงิน')} {ui('ตรวจสอบ statement')} หรือ {ui('SlipStream')} (อ่านสลิป)</li>
<li>หน้าหลักแสดงยอดรวมทุกบัญชี รายรับ/รายจ่ายเดือนนี้ และรายการล่าสุด · ดูภาพรวมเพิ่มที่แท็บ {ui('สรุป')}</li>
<li>สำรองข้อมูลเป็นระยะ เพราะข้อมูลอยู่ในเครื่องนี้เท่านั้น — ดู<a href="#backup">สำรองและกู้คืน</a></li>
</ol>
{shots(('หน้าหลัก', 'home.jpg'), ('ปุ่ม + ที่กางแล้ว', 'fab.jpg'))}
'''),
 'en': ('Getting started', f'''
<p>SlipStream records income, expenses and transfers for each of your accounts. All data stays on this phone — the app does not use the internet.</p>
<ol class="steps">
<li>Set up your accounts first (bank, cash, credit card, …) in {ui('Settings › Accounts')} with their opening balances — see <a href="#accounts">Accounts</a></li>
<li>Tap the {ui('+')} button at the bottom right and choose: {ui('Add expense')} {ui('Add income')} {ui('Transfer')} {ui('Statement Check')} or {ui('SlipStream')} (read a receipt)</li>
<li>Home shows the total of all accounts, this month's income and expenses, and recent transactions · more in the {ui('Summary')} tab</li>
<li>Back up regularly, because your data lives only on this phone — see <a href="#backup">Back up &amp; restore</a></li>
</ol>
{shots(('Home', 'home.jpg'), ('The + menu', 'fab.jpg'))}
'''),
}))

S.append(('accounts', '🏦', {
 'th': ('บัญชี', f'''
<p>บัญชีคือที่ที่เงินอยู่ มี 6 ชนิด: บัญชีธนาคาร/e-wallet, เงินสด, บัตรเครดิต, ลงทุน, เงินกู้ และอื่นๆ ทุกชนิดคำนวณเหมือนกัน ต่างกันแค่ชื่อและไอคอน</p>
<ol class="steps">
<li>ไปที่ {ui('ตั้งค่า › บัญชี')} แล้วกด {ui('+ เพิ่ม')}</li>
<li>เลือกชนิด ตั้งชื่อ และใส่ <strong>ยอดยกมา</strong> (ยอดเงินในบัญชี ณ วันที่เริ่มใช้แอป) · <strong>หนี้ เช่น บัตรเครดิตหรือเงินกู้ ให้ใส่เป็นค่าติดลบ</strong></li>
<li>ธนาคาร/ผู้ให้บริการ และเลขบัญชี ไม่บังคับ · ใส่เลขเต็ม ใส่แค่บางส่วน (เช่น 4 หลักท้าย) หรือเว้นว่างก็ได้ แอปจะเติมหลักที่ขาดเองจากสลิปที่คุณบันทึก</li>
</ol>
<p><strong>ยอดคงเหลือ</strong> = ยอดยกมา + รายรับ + เงินโอนเข้า − รายจ่าย − เงินโอนออก แอปคำนวณจากรายการจริงทุกครั้ง แก้รายการแล้วยอดเปลี่ยนทันที</p>
<div class="note"><strong>ลบบัญชีที่ยังมีรายการไม่ได้</strong>
เพื่อไม่ให้ประวัติผิด ถ้าอยากลบจริง ให้ย้ายรายการไปบัญชีอื่นทีละรายการผ่านหน้าแก้ไขรายการ (กล่อง "ลบไม่ได้" มีทางลัดไปรายการของบัญชีนั้น) เมื่อไม่เหลือรายการจึงลบได้</div>
<div class="note"><strong>บัญชีที่เลิกใช้</strong>
ไม่ควรย้ายรายการออก (ประวัติจะผิด) ให้โอนยอดคงเหลือออกจนเป็น 0 แล้วเก็บบัญชีไว้ เลื่อนลำดับไปไว้ท้ายสุดได้</div>
<p class="meta">ทุกหน้าจอแสดงเลขบัญชีแค่ 4 หลักท้าย ยกเว้นช่องกรอกในหน้าแก้ไขบัญชี</p>
{shots(('รายการบัญชี', 'accounts.jpg'), ('แก้ไขบัญชี', 'account-edit.jpg'))}
'''),
 'en': ('Accounts', f'''
<p>An account is where money sits. There are 6 types: bank/e-wallet, cash, credit card, investment, loan and other. They all work the same way — only the name and icon differ.</p>
<ol class="steps">
<li>Go to {ui('Settings › Accounts')} and tap {ui('+ Add')}</li>
<li>Choose the type, a name and the <strong>opening balance</strong> (what the account held when you start using the app) · <strong>enter debts such as a credit card or loan as a negative amount</strong></li>
<li>Bank/provider and account number are optional · enter the full number, part of it (e.g. the last 4 digits) or nothing — the app fills in missing digits from receipts you save</li>
</ol>
<p><strong>Balance</strong> = opening balance + income + transfers in − expenses − transfers out. It is always calculated from your transactions, so edits show up immediately.</p>
<div class="note"><strong>An account with transactions can't be deleted</strong>
This keeps your history correct. To delete one, move its transactions to another account one at a time in the edit form (the "can't delete" box links to that account's transactions). Once it is empty you can delete it.</div>
<div class="note"><strong>An account you no longer use</strong>
Don't move its transactions away (the history would be wrong). Transfer the balance out until it is 0 and keep the account — you can move it to the end of the list.</div>
<p class="meta">Screens show only the last 4 digits of account numbers, except the field in the account edit screen.</p>
{shots(('Accounts', 'accounts.jpg'), ('Edit account', 'account-edit.jpg'))}
'''),
}))

S.append(('categories', '🏷️', {
 'th': ('ประเภทรายการ', f'''
<p>ประเภท (เช่น อาหาร สาธารณูปโภค สุขภาพ เงินเดือน) เป็นรายการเดียว ใช้ร่วมกันทั้งรายรับและรายจ่าย ตั้งเองได้ที่ {ui('ตั้งค่า › ประเภทรายการ')}</p>
<div class="note"><strong>ลบประเภทที่ยังมีรายการไม่ได้</strong>
ใช้กฎเดียวกับบัญชี: เปลี่ยนประเภทของรายการทีละรายการก่อน แล้วจึงลบได้</div>
<p>ชื่อผู้รับ/ผู้จ่ายที่เคยบันทึก แก้ชื่อหรือรวมชื่อที่ซ้ำกันได้ที่ {ui('ตั้งค่า › ผู้รับ/ผู้จ่าย')}</p>
'''),
 'en': ('Categories', f'''
<p>Categories (food, utilities, health, salary, …) are one list shared by income and expenses. Manage them in {ui('Settings › Categories')}.</p>
<div class="note"><strong>A category with transactions can't be deleted</strong>
Same rule as accounts: change the category of its transactions one at a time first, then delete it.</div>
<p>Rename payees/payers or merge duplicates in {ui('Settings › Payees &amp; payers')}.</p>
'''),
}))

S.append(('add', '✍️', {
 'th': ('บันทึกรายการ', f'''
<p>กดปุ่ม {ui('+')} แล้วเลือกชนิดก่อนเสมอ: {ui('เพิ่มรายจ่าย')} {ui('เพิ่มรายรับ')} หรือ {ui('โอนเงิน')} (ระหว่างบัญชีของคุณเอง)</p>
<ul>
<li><strong>ผู้รับ/ผู้จ่าย</strong>: พิมพ์แล้วแอปแนะนำชื่อที่เคยใช้ · เลือกชื่อเดิม แอปเติมชื่อรายการและประเภทจากครั้งล่าสุดให้ แก้ได้ก่อนบันทึก · ชื่อใหม่บันทึกได้ทันที</li>
<li><strong>ชื่อรายการ</strong> เช่น กาแฟ ข้าวมันไก่ — ช่วยให้ดูย้อนหลังง่าย</li>
<li><strong>วันที่</strong> ค่าเริ่มต้นเป็นวันนี้ เปลี่ยนได้</li>
<li><strong>ไฟล์สลิป</strong> กดเลือกไฟล์ แอปเก็บแค่ <em>ชื่อไฟล์</em> ไว้ค้นหาเอง ไม่คัดลอกรูปเข้าแอป</li>
<li><strong>หมายเหตุ</strong> พิมพ์ได้หลายบรรทัด</li>
</ul>
<p><strong>โอนเงิน</strong> ไม่นับเป็นรายรับหรือรายจ่ายในสรุป และยอดรวมทุกบัญชีไม่เปลี่ยน</p>
<p>แตะรายการในหน้าหลักหรือหน้ารายการเพื่อแก้ไขหรือลบ</p>
{shots(('ฟอร์มรายจ่าย', 'expense-form.jpg'))}
'''),
 'en': ('Recording transactions', f'''
<p>Tap {ui('+')} and always choose the type first: {ui('Add expense')} {ui('Add income')} or {ui('Transfer')} (between your own accounts).</p>
<ul>
<li><strong>Payee/payer</strong>: names you used before are suggested as you type · pick one and the item name and category from last time are filled in — change them before saving if needed · new names are saved straight away</li>
<li><strong>Item</strong> e.g. coffee, chicken rice — makes history easier to read</li>
<li><strong>Date</strong> defaults to today; change it if needed</li>
<li><strong>Receipt file</strong>: choose a file and the app keeps only its <em>file name</em> so you can find it later — the image is not copied into the app</li>
<li><strong>Note</strong>: several lines are fine</li>
</ul>
<p>A <strong>transfer</strong> is not counted as income or expense in the summary, and the total of all accounts doesn't change.</p>
<p>Tap a transaction on Home or in the list to edit or delete it.</p>
{shots(('Expense form', 'expense-form.jpg'))}
'''),
}))

S.append(('slipstream', '✨', {
 'th': ('SlipStream — อ่านสลิป', f'''
<p>เลือกรูปสลิปโอนเงินจากแอปธนาคาร แล้วแอปอ่านค่าและเติมฟอร์มให้ <strong>อ่านในเครื่องทั้งหมด ไม่ส่งรูปไปไหน</strong></p>
<ol class="steps">
<li>กด {ui('+')} › {ui('SlipStream')} · ครั้งแรกให้ {ui('เลือกโฟลเดอร์')} ที่เก็บสลิป (เช่น โฟลเดอร์ที่แอปธนาคารบันทึกรูปไว้)</li>
<li>แอปแสดงสลิปที่ยังไม่ได้บันทึก แตะสลิปเพื่ออ่าน</li>
<li>แอปเลือกชนิดให้จากเลขบัญชีบนสลิป: บัญชีของคุณเป็นผู้โอน = รายจ่าย · เป็นผู้รับ = รายรับ · ทั้งสองฝั่ง = โอนเงิน</li>
<li>ตรวจทุกช่อง ถ้าอ่านผิด <strong>แตะกรอบข้อความบนรูป</strong> เพื่อเลือกค่าที่ถูกเอง แล้วกด {ui('บันทึก')} — แอปไม่บันทึกเองโดยคุณไม่กด</li>
</ol>
<div class="note"><strong>⚠ แอปอาจอ่านข้อความผิดพลาดได้</strong>
การอ่านจากรูปภาพมีโอกาสผิด เช่น ตัวเลข ชื่อ หรือวันที่ กรุณาตรวจสอบข้อมูลทุกช่องอีกครั้งก่อนกดบันทึก</div>
<p><strong>แอปเรียนรู้จากที่คุณยืนยัน</strong>: ครั้งต่อไปที่เจอเลขบัญชีเดิม แอปเติมผู้รับ ชื่อรายการ และประเภทให้ตามที่บันทึกล่าสุด และจำตำแหน่งบรรทัดของสลิปแต่ละแบบ</p>
<div class="note"><strong>กันบันทึกซ้ำ</strong>
ถ้าเลขอ้างอิงบนสลิปเคยบันทึกแล้ว หรือมีรายการยอด วันที่ และบัญชีตรงกัน แอปจะเตือนพร้อมชื่อไฟล์สลิปของรายการนั้นให้เทียบ</div>
<p class="meta">ใช้รูปสลิปที่บันทึกจากแอปธนาคารโดยตรงจะอ่านได้แม่นที่สุด ส่วนที่อ่านไม่ได้แอปจะปล่อยว่างให้กรอกเอง ไม่เดา</p>
{shots(('หน้าอ่านสลิป', 'slip-list.jpg'), ('ฟอร์มที่เติมจากสลิป', 'slip-form.jpg'))}
'''),
 'en': ('SlipStream — reading receipts', f'''
<p>Pick a transfer receipt image from your banking app and SlipStream reads it and fills in the form. <strong>Everything is read on this phone; the image is never sent anywhere.</strong></p>
<ol class="steps">
<li>Tap {ui('+')} › {ui('SlipStream')} · the first time, {ui('Choose folder')} where your receipts are saved (e.g. the folder your banking app saves images to)</li>
<li>Receipts you haven't recorded yet are listed; tap one to read it</li>
<li>The type comes from the account numbers on the receipt: your account sends = expense · receives = income · both = transfer</li>
<li>Check every field. If something is wrong, <strong>tap a text box on the image</strong> to choose the right value, then tap {ui('Save')} — nothing is saved until you do</li>
</ol>
<div class="note"><strong>⚠ The app can misread text</strong>
Reading from an image can go wrong — numbers, names or dates. Please check every field again before you tap Save.</div>
<p><strong>It learns from what you confirm</strong>: next time the same account number appears, the payee, item and category you saved last are filled in, and the line layout of each receipt style is remembered.</p>
<div class="note"><strong>Duplicate warning</strong>
If the receipt's reference number was recorded before, or a transaction has the same amount, date and account, the app warns you and shows that transaction's receipt file name so you can compare.</div>
<p class="meta">Receipts saved directly from your banking app read best. Anything that can't be read is left empty for you to fill in — the app doesn't guess.</p>
{shots(('Reading a receipt', 'slip-list.jpg'), ('Form filled from a receipt', 'slip-form.jpg'))}
'''),
}))

S.append(('statement', '🧾', {
 'th': ('ตรวจสอบ statement', f'''
<p>เทียบ statement PDF จากธนาคารกับรายการที่คุณบันทึกไว้ทีละบรรทัด เพื่อหารายการที่ลืมบันทึก หรือวันที่/ยอดไม่ตรง ไฟล์ถูกอ่านในหน่วยความจำเท่านั้น ไม่เก็บไฟล์และไม่ส่งไปไหน</p>
<ol class="steps">
<li>กด {ui('+')} › {ui('ตรวจสอบ statement')} เลือกบัญชี แล้ว {ui('เลือกไฟล์ statement PDF')} · ไฟล์ที่มีรหัสผ่านให้ใส่รหัสทุกครั้ง (แอปไม่จำ)</li>
<li><strong>ครั้งแรกของแต่ละบัญชี</strong> สอนตำแหน่ง 3 ขั้นบนรายการแรก: แตะ <strong>วันที่</strong> › <strong>ยอดคงเหลือ</strong> (บัตรเครดิตที่ไม่มียอดคงเหลือ แตะ <strong>ยอดเงิน</strong>) › <strong>รายละเอียด</strong> · แตะผิดแตะใหม่ได้ แล้วกด {ui('ถัดไป')} / {ui('เริ่มตรวจ')}</li>
<li>แอปไล่ทุกบรรทัดแล้วสรุป: {ui('ตรง')} {ui('ต้องตรวจ')} {ui('ขาด')} {ui('มีแค่ในแอป')}</li>
<li>ไล่ดูทีละบรรทัด: {ui('บันทึกรายการนี้')} (เปิดฟอร์มที่เติมบัญชี ยอด และวันที่ให้) · {ui('บันทึกเป็นโอนเงิน')} (เช่น ชำระบัตรจากบัญชีอื่น) · {ui('ข้าม')} · {ui('ถูกแล้ว')}</li>
</ol>
<p>แอปจำรายละเอียดแต่ละแบบว่าเป็นผู้รับ/ผู้จ่ายคนไหน บรรทัดที่รายละเอียดเหมือนกันครั้งต่อไปจะเติมให้เหมือนสลิป</p>
<div class="note"><strong>เครื่องหมายลบในบัตรเครดิต</strong>
บัญชีชนิดบัตรเครดิต/เงินกู้ ยอดติดลบหรือ CR = เงินเข้า (ชำระ/คืนเงิน) · บัญชีอื่น ติดลบ = เงินออก · ทุกรายการตรวจและเลือกชนิดเองได้ก่อนบันทึก</div>
<div class="note"><strong>ธนาคารเปลี่ยนหน้าตา statement</strong>
กด {ui('สอนตำแหน่งใหม่')} ได้ตลอดเวลา ตำแหน่งเดิมยังใช้อยู่จนสอนใหม่สำเร็จ</div>
{shots(('สอนตำแหน่ง', 'statement-teach.jpg'), ('ผลการตรวจ', 'statement-review.jpg'))}
'''),
 'en': ('Statement Check', f'''
<p>Compare a statement PDF from your bank with what you recorded, line by line, to find transactions you forgot or whose date/amount differ. The file is read in memory only — it is not kept or sent anywhere.</p>
<ol class="steps">
<li>Tap {ui('+')} › {ui('Statement Check')}, choose the account, then {ui('Choose statement PDF')} · password-protected files ask for the password each time (it is not stored)</li>
<li><strong>The first time for each account</strong>, teach 3 positions on the first transaction: tap the <strong>date</strong> › the <strong>balance</strong> (credit cards without a balance: tap the <strong>amount</strong>) › the <strong>details</strong> · tap again if you miss, then {ui('Next')} / {ui('Start check')}</li>
<li>Every line is read and summarised: {ui('Match')} {ui('To check')} {ui('Missing')} {ui('Only in app')}</li>
<li>Go through the lines: {ui('Record it')} (opens a form with the account, amount and date filled in) · {ui('Record as transfer')} (e.g. a card payment from another account) · {ui('Skip')} · {ui("It's fine")}</li>
</ol>
<p>The app remembers which payee/payer each description belongs to, so matching lines next time are filled in like receipts.</p>
<div class="note"><strong>Minus signs on credit cards</strong>
For credit card/loan accounts a negative amount or CR means money in (payment/refund) · for other accounts negative means money out · you can check and choose the type of every line before saving.</div>
<div class="note"><strong>The bank changed its statement layout</strong>
Tap {ui('Teach positions again')} at any time. The old positions keep working until the new ones are taught.</div>
{shots(('Teaching positions', 'statement-teach.jpg'), ('Check result', 'statement-review.jpg'))}
'''),
}))

S.append(('summary', '📊', {
 'th': ('สรุป', f'''
<p>แท็บ {ui('สรุป')} แสดงรายรับ รายจ่าย และยอดคงเหลือตามช่วงเวลาที่เลือก เทียบกับช่วงก่อนหน้า แยกตามประเภท ผู้รับ/ผู้จ่าย และบัญชี · การโอนระหว่างบัญชีของคุณไม่ถูกนับเป็นรายรับหรือรายจ่าย</p>
{shots(('หน้าสรุป', 'summary.jpg'))}
'''),
 'en': ('Summary', f'''
<p>The {ui('Summary')} tab shows income, expenses and balances for the period you choose, compared with the previous period, by category, payee/payer and account · transfers between your own accounts are not counted as income or expense.</p>
{shots(('Summary', 'summary.jpg'))}
'''),
}))

S.append(('forecast', '📅', {
 'th': ('คาดการณ์รายรับ/รายจ่ายล่วงหน้า', f'''
<p>ตั้งเตือนรายการที่จ่ายหรือรับซ้ำ <strong>ทุกเดือน</strong> หรือ <strong>ทุกปี</strong> (เช่น ค่าไฟ ค่าเน็ต เงินเดือน ประกันรถ ภาษี) แล้วดูล่วงหน้าในปฏิทินท้ายหน้า {ui('สรุป')} พร้อมแจ้งเตือนในวันที่ครบกำหนด</p>
<ol class="steps">
<li>ในหน้าหลักหรือหน้ารายการ <strong>ปัดรายจ่ายหรือรายรับไปทางซ้าย</strong> แล้วแตะปุ่มกระดิ่ง (ปุ่มลบยังอยู่ขวาสุด · โอนเงินตั้งเตือนไม่ได้)</li>
<li>เลือกทุก {ui('เดือน')} แล้วเลือกวันที่ หรือทุก {ui('ปี')} แล้วเลือกเดือนและวันที่ · ค่าเริ่มต้นเป็นวันเดียวกับวันที่ของรายการ</li>
<li>กด {ui('บันทึก')} · ครั้งแรกแอปจะขอสิทธิ์แจ้งเตือน (ไม่อนุญาตก็ยังแสดงในปฏิทิน)</li>
</ol>
{shots(('ปัดรายการ แล้วแตะกระดิ่ง', 'recurring-swipe.jpg'), ('ทุกเดือน: เลือกวันที่', 'recurring-dialog.jpg'), ('ทุกปี: เลือกเดือนและวันที่', 'recurring-yearly.jpg'))}
<p><strong>ปฏิทิน</strong> ในหน้าสรุปแสดงทีละเดือน (ลูกศร ‹ › เปลี่ยนเดือน) · ช่องแต่ละวันแสดงยอดรวมแบบย่อ <span style="color:#c62828">สีแดง = ต้องจ่าย</span> <span style="color:#2e7d32">สีเขียว = จะได้รับ</span> (เช่น 1.5K = 1,500) · หลายรายการในวันเดียวกันรวมเป็นยอดจ่าย 1 ค่า ยอดรับ 1 ค่า · บรรทัดบนบอกยอดรวมทั้งเดือน</p>
<p>แตะวันที่ เพื่อดูว่ามีรายการอะไร จ่ายหรือรับเท่าไร · แตะรายการ เพื่อเปลี่ยนวัน/รอบ หรือ {ui('ยกเลิกการเตือน')} · ปัดรายการเดิมแล้วแตะกระดิ่งอีกครั้งก็เปิดค่าเดิมได้เหมือนกัน</p>
{shots(('ปฏิทินในหน้าสรุป', 'forecast-calendar.jpg'), ('แตะวัน ดูรายละเอียด', 'forecast-day.jpg'))}
<div class="note"><strong>วันที่ 29–31</strong>
เดือนที่ไม่มีวันนั้น แอปเตือนวันสุดท้ายของเดือนแทน เช่น ตั้งวันที่ 31 → เดือนกุมภาพันธ์เตือนวันที่ 28 (หรือ 29)</div>
<div class="note"><strong>แจ้งเตือน</strong>
เวลา 9:00 น. ของวันที่ครบกำหนด วันละครั้ง รวมทุกรายการของวันนั้น · หน้าจอล็อกแสดงแค่จำนวนรายการ ไม่แสดงชื่อหรือยอดเงิน · แตะแจ้งเตือนแล้วเปิดปฏิทินในหน้าสรุป</div>
<p>แอปไม่บันทึกรายการให้อัตโนมัติ เมื่อจ่ายหรือรับจริงแล้วให้บันทึกเองตามปกติ (หรือจากสลิป) · หัวข้อ <strong>รายจ่ายประจำ</strong> ใต้ปฏิทินเป็นคนละส่วนกัน — แอปหาเองจากประวัติ (ผู้รับ/ผู้จ่ายที่มีรายการอย่างน้อย 3 จาก 6 เดือน) ไม่ต้องตั้งค่าอะไร</p>
<p class="meta">ลบรายการต้นทางแล้ว การเตือนยังอยู่ · การเตือนอยู่ในไฟล์สำรองด้วย</p>
'''),
 'en': ('Expected income & expenses ahead', f'''
<p>Set reminders for payments you make or receive <strong>every month</strong> or <strong>every year</strong> (electricity, internet, salary, car insurance, tax…) and see them ahead of time in a calendar at the bottom of {ui('Summary')}, with a notification on the due day.</p>
<ol class="steps">
<li>On Home or in the transaction list, <strong>swipe an expense or income to the left</strong> and tap the bell (delete stays on the far right · transfers can't have reminders)</li>
<li>Choose every {ui('Month')} and pick the day, or every {ui('Year')} and pick the month and day · it starts on the same day as the transaction</li>
<li>Tap {ui('Save')} · the first time, the app asks for notification permission (if you say no, reminders still show in the calendar)</li>
</ol>
{shots(('Swipe, then tap the bell', 'recurring-swipe.jpg'), ('Monthly: pick the day', 'recurring-dialog.jpg'), ('Yearly: pick month and day', 'recurring-yearly.jpg'))}
<p>The <strong>calendar</strong> on Summary shows one month at a time (‹ › to change month) · each day shows a short total, <span style="color:#c62828">red = to pay</span>, <span style="color:#2e7d32">green = to receive</span> (e.g. 1.5K = 1,500) · several items on one day add up to one pay total and one receive total · the line on top shows the month's totals.</p>
<p>Tap a day to see which items are due and how much · tap an item to change its day or cycle, or to {ui('Stop reminding')} · swiping the same transaction and tapping the bell again opens it too.</p>
{shots(('Calendar on Summary', 'forecast-calendar.jpg'), ('Tap a day for details', 'forecast-day.jpg'))}
<div class="note"><strong>Days 29–31</strong>
In months without that day, the reminder falls on the last day of the month — e.g. day 31 → 28 (or 29) February.</div>
<div class="note"><strong>Notifications</strong>
At 9:00 on the due day, once a day, covering all of that day's items · the lock screen shows only how many items are due — no names or amounts · tapping it opens the calendar on Summary.</div>
<p>The app never records transactions for you: when you actually pay or get paid, record it as usual (or from the receipt) · <strong>Recurring payments</strong> below the calendar is a different section — the app finds those itself from your history (payees/payers with a transaction in at least 3 of the last 6 months), nothing to set up.</p>
<p class="meta">Deleting the original transaction keeps the reminder · reminders are included in backup files.</p>
'''),
}))

S.append(('backup', '💾', {
 'th': ('สำรองและกู้คืนข้อมูล', f'''
<p>ข้อมูลอยู่ในเครื่องนี้เท่านั้น แอปไม่สำรองขึ้นคลาวด์ให้ <strong>สำรองเองเป็นระยะ</strong> ที่ {ui('ตั้งค่า › สำรองและกู้คืนข้อมูล')} (หัวข้อบนสุด สีบอกว่าสำรองล่าสุดเมื่อไร)</p>
<ol class="steps">
<li>เลือกได้ว่าจะ {ui('รวมค่าตั้ง')} (รูปลักษณ์ ภาษา สัญลักษณ์สกุลเงิน) ไปด้วยไหม</li>
<li>{ui('ตั้งรหัสผ่านให้ไฟล์')} ได้ (ไม่บังคับ)</li>
<li>กด {ui('สำรองข้อมูลตอนนี้')} แล้วเลือกที่เก็บไฟล์ <code>.ssbackup</code> · แชร์ต่อไป Drive, LINE หรืออีเมลของคุณ เพื่อเก็บสำเนาไว้นอกเครื่อง</li>
</ol>
<div class="note"><strong>รหัสผ่าน</strong>
ไม่ตั้ง = ใครได้ไฟล์ไปก็อ่านข้อมูลการเงินของคุณได้ · ตั้งแล้วลืม = กู้คืนไม่ได้ และไม่มีใครกู้รหัสให้ได้</div>
<p><strong>กู้คืน</strong> ({ui('กู้คืนจากไฟล์')}) จะ <strong>แทนที่ข้อมูลการเงินทั้งหมด</strong> ในเครื่องด้วยข้อมูลในไฟล์ (ไม่รวมกัน) · แอปตรวจทั้งไฟล์ก่อน ผิดจุดเดียวจะไม่กู้คืนเลย · ถามยืนยัน 2 ครั้ง · ย้อนกลับการกู้คืนครั้งล่าสุดได้</p>
<p class="meta">ไฟล์สำรองไม่มีรูปสลิป ไม่มี PIN ล็อกแอป และไม่มีข้อมูลแพ็กเกจ (แพ็กเกจกู้คืนผ่าน Google Play)</p>
'''),
 'en': ('Back up & restore', f'''
<p>Your data lives only on this phone; the app does not back up to the cloud. <strong>Back up regularly</strong> in {ui('Settings › Back up &amp; restore data')} (the top item — its colour shows how long ago you last backed up).</p>
<ol class="steps">
<li>Choose whether to include settings (appearance, language, currency symbol)</li>
<li>Optionally set a password for the file</li>
<li>Tap back up now and choose where to save the <code>.ssbackup</code> file · share it to your Drive, LINE or email to keep a copy off the phone</li>
</ol>
<div class="note"><strong>Password</strong>
No password = anyone with the file can read your financial data · forget the password = the file can't be restored, and nobody can recover it for you.</div>
<p><strong>Restore</strong> <strong>replaces all financial data</strong> on the phone with the file's data (nothing is merged) · the whole file is checked first and nothing is restored if any part is wrong · you confirm twice · the last restore can be undone.</p>
<p class="meta">Backups contain no receipt images, no app-lock PIN and no plan/purchase data (plans are restored through Google Play).</p>
'''),
}))

S.append(('lock', '🔒', {
 'th': ('ล็อกแอป', f'''
<p>ตั้ง PIN 6 หลัก และใช้ลายนิ้วมือ/ใบหน้าของเครื่องปลดล็อกได้ ที่ {ui('ตั้งค่า › ล็อกแอป')} · แอปล็อกเมื่อคุณออกจากแอป (หน้าต่างที่แอปเปิดเอง เช่น เลือกไฟล์หรือแชร์ ไม่นับ)</p>
<div class="note"><strong>ลืม PIN</strong>
แตะ "ลืม PIN?" แล้วยืนยันด้วยลายนิ้วมือหรือใบหน้าของเครื่อง เพื่อตั้ง PIN ใหม่ · ถ้าเครื่องไม่ได้ตั้งไว้ ต้องล้างข้อมูลของ SlipStream ในการตั้งค่าของเครื่อง แล้วกู้คืนจากไฟล์สำรอง</div>
'''),
 'en': ('App lock', f'''
<p>Set a 6-digit PIN and unlock with your phone's fingerprint/face in {ui('Settings › App lock')} · the app locks when you leave it (windows the app opens itself, such as choosing a file or sharing, don't count).</p>
<div class="note"><strong>Forgot your PIN</strong>
Tap "Forgot PIN?" and confirm with the phone's fingerprint or face unlock to set a new PIN · if the phone has none set up, clear SlipStream's storage in the phone's settings, then restore from a backup file.</div>
'''),
}))

S.append(('plans', '⭐', {
 'th': ('แพ็กเกจ', f'''
<p>การบันทึกเอง สรุป และฟีเจอร์พื้นฐาน ใช้ได้ไม่จำกัดทุกแพ็กเกจ · ดูแพ็กเกจปัจจุบันที่ {ui('ตั้งค่า › แพ็กเกจของฉัน')}</p>
<table class="tiers">
<tr><th>แพ็กเกจ</th><th>อ่านสลิป</th><th>ตรวจสอบ statement</th></tr>
<tr><td>ฟรี</td><td>จำกัดจำนวนต่อวัน</td><td>—</td></tr>
<tr><td>Silver (ซื้อครั้งเดียว)</td><td>ไม่จำกัด</td><td>—</td></tr>
<tr><td>Gold (ซื้อครั้งเดียว)</td><td>ไม่จำกัด</td><td>ไม่จำกัด</td></tr>
</table>
<p class="meta">ช่วงทดสอบก่อนเปิดตัว ทุกคนใช้ได้ทุกฟีเจอร์ · คนที่มี Silver อัปเกรดเป็น Gold ได้ · ราคาแสดงใน Google Play</p>
'''),
 'en': ('Plans', f'''
<p>Manual recording, the summary and all basic features are unlimited on every plan · see your current plan in {ui('Settings › My plan')}.</p>
<table class="tiers">
<tr><th>Plan</th><th>Read receipts</th><th>Statement Check</th></tr>
<tr><td>Free</td><td>Limited per day</td><td>—</td></tr>
<tr><td>Silver (one-time)</td><td>Unlimited</td><td>—</td></tr>
<tr><td>Gold (one-time)</td><td>Unlimited</td><td>Unlimited</td></tr>
</table>
<p class="meta">During pre-launch testing everyone can use every feature · Silver owners can upgrade to Gold · prices are shown in Google Play.</p>
'''),
}))

FAQ = {
 'th': [
  ('ข้อมูลของฉันถูกส่งไปที่ไหนไหม?', 'ไม่ แอปไม่มีสิทธิ์ใช้อินเทอร์เน็ต ข้อมูลทั้งหมดอยู่ในเครื่องของคุณ และการอ่านสลิป/statement ทำในเครื่อง ดูรายละเอียดใน<a href="/slipstream/privacy/">นโยบายความเป็นส่วนตัว</a>'),
  ('เปลี่ยนมือถือหรือติดตั้งใหม่ ข้อมูลจะหายไหม?', 'แอปไม่สำรองขึ้นคลาวด์ให้อัตโนมัติ ให้<a href="#backup">สำรองข้อมูล</a>เก็บไฟล์ .ssbackup ไว้ในที่ปลอดภัย แล้วกู้คืนบนเครื่องใหม่'),
  ('ลืมรหัสผ่านไฟล์สำรอง', 'กู้คืนไม่ได้ เพราะไฟล์ถูกเข้ารหัสด้วยรหัสผ่านที่มีแค่คุณรู้ ผู้พัฒนาก็เปิดไม่ได้'),
  ('ลืม PIN ล็อกแอป', 'ดู<a href="#lock">ล็อกแอป</a>'),
  ('แอปอ่านสลิปผิดหรืออ่านไม่ได้', 'แตะกรอบข้อความบนรูปสลิปเพื่อเลือกค่าที่ถูกต้องเองได้ทุกช่อง และแก้ได้ทุกช่องก่อนบันทึก เมื่อบันทึกแล้วแอปจะจำและเติมให้ถูกในครั้งต่อไป ควรใช้รูปสลิปที่บันทึกจากแอปธนาคารโดยตรง ไม่ใช่ภาพหน้าจอที่ถูกย่อ'),
  ('รองรับสลิปธนาคารไหนบ้าง?', 'สลิปจากแอปธนาคารและ e-wallet ในประเทศไทยเป็นหลัก แอปไม่ได้ผูกกับรูปแบบของธนาคารใดธนาคารหนึ่ง แต่เรียนรู้ตำแหน่งข้อมูลจากสลิปที่คุณยืนยัน'),
  ('ลบข้อมูลทั้งหมด', 'ตั้งค่า › ล้างข้อมูลและเริ่มใหม่ หรือถอนการติดตั้งแอป ไฟล์สำรองหรือไฟล์ CSV ที่คุณบันทึกไว้เองต้องลบเองจากที่เก็บ'),
 ],
 'en': [
  ('Is my data sent anywhere?', 'No. The app has no internet permission; all data stays on your device and receipts/statements are read on-device. See the <a href="/slipstream/privacy/#en">privacy policy</a>.'),
  ('Will I lose my data when I change phones or reinstall?', 'The app does not back up to the cloud automatically. <a href="#backup">Back up</a>, keep the .ssbackup file somewhere safe, then restore it on the new phone.'),
  ('I forgot my backup password', 'The backup cannot be restored: it is encrypted with a password only you know, and the developer cannot open it either.'),
  ('I forgot my app-lock PIN', 'See <a href="#lock">App lock</a>.'),
  ('A receipt was read wrongly or not at all', 'Tap the text boxes on the receipt image to choose the right value for each field, and edit any field before saving. Once saved, the app remembers next time. Use receipts saved directly from your banking app rather than resized screenshots.'),
  ('Which banks are supported?', "Mainly transfer receipts from Thai banking and e-wallet apps. The app isn't tied to one bank's layout; it learns where each value sits from receipts you confirm."),
  ('Delete all my data', 'Settings › Reset data and start over, or uninstall the app. Backup or CSV files you saved yourself must be deleted from where you stored them.'),
 ],
}
FAQ_T = {'th': 'คำถามที่พบบ่อย', 'en': 'Frequently asked questions'}
CONTACT = {
 'th': ('ติดต่อผู้พัฒนา', '''<div class="card hl"><p style="margin:0">อีเมล: <a href="mailto:contact@agenticmove.in.th?subject=SlipStream"><strong>contact@agenticmove.in.th</strong></a><br>
<span class="meta">แจ้งปัญหาได้โดยบอกรุ่นมือถือ และเลขเวอร์ชันจากหัวข้อ "เกี่ยวกับ" ในหน้าตั้งค่า · <strong>กรุณาอย่าส่งรูปสลิปจริงหรือเลขบัญชีของคุณมา</strong></span></p></div>'''),
 'en': ('Contact', '''<div class="card hl"><p style="margin:0">Email: <a href="mailto:contact@agenticmove.in.th?subject=SlipStream"><strong>contact@agenticmove.in.th</strong></a><br>
<span class="meta">When reporting a problem, include your phone model and the version shown under About in Settings · <strong>please don't send real receipt images or your account numbers</strong></span></p></div>'''),
}

def page(lang):
    c = L[lang]
    other = 'en' if lang == 'th' else 'th'
    topics = S + [('faq', '❓', {lang: (FAQ_T[lang], None)}), ('contact', '✉️', {lang: (CONTACT[lang][0], None)})]
    toc = ''.join(f'<li><a href="#{a}">{ic} {d[lang][0]}</a></li>' for a, ic, d in topics)
    body = []
    for a, ic, d in S:
        t, h = d[lang]
        body.append(f'<section class="topic" id="{a}"><h2><span class="ico">{ic}</span>{t}<a class="anchor" href="#{a}" aria-label="link">#</a></h2>{h}<a class="totop" href="#top">{c["totop"]}</a></section>')
    faq = ''.join(f'<details><summary>{q}</summary><p>{ans}</p></details>' for q, ans in FAQ[lang])
    body.append(f'<section class="topic" id="faq"><h2><span class="ico">❓</span>{FAQ_T[lang]}<a class="anchor" href="#faq" aria-label="link">#</a></h2>{faq}<a class="totop" href="#top">{c["totop"]}</a></section>')
    body.append(f'<section class="topic" id="contact"><h2><span class="ico">✉️</span>{CONTACT[lang][0]}<a class="anchor" href="#contact" aria-label="link">#</a></h2>{CONTACT[lang][1]}</section>')
    n = c['nav']
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c["title"]}</title>
<meta name="description" content="{c["lead"]}">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="stylesheet" href="/style.css">
<link rel="alternate" hreflang="{other}" href="/slipstream/help/{other}/">
</head>
<body class="help" id="top">
<!-- สร้างจาก help_gen.py — anchor ของแต่ละหัวข้อเป็นสัญญากับแอป (HelpLinks) ห้ามเปลี่ยนชื่อ -->
<header class="top"><div class="in">
  <a class="brand" href="/slipstream/"><img src="/img/icon.png" alt="">SlipStream</a>
  <nav><a href="/slipstream/">{n[0]}</a><a href="/slipstream/help/{lang}/" aria-current="page">{n[1]}</a><a href="/slipstream/privacy/">{n[2]}</a><a href="#contact">{n[3]}</a></nav>
</div></header>
<main>
<div class="lang"><a id="switch" href="/slipstream/help/{other}/">{c["other"]}</a></div>
<h1>{c["h1"]}</h1>
<p class="lead">{c["lead"]}</p>
<ul class="toc">{toc}</ul>
{"".join(body)}
</main>
<footer><div class="in">
  © 2026 <a href="/">Agentic Move</a> · <a href="/slipstream/">SlipStream</a> · <a href="/slipstream/privacy/">{c["privacy"]}</a>
</div></footer>
<script>
// สลับภาษาแล้วไปหัวข้อเดิม
var s=document.getElementById('switch');s.addEventListener('click',function(){{s.href=s.href.split('#')[0]+location.hash}});
</script>
</body>
</html>
'''

for lang in ('th', 'en'):
    with open(os.path.join(SITE, f'slipstream/help/{lang}/index.html'), 'w', encoding='utf8') as f:
        f.write(page(lang).replace('@LANG@', lang))

# /slipstream/help/ → เลือกภาษาตามเครื่อง (ส่ง #หัวข้อ ต่อไปด้วย)
with open(os.path.join(SITE, 'slipstream/help/index.html'), 'w', encoding='utf8') as f:
    f.write('''<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Help — SlipStream</title><link rel="stylesheet" href="/style.css">
<script>location.replace('/slipstream/help/'+((navigator.language||'').toLowerCase().indexOf('th')===0?'th':'en')+'/'+location.hash)</script>
</head><body><main><p><a href="th/">ภาษาไทย</a> · <a href="en/">English</a></p></main></body></html>
''')
print('ok')
