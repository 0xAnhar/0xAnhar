exec(open('build24.py').read().split("open('v24.svg'")[0])
def split(p0,p1,p2,p3,t):
    L=lambda a,b:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
    a,b,c=L(p0,p1),L(p1,p2),L(p2,p3); d,e=L(a,b),L(b,c); return a,d,L(d,e)
def ya_flow_short(yend):
    P=[(acx+6,TOP),(rx-2,TOP),(rx+3,64),(rx,118)]
    lo,hi=0,1
    for _ in range(60):
        t=(lo+hi)/2; y=split(*P,t)[2][1]
        lo,hi=(t,hi) if y<yend else (lo,t)
    c1,c2,e=split(*P,lo)
    d=(f'M{f(ul)} 27 V{f(BOT-R)} A{R} {R} 0 0 0 {f(us)} {f(BOT-R)} '
       f'C{f(us)} 70 {f(acx-rs*0.85)} {f(TOP)} {f(acx+6)} {f(TOP)} '
       f'C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(e[0])} {f(e[1])}')
    return f'<path d="{d}"/>', ul
for n,c in {'':None,'-solid':'#035949','-white':'#FFFFFF'}.items():
    open(f'v25{n}.svg','w').write(svg(ya_flow_short(95),c))
