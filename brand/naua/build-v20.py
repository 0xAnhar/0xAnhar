# Arabic wordmark built from naua's own letter parts (measured from the Latin logo)
palm=open('palm.txt').read()
SW=10; TOP=19; BASE=163.5; BOT=166       # stroke, arch top (centreline), stem ends, bowl bottom (centreline)
R=65                                      # n / u arch radius
RA=73.5; ACY=92.5                         # a circle radius / centre y
G=["#086D52","#257E50","#3E8B4D","#64A54E","#8DC456"]
f=lambda v: f"{v:.2f}".rstrip('0').rstrip('.')
# ن = naua's u, right arm shortened, the cut piece becomes the dot
nr,nl=735,605; ncx=(nr+nl)/2; ncy=BOT-R
nun=f'<path d="M{f(nl)} 27 V{f(ncy)} A{R} {R} 0 0 0 {f(nr)} {f(ncy)} V47"/>'
nun_dot=f'<rect x="{f(nr-5)}" y="27" width="10" height="10"/>'
# و = naua's a (full circle + stem from mid-height); optional tail = u's arc
sx=550; acx=sx-RA
waw_a=f'<circle cx="{f(acx)}" cy="{f(ACY)}" r="{RA}"/><path d="M{f(sx)} 84 V{f(BASE)}"/>'
waw_tail=f'<circle cx="{f(acx)}" cy="{f(ACY)}" r="{RA}"/><path d="M{f(sx)} 84 V{f(BOT)} A{R} {R} 0 0 1 {f(sx-R)} {f(BOT+R)}"/>'
# ى = half-size arches (n/u at r/2) for the head + u's radius for the bowl, on the same x-height
rs=R/2; hx=315.5; lx=hx-R
ya=f'<path d="M{f(hx+20)} {f(BOT-4*rs)} H{f(hx)} A{f(rs)} {f(rs)} 0 0 0 {f(hx)} {f(BOT-2*rs)} A{f(rs)} {f(rs)} 0 0 1 {f(hx)} {f(BOT)} H{f(lx)} A{R} {R} 0 0 1 {f(lx)} {f(BOT-2*R)}"/>'
def svg(tail, color=None):
    H=240 if tail else 184
    st=color or "url(#g)"
    w=waw_tail if tail else waw_a
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {H}" width="1000" height="{H}">
  <defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="745" y1="0" x2="175" y2="0">
    {''.join(f'<stop offset="{i/4:g}" stop-color="{c}"/>' for i,c in enumerate(G))}</linearGradient></defs>
  <path fill="{color or '#035949'}" d="{palm}" transform="translate(788 0)"/>
  <g fill="none" stroke="{st}" stroke-width="{SW}" stroke-linecap="butt" stroke-linejoin="round">
    <!-- ن from u --> {nun}
    <!-- و from a --> {w}
    <!-- ى from n/u arcs --> {ya}
  </g>
  <g fill="{st}">{nun_dot}</g>
</svg>
'''
for tail,tag in [(False,'a'),(True,'b')]:
    for n,c in {'':None,'-solid':'#035949','-white':'#FFFFFF'}.items():
        open(f'v20{tag}{n}.svg','w').write(svg(tail,c))
