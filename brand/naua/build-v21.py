exec(open('build20.py').read().split("def svg")[0])
RIGHT=353-5   # ى right extreme (centreline+stroke/2 = 353)
def ya_current():
    rs=R/2; hx=RIGHT-rs; lx=hx-R
    return f'<path d="M{f(hx+20)} {f(BOT-4*rs)} H{f(hx)} A{f(rs)} {f(rs)} 0 0 0 {f(hx)} {f(BOT-2*rs)} A{f(rs)} {f(rs)} 0 0 1 {f(hx)} {f(BOT)} H{f(lx)} A{R} {R} 0 0 1 {f(lx)} {f(BOT-2*R)}"/>', lx-R
def ya_a():   # radii taken from naua's a: head = half of a, bowl = a; full x-height (19→166)
    rs=RA/2; hx=RIGHT-rs; lx=hx-RA
    top=BOT-4*rs
    return f'<path d="M{f(hx+22)} {f(top)} H{f(hx)} A{f(rs)} {f(rs)} 0 0 0 {f(hx)} {f(BOT-2*rs)} A{f(rs)} {f(rs)} 0 0 1 {f(hx)} {f(BOT)} H{f(lx)} A{RA} {RA} 0 0 1 {f(lx)} {f(BOT-2*RA)}"/>', lx-RA
def ya_wave(): # n arch joined to a u bowl
    cx=RIGHT-R; ub=cx-2*R
    return f'<path d="M{f(cx+R)} 120 V{f(84)} A{R} {R} 0 0 0 {f(cx-R)} 84 V{f(BOT-R)} A{R} {R} 0 0 1 {f(ub-R)} {f(BOT-R)} V27"/>', ub-R
def svg(ya, color=None):
    st=color or "url(#g)"; y,left=ya
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 184" width="1000" height="184">
  <defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="745" y1="0" x2="{f(left-5)}" y2="0">
    {''.join(f'<stop offset="{i/4:g}" stop-color="{c}"/>' for i,c in enumerate(G))}</linearGradient></defs>
  <path fill="{color or '#035949'}" d="{palm}" transform="translate(788 0)"/>
  <g fill="none" stroke="{st}" stroke-width="{SW}" stroke-linecap="butt" stroke-linejoin="round">
    {nun}
    {waw_a}
    {y}
  </g>
  <g fill="{st}">{nun_dot}</g>
</svg>
'''
for tag,fn in [('1',ya_current),('2',ya_a),('3',ya_wave)]:
    for n,c in {'':None,'-solid':'#035949','-white':'#FFFFFF'}.items():
        open(f'v21-{tag}{n}.svg','w').write(svg(fn(),c))
