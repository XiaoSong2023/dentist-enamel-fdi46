from lumen import *
from relief import sculpt
import natural,inspect
# Keep the dual grid vertex tags for a lossless transfer from the finished enamel.
exec(inspect.getsource(nets).replace('def nets','def indexed').replace('return v,f','return v,f,ix'))
step=.049
origin=[-6.57,-6.18,-14.38]
xx,yy,zz=[np.arange(a,b,step) for a,b in zip(origin,[6.84,5.7,8.2])]
x,y=np.meshgrid(xx,yy);top=natural.worn(x,y,sculpt(x,y,occlusal(x,y),8)[0]);neck=cej(x,y)
F=np.empty((len(zz),len(yy),len(xx)),'f')
for i,z in enumerate(zz):F[i]=body(x,y,float(z),top,neck,8)
G=F.copy()
for port in ports:
    px,py,pz=port[0]
    I=np.flatnonzero(abs(xx-px)<1.50);J=np.flatnonzero(abs(yy-py)<1.45)
    s=np.s_[J.min():J.max()+1,I.min():I.max()+1]
    for i,z in enumerate(zz):
        if z>pz+1.50 or z<pz-.43:continue
        cut,_,_=opening(x[s],y[s],z,port)
        G[i][s]=smax(G[i][s],-cut,.073)
V,Q,old=indexed(G,step,origin)
live=dict(np.load(D/'live.npz'))
print('shell',len(V),len(live['v']),flush=True)
assert len(V)==len(live['v']) and np.array_equal(Q,live['f'])
V=natural.texture(V,directions(V,Q))
scale=[11/np.ptp(V[V[:,2]>0,0]),10.5/np.ptp(V[V[:,2]>0,1]),-14/V[:,2].min(),7.5/V[:,2].max()]
print('scale from reference',scale,flush=True)
def scalev(v):
    v[:,0]*=scale[0];v[:,1]*=scale[1];v[:,2]*=np.where(v[:,2]>0,scale[3],scale[2])
    return v
print('max delta',np.abs(scalev(V)-live['v']).max())
def hollow(stage):
    G=F.copy()
    for i,z in enumerate(zz):
        if z>4.1:continue
        cut=lumen(x,y,float(z),stage,False)
        if z<-11.4:G[i]=smax(F[i],.023*smooth(-13.,-11.4,z)-cut,.073)
        else:G[i]=np.maximum(F[i],.023-cut)
        if z>-11.5 and np.any(cut<0):
            if np.max(F[i][cut<0])>-.09:print('check wall',z,np.max(F[i][cut<0]))
    v,f,tags=indexed(G,step,origin)
    assert len(audit(v,f)[0])==len(v)
    # The outer mesh is unchanged, only the terminal blind caps are replaced.
    ids=np.minimum(np.searchsorted(old,tags),len(old)-1)
    ext=old[ids]==tags
    inner=~ext
    v=scalev(v)
    v[ext]=live['v'][ids[ext]]
    c=live['rgb'][ids];c[inner]=[147,104,75]
    data={}
    for key in ['occ','enamel','stain','port0','port1','port2']:
        data[key]=live[key][ids];data[key][inner]=0
    data['occ'][inner]=.48
    data['wall']=inner;data['n']=directions(v,f)
    print('outer vertices',ext.sum(), 'inner',inner.sum(),flush=True)
    np.savez(D/f'shell{stage}.npz',v=v,f=f,rgb=c,stage='46 • 牙体',**data)
    P=dict(np.load(D/f'pulp{stage}.npz'))
    pv=P['v']
    pv/=np.array([1.0061,.9953,1.00145],dtype='f')
    pv[pv[:,2]>0,2]/=.987
    scalev(pv)
    P['n']=directions(pv,P['f'])
    np.savez(D/f'core{stage}.npz',**P)
    display(pv,P['f'],'46  •  06   髓腔与牙体内壁配准  '+('1-2-1' if stage==3 else '2-1'))
for i in [3,4]:hollow(i)
