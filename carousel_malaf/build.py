#!/usr/bin/env python3
"""يبني سلايدات كاروسيل «دورة ملف الإنجاز الإلكتروني» (٨ سلايدات) كملفات HTML."""
import os

D = os.path.dirname(os.path.abspath(__file__))
T = "ـــــــ"  # تمطيط

ICONS = {
 "folder": '<path d="M6 14a4 4 0 0 1 4-4h9l4 5h15a4 4 0 0 1 4 4v17a4 4 0 0 1-4 4H10a4 4 0 0 1-4-4z"/><path d="M16 27h16"/>',
 "globe": '<circle cx="24" cy="24" r="17"/><path d="M7 24h34"/><path d="M24 7c5 5 7 11 7 17s-2 12-7 17c-5-5-7-11-7-17s2-12 7-17z"/>',
 "bulb": '<path d="M19 36h10M21 42h6"/><path d="M24 6a12 12 0 0 0-7 21.7c1.3 1 2 2.4 2 4V36h10v-4.3c0-1.6.7-3.1 2-4A12 12 0 0 0 24 6z"/>',
 "link": '<path d="M20 28l8-8"/><path d="M17 22l-4 4a6 6 0 0 0 8.5 8.5l4-4"/><path d="M31 26l4-4a6 6 0 0 0-8.5-8.5l-4 4"/>',
 "doccheck": '<rect x="10" y="6" width="28" height="36" rx="4"/><path d="M17 19l3 3 7-7"/><path d="M17 31h14"/>',
 "sparkle": '<path d="M22 6l3.5 10.5L36 20l-10.5 3.5L22 34l-3.5-10.5L8 20l10.5-3.5z"/><path d="M37 32l1.5 4.5L43 38l-4.5 1.5L37 44l-1.5-4.5L31 38l4.5-1.5z"/>',
 "play": '<rect x="6" y="9" width="36" height="26" rx="4"/><path d="M21 17v10l8-5z"/><path d="M16 42h16"/>',
 "laptop": '<rect x="10" y="10" width="28" height="20" rx="3"/><path d="M5 37h38"/><path d="M20 20l3 3 5-6"/>',
 "chat": '<path d="M8 40l3-8a15 15 0 1 1 6 6z"/><path d="M18 23h.01M25 23h.01M32 23h.01" stroke-width="4.5"/>',
 "calendar": '<rect x="7" y="10" width="34" height="32" rx="4"/><path d="M7 20h34M16 6v8M32 6v8"/><path d="M17 30l4 4 9-9"/>',
 "eye": '<path d="M4 24s7-12 20-12 20 12 20 12-7 12-20 12S4 24 4 24z"/><circle cx="24" cy="24" r="5"/>',
 "check": '<path d="M10 25l9 9 19-19"/>',
 "x": '<path d="M15 15l18 18M33 15L15 33"/>',
 "heart": '<path d="M24 40s-15-8.5-15-19a8 8 0 0 1 15-4 8 8 0 0 1 15 4c0 10.5-15 19-15 19z"/>',
 "palette": '<path d="M24 6a18 18 0 0 0 0 36c2.5 0 3.5-2 2.5-4s0-4 2.5-4h5a8 8 0 0 0 8-8C42 14 34 6 24 6z"/><circle cx="16" cy="20" r="1.5"/><circle cx="24" cy="14" r="1.5"/><circle cx="32" cy="20" r="1.5"/>',
 "layers": '<path d="M24 6l18 9-18 9-18-9z"/><path d="M6 24l18 9 18-9"/><path d="M6 33l18 9 18-9"/>',
 "arrow": '<path d="M40 24H8M18 14L8 24l10 10"/>',
}

def svg(name, size=78, sw=None):
    s = f' style="stroke-width:{sw}"' if sw else ""
    return f'<svg width="{size}" height="{size}" viewBox="0 0 48 48"{s}>{ICONS[name]}</svg>'

AR = "٠١٢٣٤٥٦٧٨٩"
def ar(n): return "".join(AR[int(c)] for c in f"{n:02d}")

