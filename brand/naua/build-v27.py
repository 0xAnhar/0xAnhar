exec(open('build26.py').read().split("for n,c")[0])
circ=f'<circle cx="{f(acx_w:=sx-RA)}" cy="{f(ACY)}" r="{RA}"/>'
W={
 'w1': f'M{f(sx)} 84 V205',                                            # straight short descender
 'w2': f'M{f(sx)} 84 V165 C{f(sx)} 192 {f(sx-6)} 206 {f(sx-26)} 216',   # descender leaning left
 'w3': f'M{f(sx)} 84 V180 A32 32 0 0 1 {f(sx-32)} 212',                # small hook
}
for k,d in W.items():
    for n,c in {'':None,'-solid':'#035949','-white':'#FFFFFF'}.items():
        s=svg(ya_u(rs,95),c).replace(waw_a,circ+f'<path d="{d}"/>').replace('viewBox="0 0 1000 184" width="1000" height="184"','viewBox="0 0 1000 230" width="1000" height="230"')
        open(f'v27-{k}{n}.svg','w').write(s)
rows=''.join(f'<div style="padding:4px 20px">{k}</div><img src="{s}" style="display:block;width:1000px">' for k,s in [('v26','v26.svg'),('W1 نزول مستقيم قصير','v27-w1.svg'),('W2 نزول مائل لليسار','v27-w2.svg'),('W3 خطّاف صغير','v27-w3.svg')])
small=''.join(f'<img src="v27-{k}.svg" style="width:150px">' for k in W)
open('b27.html','w').write(f'<body style="margin:0;background:#fff;font:600 18px sans-serif;color:#666">{rows}<div style="display:flex;gap:50px;align-items:center;padding:20px 40px;background:#f3f3f0;margin-top:10px"><img src="v26.svg" style="width:150px">{small}</div></body>')
exec(open('build27.py').read().split("for k,d")[0])
W={
 'w4': f'M{f(sx)} 84 V150 C{f(sx)} 196 {f(sx-38)} 214 {f(sx-100)} 214',   # tail sweeps left under the circle
 'w5': f'M{f(sx)} 84 V150 C{f(sx)} 190 {f(sx-25)} 208 {f(sx-65)} 212',    # shorter sweep
}
for k,d in W.items():
    for n,c in {'':None,'-solid':'#035949','-white':'#FFFFFF'}.items():
        s=svg(ya_u(rs,95),c).replace(waw_a,circ+f'<path d="{d}"/>').replace('viewBox="0 0 1000 184" width="1000" height="184"','viewBox="0 0 1000 230" width="1000" height="230"')
        open(f'v27-{k}{n}.svg','w').write(s)
rows=''.join(f'<div style="padding:4px 20px">{k}</div><img src="{s}" style="display:block;width:1000px">' for k,s in [('W4 ذيل ينسحب لليسار تحت الدائرة','v27-w4.svg'),('W5 ذيل أقصر','v27-w5.svg')])
open('b27b.html','w').write(f'<body style="margin:0;background:#fff;font:600 18px sans-serif;color:#666">{rows}<div style="display:flex;gap:50px;align-items:center;padding:20px 40px;background:#f3f3f0;margin-top:10px"><img src="v26.svg" style="width:150px"><img src="v27-w4.svg" style="width:150px"><img src="v27-w5.svg" style="width:150px"><img src="v27-w4-solid.svg" style="width:260px"></div></body>')
