exec(open('build24.py').read().split("def ya_flow")[0])
# M2 geometry (arch = 3/4 of n), leg shortened to ~mid x-height as in the user's edit
for n,c in {'':None,'-solid':'#035949','-white':'#FFFFFF'}.items():
    open(f'v26{n}.svg','w').write(svg(ya_u(rs,95),c))
