exec(open('build21.py').read().split("for tag,fn")[0])
def ya_u(rs,leg):
    rx=RIGHT; acx=rx-rs; us=acx-rs; ul=us-2*R
    return f'<path d="M{f(ul)} 27 V{f(BOT-R)} A{R} {R} 0 0 0 {f(us)} {f(BOT-R)} V{f(TOP+rs)} A{f(rs)} {f(rs)} 0 0 1 {f(rx)} {f(TOP+rs)} V{f(leg)}"/>', ul
sizes={'S':R/2,'M':R*0.75,'L':R}
legs={'1':84,'2':120,'3':BASE}
cells=[]
for sk,rs in sizes.items():
    for lk,lg in legs.items():
        s=svg(ya_u(rs,lg)).replace('viewBox="0 0 1000 184"','viewBox="60 0 940 184"')
        open(f'v23-{sk}{lk}.svg','w').write(s)
        cells.append(f'<div style="text-align:center"><img src="v23-{sk}{lk}.svg" style="width:310px"><div style="font:600 20px sans-serif;color:#555">{sk}{lk}</div></div>')
open('b23.html','w').write('<body style="margin:0;background:#fff"><div style="display:grid;grid-template-columns:repeat(3,320px);gap:22px 14px;padding:20px">'+''.join(cells)+'</div></body>')
