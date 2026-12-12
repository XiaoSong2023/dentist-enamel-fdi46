from pathlib import Path
import numpy as np
D=Path(__file__).resolve().parent
outer=dict(np.load(D/'live.npz'));inner=dict(np.load(D/'core3.npz'))
v=outer['v'];x,y,z=v.T
print('Z0 reference crown',np.ptp(v[z>0],axis=0),'apex M and D',z[x<0].min(),z[x>0].min())
for a,b in [(-3,1.8),(1.2,1.87),(3.8,.78),(-2.52,-3.6),(1.83,-3.41)]:
    sel=v[(x-a)**2+(y-b)**2<1.10**2]
    print('cusp',sel[np.argmax(sel[:,2])].round(3))
for a,b in [(-3.59,-.69),(-.42,-.64),(3.36,-1.1),(2.45,-.75)]:
    cand=np.flatnonzero((z>3)&((x-a)**2+(y-b)**2<.2**2))
    t=cand[np.argmin(z[cand])]
    print('pit',v[t].round(3),outer['rgb'][t])
for key,sel in [('cusp',z>6.85),('neck',(z>.55)&(z<1.15)),('root',(z<-5)&(z>-10)),('groove',outer['stain']>.72)]:
    print(key,np.median(outer['rgb'][sel],axis=0))
for d in [5,8,11]:
    for s in [-1,1]:
        a=v[(abs(z+d)<.04)&(s*x>0)]
        print(d,s,np.ptp(a,axis=0)[:2].round(2))
for m in [outer,inner]:
    v=m['v'];x,y,z=v.T;c=z[(abs(x)<.053)&(abs(y)<.053)]
    print('Z on axis',c.min(),c.max())
v=inner['v'];x,y,z=v.T
for a,b in [(-2.36,1.65),(.85,1.60),(2.60,.54),(-2.05,-2.52),(1.39,-2.26)]:
    print('horn',z[(x-a)**2+(y-b)**2<.61**2].max())
