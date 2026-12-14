exec(open('build26.py').read().split("for n,c")[0])
old=nun_dot
def dot(s):  # centred on the stem, bottom kept 10 above the arm (gap unchanged)
    return f'<rect x="{f(nr-s/2)}" y="{f(37-s)}" width="{f(s)}" height="{f(s)}"/>'
for s in (12,14):
    for n,c in {'':None,'-solid':'#035949','-white':'#FFFFFF'}.items():
        open(f'v28-{s}{n}.svg','w').write(svg(ya_u(rs,95),c).replace(old,dot(s)))
rows=''.join(f'<div style="padding:4px 20px">{k}</div><img src="{s}" style="display:block;width:1000px">' for k,s in [('v26 · مربع 10','v26.svg'),('مربع 12','v28-12.svg'),('مربع 14','v28-14.svg')])
zoom=''.join(f'<div style="width:300px;height:200px;overflow:hidden;position:relative;border:1px solid #ddd"><img src="{s}" style="position:absolute;width:3000px;left:-1950px;top:0"></div>' for s in ['v26.svg','v28-12.svg','v28-14.svg'])
small=''.join(f'<img src="{s}" style="width:150px">' for s in ['v26.svg','v28-12.svg','v28-14.svg'])
open('b28.html','w').write(f'<body style="margin:0;background:#fff;font:600 18px sans-serif;color:#666">{rows}<div style="display:flex;gap:20px;padding:20px">{zoom}</div><div style="display:flex;gap:60px;padding:20px 40px;background:#f3f3f0">{small}</div></body>')
