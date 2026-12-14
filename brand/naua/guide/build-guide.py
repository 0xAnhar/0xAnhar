# Builds the one-page construction guide (index.html) for the Arabic naua logo.
import re, pathlib
here = pathlib.Path(__file__).parent
fin = here.parent / 'final'
def inline(name, gid):
    s = (fin / name).read_text()
    s = s.replace('id="g"', f'id="{gid}"').replace('url(#g)', f'url(#{gid})')
    return re.sub(r' width="1000" height="184"', ' role="img" aria-label="شعار نوى"', s)

SW=10; R=65; RA=73.5
G = '#035949'; GHOST = '#b9cfc8'
def wrap(body, x0, x1, label):
    return (f'<svg viewBox="{x0} 0 {x1-x0} 184" role="img" aria-label="{label}">'
            f'<g fill="none" stroke-width="{SW}" stroke-linecap="butt" stroke-linejoin="round">{body}</g></svg>')
def u_path(x, right_top=27): return f'M{x} 27 V101 A65 65 0 0 0 {x+130} 101 V{right_top}'
# Latin letters (ghost) and Arabic letters (brand green), same geometry as the logo
lat_u = wrap(f'<path stroke="{G}" d="{u_path(10)}"/>', 0, 150, 'u')
ar_nun = wrap(f'<path stroke="{GHOST}" d="M140 47 V27"/><path stroke="{G}" d="{u_path(10,47)}"/>'
              f'<rect x="135" y="27" width="10" height="10" fill="{G}" stroke="none"/>', 0, 150, 'ن')
lat_a = wrap(f'<circle stroke="{G}" cx="88.5" cy="92.5" r="73.5"/><path stroke="{G}" d="M162 84 V163.5"/>', 10, 172, 'a')
ar_waw = lat_a.replace('aria-label="a"', 'aria-label="و"')
rs = R*0.75
def ya(ghost):
    ul=10; us=ul+130; rx=us+2*rs
    g = (f'<path stroke="{GHOST}" stroke-dasharray="6 7" d="M{us} 101 V27"/>'
         f'<path stroke="{GHOST}" stroke-dasharray="6 7" d="M{rx} 95 V163.5"/>') if ghost else ''
    return wrap(g + f'<path stroke="{G}" d="M{ul} 27 V101 A65 65 0 0 0 {us} 101 V{19+rs} A{rs} {rs} 0 0 1 {rx} {19+rs} V95"/>', 0, rx+15, 'ى')
lat_n = wrap(f'<path stroke="{G}" d="M10 28 V163.5 M10 84 A65 65 0 0 1 140 84 V163.5"/>', 0, 150, 'n')

steps = [
 ('ن', 'من u ونقطة', [lat_u], ar_nun,
  'حرف u كما هو. قصصنا من ذراعه اليمنى قطعة بحجم سماكة الخط، فصارت هي نقطة النون: مربع 10×10، بنفس النهاية المربعة لحروف naua.'),
 ('و', 'من a كما هي', [lat_a], ar_waw,
  'دائرة a كاملة مع ساقها، بلا أي تعديل. داخل الكلمة، وبين النون والألف المقصورة، تُقرأ واوًا.'),
 ('ى', 'من u وقوس n', [lat_u, lat_n], ya(False),
  'جسم u، وعلى ساقه اليمنى قوس n بثلاثة أرباع حجمه. الطرف النازل يقف عند منتصف الحرف حتى لا يتحوّل إلى n.'),
]
cards = ''.join(f'''<article class="step">
 <div class="pair"><div class="src">{''.join(f'<figure>{s}</figure>' for s in src)}</div><span class="arr" aria-hidden="true">←</span><figure class="dst">{dst}</figure></div>
 <h3><b>{ch}</b> {t}</h3><p>{d}</p></article>''' for ch,t,src,dst,d in steps)