def page(n, total=8, dark=False, body="", css="", pager="mid"):
    pg = {"on": '<i class="on"></i><i></i><i></i>', "mid": '<i></i><i class="mid"></i><i></i>',
          "end": '<i></i><i></i><i class="on"></i>'}[pager]
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="UTF-8">
<link rel="stylesheet" href="fonts.css"><link rel="stylesheet" href="style.css"><link rel="stylesheet" href="common.css">
<style>{css}</style></head><body>
<div class="slide {'bg-dark' if dark else 'bg-light'}">
 <div class="header"><div class="handle">ABLASARAHQ8@</div><div class="logo"></div></div>
 <div class="dots">{'<i></i>'*15}</div>
 <div class="pager">{pg}</div>
{body}
 <div class="page-number"><span dir="ltr">{ar(n)} / {ar(total)}</span></div>
</div></body></html>'''

slides = {}

# ---------- ١ الغلاف (يتحرك) ----------
slides[1] = page(1, pager="on", css='''
.main{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px;margin-top:40px;margin-bottom:120px}
h1{font-size:132px;line-height:1.3}
.sub{font-size:40px;line-height:1.65;max-width:880px}
.sub b{color:#2d1f3d;font-weight:600}
.heroWrap{position:relative;width:230px;height:230px;display:flex;align-items:center;justify-content:center}
.hero{width:200px;height:200px;background:linear-gradient(135deg,#FE9A6C,#C9617D);border-radius:58px;display:flex;align-items:center;justify-content:center;box-shadow:0 22px 50px rgba(201,97,125,.32);position:relative;overflow:hidden;animation:float 3s ease-in-out infinite}
.hero svg{stroke:#fff;fill:none;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.hero::after{content:"";position:absolute;top:-40%;left:-120%;width:60%;height:180%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent);transform:rotate(20deg);animation:shine 3s ease-in-out infinite}
.hero .a,.hero .b{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
.hero .a{animation:swapA 3s ease-in-out infinite}.hero .b{animation:swapB 3s ease-in-out infinite}
.spark{position:absolute;width:26px;height:26px;animation:tw 1.5s ease-in-out infinite}
.spark svg{fill:#FE9A6C;stroke:none}
.s1{top:-8px;left:-26px}.s2{bottom:6px;right:-34px;animation-delay:.5s}.s3{top:30px;right:-44px;width:16px;height:16px;animation-delay:1s}
.s3 svg{fill:#C9617D}
.swipe{position:absolute;bottom:130px;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:14px;font-size:26px;font-weight:600;color:#2d1f3d}
.swipe span{width:48px;height:48px;border-radius:50%;background:#2d1f3d;color:#fff;display:flex;align-items:center;justify-content:center;font-size:24px;animation:nudge 1.5s ease-in-out infinite}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-14px)}}
@keyframes shine{0%,55%{left:-120%}85%,100%{left:160%}}
@keyframes tw{0%,100%{opacity:.25;transform:scale(.7) rotate(0)}50%{opacity:1;transform:scale(1.1) rotate(20deg)}}
@keyframes nudge{0%,100%{transform:translateX(0)}50%{transform:translateX(-12px)}}
@keyframes swapA{0%,40%{opacity:1;transform:scale(1)}50%,90%{opacity:0;transform:scale(.6)}100%{opacity:1;transform:scale(1)}}
@keyframes swapB{0%,40%{opacity:0;transform:scale(.6)}50%,90%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(.6)}}
''', body=f'''
 <div class="main">
  <div class="heroWrap">
   <div class="hero"><div class="a">{svg("folder",104)}</div><div class="b">{svg("globe",104)}</div></div>
   <div class="spark s1"><svg viewBox="0 0 24 24"><path d="M12 0l3 9 9 3-9 3-3 9-3-9-9-3 9-3z"/></svg></div>
   <div class="spark s2"><svg viewBox="0 0 24 24"><path d="M12 0l3 9 9 3-9 3-3 9-3-9-9-3 9-3z"/></svg></div>
   <div class="spark s3"><svg viewBox="0 0 24 24"><path d="M12 0l3 9 9 3-9 3-3 9-3-9-9-3 9-3z"/></svg></div>
  </div>
  <div class="pill">تجربتي · دورة ملف الإنجاز الإلكتروني</div>
  <h1>ليش سويت<br><span class="g">هالـ{T}دورة؟</span></h1>
  <div class="sub">بعد ما سويت <b>أكثر من ملف إنجاز</b> على مدار السنين..<br>ودرّبت <b>أكثر من دورة</b> للملفات الإلكترونية</div>
 </div>
 <div class="swipe">اسحبوا وشوفوا <span>←</span></div>
''')

# ---------- ٢ المصداقية ----------
slides[2] = page(2, css='''
.main{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:56px;margin-top:60px}
h1{font-size:104px;line-height:1.35}
.ico.big{width:170px;height:170px;border-radius:48px}
.card{background:#fff;border-radius:40px;box-shadow:0 14px 40px rgba(45,31,61,.07);padding:56px 64px;max-width:860px;text-align:center;position:relative}
.card .q{position:absolute;top:-34px;right:60px;width:68px;height:68px;border-radius:20px;background:#2d1f3d;color:#fff;font-size:64px;line-height:90px;text-align:center;font-weight:700}
.card .t{font-size:52px;font-weight:700;color:#2d1f3d;line-height:1.5}
.card .d{font-size:40px;line-height:1.6;margin-top:16px}
.card .d b{color:#C9617D;font-weight:600}
''', body=f'''
 <div class="main">
  <div class="ico big hot">{svg("bulb",92)}</div>
  <h1>ما سويتها من النت..<br>من <span class="g">احتيـ{T}اجي</span> أنا</h1>
  <div class="card"><div class="q">”</div>
   <div class="t">الحل اللي لقيته</div>
   <div class="d sub">وخلّى <b>إنجازاتي ما تروح</b>..<br>وأقدر أوثقها بطريقة ذكية</div>
  </div>
 </div>
''')

# ---------- ٣ حجم الدورة: من ورق إلى موقع ----------
slides[3] = page(3, css='''
h1{font-size:84px;line-height:1.35;margin-top:130px}
.sub.top{font-size:34px;margin-top:22px}
.vis{position:relative;height:470px;margin-top:40px}
.paper{position:absolute;right:20px;top:70px;width:290px}
.sheet{position:absolute;width:250px;height:320px;background:#fff;border-radius:18px;box-shadow:0 10px 30px rgba(45,31,61,.09);padding:34px 30px}
.sheet i{display:block;height:12px;border-radius:6px;background:#eadfe4;margin-bottom:18px}
.sheet i.s{width:60%}.sheet i.h{background:#d9c7d6;width:45%;height:16px;margin-bottom:28px}
.sh1{top:30px;right:40px;transform:rotate(9deg)}.sh2{top:14px;right:16px;transform:rotate(-6deg)}.sh3{top:0;right:28px}
.clip{position:absolute;top:-16px;right:118px;width:46px;height:30px;border:6px solid #b9a6b6;border-bottom:none;border-radius:12px 12px 0 0;z-index:3}
.tag{position:absolute;bottom:-6px;right:70px;font-size:26px;font-weight:600;color:#7a6b74;background:#f3e9ee;padding:8px 24px;border-radius:30px}
.tag.on{right:auto;left:205px;color:#fff;background:linear-gradient(135deg,#FE9A6C,#C9617D)}
.arr{position:absolute;right:365px;top:200px;width:84px;height:84px;border-radius:50%;background:#2d1f3d;display:flex;align-items:center;justify-content:center}
.arr svg{stroke:#fff;fill:none;stroke-width:4;stroke-linecap:round;stroke-linejoin:round}
.browser{position:absolute;left:0;top:30px;width:460px;border-radius:22px;background:#fff;box-shadow:0 20px 50px rgba(45,31,61,.14);overflow:hidden}
.bar{height:38px;background:#f6eef1;display:flex;align-items:center;gap:8px;padding:0 16px;direction:ltr}
.bar b{width:11px;height:11px;border-radius:50%;background:#FE6C77}.bar b:nth-child(2){background:#FE9A6C}.bar b:nth-child(3){background:#d9c7d6}
.bar span{flex:1;height:18px;border-radius:9px;background:#fff;margin-left:12px}
.browser img{display:block;width:100%}
.chips{display:flex;flex-wrap:wrap;justify-content:center;gap:14px;margin-top:6px}
.chips span{font-size:26px;font-weight:600;color:#7D579B;background:#fff;border:2px solid #eadfe4;padding:10px 24px;border-radius:30px}
.cap{font-size:32px;text-align:center;margin-top:24px}
''', body=f'''
 <h1>من ورقة وملف مطبوع..<br>لين <span class="g">موقـ{T}ـع</span> كامل</h1>
 <div class="vis">
  <div class="paper">
   <div class="clip"></div>
   <div class="sheet sh1"><i class="h"></i><i></i><i></i><i class="s"></i><i></i><i class="s"></i></div>
   <div class="sheet sh2"><i class="h"></i><i></i><i class="s"></i><i></i><i></i><i class="s"></i></div>
   <div class="sheet sh3"><i class="h"></i><i></i><i></i><i class="s"></i><i></i><i></i></div>
  </div>
  <div class="tag">قبل</div>
  <div class="arr">{svg("arrow",44)}</div>
  <div class="browser"><div class="bar"><b></b><b></b><b></b><span></span></div><img src="demo_desk.jpg"></div>
  <div class="tag on">بعد</div>
 </div>
 <div class="sub cap">يناسب احتياجاتكم.. <b style="color:#2d1f3d;font-weight:600">وبالتقسيمة اللي تبونها</b></div>
 <div class="chips" style="margin-top:22px"><span>السيرة الذاتية</span><span>الشهادات</span><span>الأنشطة</span><span>شواهد الأداء</span><span>آراء أولياء الأمور</span></div>
''')

# ---------- ٤ النتيجة: موقع (يتحرك) ----------
slides[4] = page(4, css='''
h1{font-size:78px;line-height:1.35;margin-top:130px}
.row{display:flex;align-items:center;gap:56px;margin-top:44px}
.feats{flex:1;display:flex;flex-direction:column;gap:46px}
.f{display:flex;align-items:center;gap:26px}
.f .ico{width:104px;height:104px;border-radius:30px}
.f .t{font-size:38px;font-weight:700;color:#2d1f3d}
.f .d{font-size:27px;line-height:1.45;text-align:right;margin-top:4px}
.phone{position:relative;width:360px;height:720px;border-radius:54px;background:#2d1f3d;padding:16px;box-shadow:0 30px 60px rgba(45,31,61,.25);flex-shrink:0}
.screen{width:100%;height:100%;border-radius:44px;overflow:hidden;position:relative;background:#fbf1f1}
.screen img{width:100%;display:block;animation:scroll 10s ease-in-out infinite}
.notch{position:absolute;top:26px;left:50%;transform:translateX(-50%);width:110px;height:28px;border-radius:16px;background:#2d1f3d;z-index:3}
.demo{position:absolute;bottom:-22px;left:50%;transform:translateX(-50%);font-size:22px;font-weight:600;color:#fff;background:#C9617D;padding:8px 22px;border-radius:24px;white-space:nowrap;z-index:4}
@keyframes scroll{0%,12%{transform:translateY(0)}88%,100%{transform:translateY(calc(-100% + 688px))}}
''', body=f'''
 <h1>النتيجة؟ مو ملف مطبوع..<br>النتيجة <span class="g">موقـ{T}ـع</span></h1>
 <div class="row">
  <div class="feats">
   <div class="f"><div class="ico">{svg("link",58)}</div><div><div class="t">رابط واحد</div><div class="d sub">تشاركونه مع الإدارة والموجهة</div></div></div>
   <div class="f"><div class="ico">{svg("doccheck",58)}</div><div><div class="t">شواهدكم مرتبة</div><div class="d sub">حسب بنود تقييم الأداء</div></div></div>
   <div class="f"><div class="ico hot">{svg("sparkle",58)}</div><div><div class="t">مساعد ذكي</div><div class="d sub">يحسّن صياغة ملفكم</div></div></div>
  </div>
  <div class="phone"><div class="notch"></div><div class="screen"><img src="demo_scroll.jpg"></div><div class="demo">ملف تجريبي</div></div>
 </div>
''')

# ---------- ٥ لمنو؟ ----------
slides[5] = page(5, css='''
.main{flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px;margin-top:110px}
h1{font-size:96px;line-height:1.3}
.box{border-radius:40px;padding:48px 56px;display:flex;flex-direction:column;gap:28px}
.yes{background:#fff;box-shadow:0 14px 40px rgba(45,31,61,.07)}
.no{background:#2d1f3d}
.bt{font-size:40px;font-weight:700;color:#2d1f3d;display:flex;align-items:center;gap:16px}
.no .bt{color:#fef8f5}
.it{display:flex;align-items:center;gap:22px;font-size:34px;font-weight:500;color:#2d1f3d}
.no .it{color:#e8dbe3}
.mk{width:52px;height:52px;border-radius:16px;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.mk svg{fill:none;stroke-width:5;stroke-linecap:round;stroke-linejoin:round}
.yes .mk{background:linear-gradient(135deg,#FE9A6C,#C9617D)}.yes .mk svg{stroke:#fff}
.no .mk{background:rgba(254,248,245,.12)}.no .mk svg{stroke:#FE9A6C}
''', body=f'''
 <div class="main">
  <h1>لمنو <span class="g">هالـ{T}دورة؟</span></h1>
  <div class="box yes">
   <div class="bt">تناسبكم لو</div>
   <div class="it"><div class="mk">{svg("check",30)}</div>ملفكم ورقي وتعبتوا منه</div>
   <div class="it"><div class="mk">{svg("check",30)}</div>إنجازاتكم متفرقة وتضيع</div>
   <div class="it"><div class="mk">{svg("check",30)}</div>تبون شواهدكم مرتبة حسب بنود التقييم</div>
  </div>
  <div class="box no">
   <div class="bt">ما تحتاجونها لو</div>
   <div class="it"><div class="mk">{svg("x",30)}</div>عندكم ملف إلكتروني جاهز ومرتب ومحدّث</div>
  </div>
 </div>
''')

# ---------- ٦ السعر وشنو تاخذون ----------
slides[6] = page(6, css='''
.top{margin-top:150px;display:flex;flex-direction:column;align-items:center;gap:6px}
.top .l{font-size:44px;font-weight:600;color:#2d1f3d}
.price{font-size:190px;font-weight:700;line-height:1.1;display:flex;align-items:baseline;gap:20px}
.price small{font-size:64px;font-weight:700;color:#2d1f3d}
.list{margin-top:40px;display:grid;grid-template-columns:1fr 1fr;gap:28px}
.c{background:#fff;border-radius:34px;box-shadow:0 12px 34px rgba(45,31,61,.07);padding:34px 32px;display:flex;flex-direction:column;align-items:flex-start;gap:18px}
.c .ico{width:88px;height:88px;border-radius:26px;box-shadow:none;background:#f6eef4}
.c .ico.hot{background:linear-gradient(135deg,#FE9A6C,#C9617D)}
.c .t{font-size:34px;font-weight:700;color:#2d1f3d}
.c .d{font-size:25px;line-height:1.5;text-align:right;margin-top:-8px}
.c.wide{border:3px solid #FE9A6C}
''', body=f'''
 <div class="top"><div class="l">كل هذا بـ</div><div class="price"><span class="g">٣٥</span><small>د.ك</small></div></div>
 <div class="list">
  <div class="c"><div class="ico">{svg("play",50)}</div><div class="t">الدورة مسجّلة</div><div class="d sub">على الموقع، تشوفونها بالوقت<br>اللي يناسبكم</div></div>
  <div class="c"><div class="ico">{svg("laptop",50)}</div><div class="t">يوم تطبيقي أونلاين</div><div class="d sub">نطبّق مع بعض<br>خطوة بخطوة</div></div>
  <div class="c"><div class="ico">{svg("chat",50)}</div><div class="t">متابعة بالواتساب</div><div class="d sub">أي شي يوقفكم<br>أنا موجودة</div></div>
  <div class="c wide"><div class="ico hot">{svg("calendar",50)}</div><div class="t">المنصة سنة كاملة</div><div class="d sub">رابطكم الخاص + مساعد<br>الصياغة + تصميمين</div></div>
 </div>
''')

# ---------- ٧ قبل ما تشتركون ----------
steps = [("eye", "ادخلوا ملف مريم التجريبي", "وتصفحوه من جوالكم"),
         ("doccheck", "شوفوا الشواهد", "كيف مرتبة حسب بنود التقييم"),
         ("palette", "تخيلوا ملفكم", "بنفس الشكل وبتصميمكم"),
         ("heart", "لو حسيتوا يفيدكم", "وقتها اشتركوا")]
rows = "".join(f'<div class="st"><div class="ico{" hot" if i==3 else ""}"><span class="num">{AR[i+1]}</span>{svg(ic,56)}</div><div><div class="t">{t}</div><div class="d sub">{d}</div></div></div>' for i,(ic,t,d) in enumerate(steps))
slides[7] = page(7, css='''
h1{font-size:96px;line-height:1.3;margin-top:150px}
.steps{flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px;margin-top:20px;padding-right:20px}
.st{display:flex;align-items:center;gap:36px}
.st .ico{width:120px;height:120px;border-radius:34px}
.t{font-size:42px;font-weight:700;color:#2d1f3d}
.d{font-size:30px;text-align:right;margin-top:4px}
.line{position:absolute;right:158px;top:520px;height:620px;border-right:4px dashed #cdbfc9;z-index:0}
.st{position:relative;z-index:1}
''', body=f'''
 <h1>قبل ما <span class="g">تشتركـ{T}ـون</span></h1>
 <div class="line"></div>
 <div class="steps">{rows}</div>
''')

# ---------- ٨ CTA ----------
slides[8] = page(8, dark=True, pager="end", css='''
.main{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px;position:relative;z-index:2}
h1{font-size:120px;line-height:1.3}
.sub{font-size:36px;line-height:1.65;color:#d8c9d6;max-width:820px}
.sub b{color:#fff;font-weight:600}
.cm{display:flex;align-items:center;gap:20px;background:#fff;border-radius:60px;padding:18px 26px 18px 40px;box-shadow:0 20px 50px rgba(0,0,0,.25)}
.av{width:64px;height:64px;border-radius:50%;background:linear-gradient(135deg,#FE9A6C,#C9617D)}
.cm .n{font-size:22px;font-weight:600;color:#7a6b74}
.cm .w{font-size:40px;font-weight:700;color:#2d1f3d}
.cm svg{stroke:#FE6C77;fill:#FE6C77;margin-right:30px}
.follow{font-size:28px;font-weight:600;color:#2d1f3d;background:#fef8f5;padding:14px 34px;border-radius:40px}
''', body=f'''
 <div class="main">
  <div class="cm"><div class="av"></div><div><div class="n">تعليقكم</div><div class="w">ملف</div></div>{svg("heart",40)}</div>
  <h1>اكتبوا <span class="g">ملف</span><br>بالكومنت</h1>
  <div class="sub">وأرسل لكم بالخاص <b>رابط ملف مريم التجريبي</b><br>ورابط التسجيل بالدورة</div>
  <div class="follow">+ تابعوا ABLASARAHQ8@</div>
 </div>
''')

for n, html in slides.items():
    with open(os.path.join(D, f"slide{n}.html"), "w", encoding="utf-8") as f:
        f.write(html)
print("built", len(slides))
