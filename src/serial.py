from pathlib import Path
import numpy as np
D=Path(__file__).parent.resolve()
def outline(v,f,z):
    p=v[:,2];cross=p>z
    ids=f[(cross[f].any(1))&(~cross[f]).any(1)]
    graph={}
    for face in ids:
        edges=[]
        for a,b in zip(face,np.roll(face,-1)):
            if cross[a]!=cross[b]:
                edges.append((min(a,b),max(a,b)))
        if len(edges)==4:print('saddle',z)
        for a,b in zip(edges[::2],edges[1::2]):
            graph.setdefault(a,[]).append(b)
            graph.setdefault(b,[]).append(a)
    out=[]
    while graph:
        a=next(iter(graph));pts=[]
        while a in graph:
            i,j=a;u=(z-p[i])/(p[j]-p[i])
            pts.append(v[i,:2]+(v[j,:2]-v[i,:2])*u)
            b,c=graph.pop(a);a=b if b in graph else c
        out.append(np.array(pts))
    return out
for stage in [3,4]:
    cast=np.load(D/f'core{stage}.npz');shell=np.load(D/f'shell{stage}.npz')
    print(stage)
    for obj in [cast,shell]:
        v,f=obj['v'],obj['f']
        for d in [2.91,5,7.23,9.12,10.05,10.97,12.41,13.07,13.48]:
            contours=outline(v,f,-d)
            print(d,[tuple(float(x) for x in t.mean(0).round(2)) for t in contours if np.ptp(t[:,0])<2])
    for h in [2.92,7.27,10.02,12.39]:
        rings=outline(cast['v'],cast['f'],-h)
        print(h,'M/D',sum(b[:,0].mean()<0 for b in rings),sum(b[:,0].mean()>0 for b in rings))