rules = [
 ('10', 'سماكة الخط', 'واحدة في كل الحروف، مثل naua تمامًا.'),
 ('147', 'ارتفاع الحرف', 'من قمة القوس 19 إلى أسفل الحوض 166، مشترك بين الشعارين.'),
 ('65', 'نصف قطر u وn', 'منه بُني جسم النون والألف المقصورة.'),
 ('73.5', 'نصف قطر a', 'دائرة الواو، بلا تغيير.'),
 ('¾', 'قوس الألف المقصورة', 'ثلاثة أرباع قوس n، أي نصف قطر 48.75.'),
 ('61', 'المسافة إلى النخلة', 'نفس المسافة بين النخلة وnaua في الشعار اللاتيني.'),
]
rule_html = ''.join(f'<div class="rule"><span class="num">{n}</span><h4>{h}</h4><p>{p}</p></div>' for n,h,p in rules)

grad = ['#086D52','#257E50','#3E8B4D','#64A54E','#8DC456']
sw = ''.join(f'<span style="background:{c}" title="{c}"></span>' for c in grad)

html = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>بناء شعار نوى</title>
<meta name="claude:search" content="صفحة من دليل هوية تشرح كيف بُني الشعار العربي «نوى» من حروف الشعار اللاتيني naua. تعرض كل حرف عربي بجانب الحرف اللاتيني الذي اشتُق منه، مع قواعد السماكة والمقاسات ونسخ الاستخدام. A brand guidelines page about logo construction, Arabic and Latin wordmarks.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@300;400;600;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light;--bg:#fbfaf6;--ink:#10241f;--mute:#5b6b66;--deep:#035949;--line:#dfe5e1;--lime:#8DC456}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.7 "IBM Plex Sans Arabic",system-ui,sans-serif;overflow-x:clip}}
.band{{padding-block:clamp(36px,5vw,80px);padding-inline:max(5vw,16px)}}
.in{{max-width:1180px;margin-inline:auto}}
h1{{font-size:clamp(34px,5vw,54px);line-height:1.15;font-weight:700;margin:0 0 12px}}
h2{{font-size:clamp(26px,3.4vw,36px);line-height:1.2;margin:0 0 10px}}
p{{margin:0;max-width:62ch}}
svg{{display:block;width:100%;height:auto}}
img{{max-width:100%;height:auto;display:block}}
.logos img{{width:100%}}
figure{{margin:0}}
.hero{{background:#fff}}
.logos{{display:grid;gap:clamp(20px,3vw,36px);margin-top:clamp(28px,4vw,56px)}}
.logos figure{{width:min(100%,760px)}}
.logos .en{{margin-inline-start:auto}}
.lede{{font-size:clamp(19px,2.2vw,23px);color:var(--mute);max-width:40ch}}
.quote{{background:var(--deep);color:#fff}}
.quote p{{font-size:clamp(24px,3.4vw,38px);line-height:1.45;font-weight:300;max-width:30ch}}
.quote b{{font-weight:700;color:var(--lime)}}
.steps{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:20px;margin-top:28px}}
.step{{background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px}}
.pair{{display:flex;align-items:center;gap:12px;height:150px;direction:ltr}}
.src{{display:flex;gap:6px;flex:1;height:100%;align-items:center;justify-content:center;opacity:.45}}
.src figure,.dst{{height:100%}}
.src svg,.dst svg{{height:100%;width:auto;max-width:100%}}
.dst{{flex:1.2;display:flex;justify-content:center}}
.arr{{font-size:26px;color:var(--mute);transform:scaleX(-1)}}
.step h3{{font-size:21px;margin:18px 0 6px;font-weight:600}}
.step h3 b{{font-size:30px;color:var(--deep);margin-inline-end:6px}}
.step p{{color:var(--mute);font-size:16px}}
.rules{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:28px 32px;margin-top:32px}}
.num{{display:block;font-size:clamp(40px,5vw,56px);font-weight:300;color:var(--deep);line-height:1}}
.rule h4{{margin:10px 0 2px;font-size:18px}}
.rule p{{color:var(--mute);font-size:16px}}
.grad{{display:flex;height:56px;border-radius:12px;overflow:hidden;margin-top:24px;max-width:760px;direction:rtl}}
.grad span{{flex:1}}
.note{{font-size:14px;color:var(--mute);margin-top:10px}}
.uses{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:16px;margin-top:28px}}
.use{{border-radius:18px;padding:28px 24px;display:grid;gap:14px;border:1px solid var(--line)}}
.use h4{{margin:0;font-size:17px;font-weight:600}}
.use p{{font-size:15px;opacity:.8}}
.d{{background:var(--deep);color:#fff;border-color:var(--deep)}}
.l{{background:#fff}}
.sm{{display:flex;gap:28px;align-items:end;flex-wrap:wrap;margin-top:24px}}
.sm div{{display:grid;gap:6px;font-size:14px;color:var(--mute)}}
footer{{font-size:14px;color:var(--mute)}}
</style></head><body>

<section class="band hero"><div class="in">
 <h1>نوى: الوجه الآخر لـ naua</h1>
 <p class="lede">الشعار العربي ليس ترجمة للشعار اللاتيني. حروفه هي نفس حروف naua، أُعيد ترتيبها لتُقرأ من الجهة الأخرى.</p>
 <div class="logos">
  <figure class="ar">{inline('naua-logo-ar.svg','g1')}</figure>
  <figure class="en"><img src="naua-en.png" alt="شعار naua اللاتيني" width="1000" height="184"></figure>
 </div>
</div></section>

<section class="band quote"><div class="in">
 <p>نفس السماكة، نفس الأقواس، نفس النهايات المربعة. <b>لم نرسم حرفًا عربيًا جديدًا واحدًا</b>؛ كل حرف في «نوى» مأخوذ من حرف في naua.</p>
</div></section>

<section class="band"><div class="in">
 <h2>كل حرف عربي له أصل لاتيني</h2>
 <p>الحرف اللاتيني بالرمادي، والحرف العربي المشتق منه بالأخضر.</p>
 <div class="steps">{cards}</div>
</div></section>

<section class="band" style="background:#fff"><div class="in">
 <h2>القواعد التي تحكم الشكل</h2>
 <p>كل الأرقام بوحدات ملف الشعار (عرض 1000)، وتنطبق على الشعارين معًا.</p>
 <div class="rules">{rule_html}</div>
 <h2 style="margin-top:56px">التدرّج يقرأ من اليمين</h2>
 <p>يبدأ داكنًا عند النخلة وينتهي فاتحًا عند آخر حرف، عكس اتجاه الشعار اللاتيني، ليتبع اتجاه القراءة العربية.</p>
 <div class="grad">{sw}</div>
 <p class="note">ألوان مؤقتة إلى أن تُعتمد الألوان الخمسة الرسمية للعلامة.</p>
</div></section>

<section class="band"><div class="in">
 <h2>ثلاث نسخ للاستخدام</h2>
 <div class="uses">
  <div class="use l">{inline('naua-logo-ar.svg','g2')}<h4>المتدرّجة</h4><p>الأساسية، على الخلفيات الفاتحة.</p></div>
  <div class="use l">{inline('naua-logo-ar-solid.svg','g3')}<h4>الصلبة</h4><p>للطباعة بلون واحد والمقاسات الصغيرة.</p></div>
  <div class="use d">{inline('naua-logo-ar-white.svg','g4')}<h4>البيضاء</h4><p>على الأخضر الداكن والصور.</p></div>
 </div>
 <h2 style="margin-top:56px">أصغر مقاس</h2>
 <p>تحت 120 بكسل عرضًا تُستخدم النسخة الصلبة؛ التدرّج يضعف عند الأطراف الفاتحة.</p>
 <div class="sm">
  <div><span style="display:block;width:240px">{inline('naua-logo-ar.svg','g5')}</span>240px</div>
  <div><span style="display:block;width:160px">{inline('naua-logo-ar.svg','g6')}</span>160px</div>
  <div><span style="display:block;width:120px">{inline('naua-logo-ar-solid.svg','g7')}</span>120px · صلبة</div>
 </div>
</div></section>

<footer class="band"><div class="in">ملفات الشعار: brand/naua/final — SVG وPNG شفاف بدقة 1x و2x و4x.</div></footer>
</body></html>'''
(here / 'index.html').write_text(html)
