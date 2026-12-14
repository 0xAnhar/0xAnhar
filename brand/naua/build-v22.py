exec(open('build21.py').read().split("for tag,fn")[0])
def ya_u():  # naua's u + a half-size n arch on its right stem (user's sketch)
    rs=R/2; rx=RIGHT; acx=rx-rs; us=acx-rs; ul=us-2*R
    return f'<path d="M{f(ul)} 27 V{f(BOT-R)} A{R} {R} 0 0 0 {f(us)} {f(BOT-R)} V{f(TOP+rs)} A{f(rs)} {f(rs)} 0 0 1 {f(rx)} {f(TOP+rs)} V84"/>', ul
for n,c in {'':None,'-solid':'#035949','-white':'#FFFFFF'}.items():
    open(f'v22{n}.svg','w').write(svg(ya_u(),c))
