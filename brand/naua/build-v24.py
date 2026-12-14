exec(open('build23.py').read().split("sizes=")[0])
rs=R*0.75; rx=RIGHT; acx=rx-rs; us=acx-rs; ul=us-2*R
def ya_flow():
    # same skeleton as M2, but the right side is one continuous curve: the bowl
    # rises without a straight segment, crests past centre and the leg swings out and down
    k=0.5523
    d=(f'M{f(ul)} 27 V{f(BOT-R)} A{R} {R} 0 0 0 {f(us)} {f(BOT-R)} '
       f'C{f(us)} {f(70)} {f(acx-rs*0.85)} {f(TOP)} {f(acx+6)} {f(TOP)} '
       f'C{f(rx-2)} {f(TOP)} {f(rx+3)} {f(64)} {f(rx)} {f(118)}')
    return f'<path d="{d}"/>', ul
open('v24.svg','w').write(svg(ya_u(rs,120)))
for n,c in {'':None,'-solid':'#035949','-white':'#FFFFFF'}.items():
    open(f'v24-m2{n}.svg','w').write(svg(ya_u(rs,120),c))
    open(f'v24-flow{n}.svg','w').write(svg(ya_flow(),c))
