from cusps import *
import sys,time
def clamp(v):return np.clip(v,0,1)
def smooth(a,b,t):
    v=clamp((t-a)/(b-a))
    return v*v*(3-2*v)
def g(t):return np.exp(-t*t)
def smin(a,b,r):
    return np.minimum(a,b)-.25/r*np.maximum(r-np.abs(a-b),0)**2
def smax(a,b,r):return -smin(-a,-b,r)
def blend(a,b,t):return a+(b-a)*t
def curve(z,pts):
    x,y=zip(*pts);i=np.clip(np.searchsorted(x,z)-1,0,len(x)-2)
    u=clamp((z-x[i])/(x[i+1]-x[i]))
    a=max(i-1,0);b=min(i+2,len(x)-1)
    m=(y[i+1]-y[a])/(x[i+1]-x[a])*(x[i+1]-x[i]);n=(y[b]-y[i])/(x[b]-x[i])*(x[i+1]-x[i])
    return float((1-u)**2*((1+2*u)*y[i]+u*m)+u*u*((3-2*u)*y[i+1]+(u-1)*n))
def nets(F,step,origin):
    # Positive field outside, each crossing owns a quad in the dual mesh.
    # Resolve checkered sign patterns at saddles by perturbing the least certain corner.
    for attempt in range(6):
        changed=0
        for axis in (0,1,2):
            T=F.transpose(axis,(axis+1)%3,(axis+2)%3)
            B=T<0
            flip=(B[:,1:,1:]==B[:,:-1,:-1])&(B[:,1:,:-1]==B[:,:-1,1:])&(B[:,:-1,:-1]!=B[:,1:,:-1])
            if not np.any(flip):continue
            u,a,b=np.nonzero(flip);changed+=len(u)
            for i,j,k in zip(u,a,b):
                vals=T[i,j:j+2,k:k+2]
                idx=np.unravel_index(abs(vals).argmin(),(2,2))
                vals[idx]=np.copysign(.13*step,-vals[idx])
        if not changed:break
    M=np.zeros(F.shape,np.uint8);inside=F<0
    for i in [0,1]:
        for j in [0,1]:
            for k in [0,1]: M[:-1,:-1,:-1]+=inside[i:i+F.shape[0]-1,j:j+F.shape[1]-1,k:k+F.shape[2]-1]
    ix=np.flatnonzero((M>0)&(M<8)).astype('i')
    ids=np.full(F.size,-1,'i');ids[ix]=np.arange(len(ix))
    v0=np.column_stack(np.unravel_index(ix,F.shape)).astype('f')
    dv=np.zeros_like(v0);counts=np.zeros(len(v0),'f');faces=[]
    axes=[F.shape[1]*F.shape[2],F.shape[2],1];F=F.ravel()
    for i,a in enumerate(axes):
        b=axes[(i+1)%3];c=axes[(i+2)%3]
        for j,k in [(0,0),(0,1),(1,0),(1,1)]:
            p=ix+j*b+k*c;l,r=F[p],F[p+a];mask=(l<0)!=(r<0)
            dv[mask,i]+=l[mask]/(l[mask]-r[mask])
            dv[mask,(i+1)%3]+=j;dv[mask,(i+2)%3]+=k;counts[mask]+=1
            if j+k==0:
                q=p[mask];fi=np.column_stack([ids[q],ids[q-b],ids[q-b-c],ids[q-c]])
                flip=l[mask]<0
                fi[flip]=fi[flip,::-1];faces.append(fi)
    f=np.concatenate(faces)
    assert f.min()>=0 and counts.min()>0
    v=((v0+dv/counts[:,None])[:,::-1]*step+origin).astype('f')
    a=f.flatten();b=f[:,[1,2,3,0]].ravel();cnt=np.bincount(a)
    for w in [.49,.47,.43,.42,.33,.24]:
        for j in range(3):v[:,j]+=w*(np.bincount(a,weights=v[b,j])/cnt-v[:,j])
    return v,f
def cej(x,y):
    return .16-.043*y+.81*smooth(-2,-4.5,x)*g((y+.44)/3.2)+.18*smooth(2,4.6,x)*g((y+.32)/3.6)
def root(x,y,d,mes):
    if mes:
        cx=curve(d,[(0,-2.16),(3,-2.67),(6,-3.56),(8.2,-3.93),(10,-3.82),(12,-3.24),(13.5,-2.44),(14,-2.12)])
        cy=.12+.18*np.sin(d*.52)
        w=curve(d,[(0,2.38),(3,2.19),(5.5,1.96),(8.1,1.73),(10.9,1.42),(13.3,1.11),(14,.9)])
        h=curve(d,[(0,4.02),(3,3.83),(5,3.54),(8,3.17),(11,2.49),(13.3,1.72),(14,1.28)])
        cap=max(0,(d-12.93)/1.07);twist=.032+.146*np.sin(.29*d)
    else:
        cx=curve(d,[(0,2.2),(3,2.48),(5,2.98),(8,3.71),(11,4.55),(12.4,5.04),(13.28,5.27)])
        cy=.07-.21*np.sin(d*.37)
        w=curve(d,[(0,2.28),(3,2.09),(5.5,1.86),(8,1.63),(11,1.24),(12.9,.86),(13.3,.73)])
        h=curve(d,[(0,3.91),(3,3.49),(6,3.01),(9,2.44),(11,1.92),(12.9,1.13),(13.3,.88)])
        cap=max(0,(d-12.28)/1.0);twist=-.09+.05*np.cos(.36*d)
    yy=(y-cy)/h
    xx=(x-cx+(y-cy)*twist)/w
    flute=g((yy+.026+.047*np.sin(d*.44))/.358)
    relief=smooth(.3,3.4,d)*smooth(13.45,9.3,d)
    inner=smooth(-.32,.32,xx if mes else -xx)
    relief=relief*(blend(.27,.31,inner) if mes else blend(.089,.18,inner))
    xx=xx*(1+flute*relief-.053*yy)
    p=2+(.47 if mes else .21)*smooth(13,3,d)
    return w*((abs(xx)**p+abs(yy)**p)**(2/p)+cap**2-1)*.5
def body(x,y,z,top,neck,stage):
    d=-z
    if d>5.85:return np.minimum(root(x,y,d,True),root(x,y,d,False))
    t=smooth(-.25,4.1,z)
    a=curve(z,[(-5,4.36),(-2.2,4.61),(-.1,4.49),(.7,4.62),(2.3,5.08),(4.65,5.52),(5.52,5.36),(6.9,4.83),(8,4.2)])
    b=curve(z,[(-5,4.27),(-2.2,4.5),(0,4.42),(1.2,4.83),(2.5,5.2),(4.13,5.5),(5.2,5.32),(6.4,4.78),(8,3.75)])
    bu=curve(z,[(-5,3.67),(-2,4.26),(0,4.51),(.72,4.81),(1.75,4.99),(3.25,4.73),(4.75,4.25),(6.3,3.47),(8,2.35)])
    li=curve(z,[(-5,3.53),(-2,4.17),(.1,4.42),(1.38,4.93),(3.55,5.49),(4.62,5.38),(5.78,5.04),(7.22,4.66),(8,4.2)])
    # proximal contacts and narrowing of distal and lingual outlines
    xx=(x+.072*t)/np.where(x<-.072*t,a,b)
    y0=(bu-li)*.5
    yy=(y-y0+.04*x*t)/((bu+li)*.5)
    p=2.57+t*(.68-.84*smooth(-1.6,4,x))
    side=((abs(xx*(1-.027*yy))**p+abs(yy)**p)**(1/p)-1)*4.5
    side+=.13*t*smooth(-1,-4.6,y)*smooth(-1,4,x)
    side+=.062*g((z-neck)/.21)-.037*g((z-neck-.36)/.39)
    if z>0:
        mb=x+.97-.067*(z-4)
        db=x-3.59+.27*(z-4)
        ling=x+.33-.04*(z-4)
        side+=smooth(1,4,y)*(.26*g(mb/.72)*smooth(1.65,5,z)+.235*g(db/.65)*smooth(2.4,5,z))
        side+=smooth(-2,-4,y)*.185*g(ling/.66)*smooth(2.2,6,z)
        side-=.095*g((x+2.32)/1.72)*g((z-1.6)/1.06)*smooth(1,4,y)
        if stage>=4:
            side+=smooth(2,4,y)*(.079*g(mb/.157)*smooth(2.51,3.39,z)+.061*g(db/.168)*smooth(3.21,4.8,z))
            side+=.078*g(mb/.17)*g((z-2.85)/.19)*smooth(2.2,3.8,y)
            side+=smooth(-2,-4,y)*.067*g(ling/.151)*smooth(4.14,5.5,z)
    if z>0:
        side+=smooth(1,3.75,y)*(.065*g((x+3.9)/.60)-.069*g((x+2.68-.08*z)/.65)-.075*g((x-1.11)/.83)+.044*g((x-.12)/.5))*smooth(.32,4,z)
        side-=smooth(-2,-4,y)*(.087*g((x+2.44)/1.01)+.071*g((x-1.87)/.97))*smooth(.31,4,z)
        side+=.076*smooth(-2,-4.6,x)*g((y+.49)/1.47)*g((z-2.27)/1.51)
    if z>1.3: return smax(side,(z-top)*.77,.76)
    side+=smooth(1,-3,z)*(.64*g((x+.12)/1.10)*smooth(1,3.5,abs(y))+.17*g(y/1.76)*smooth(-2,-4.1,x))
    if z>-.05:return side
    # Short undivided trunk, concave buccal and lingual furcation entrances.
    floor=d-3.42+.044*y+.025*y*y-.079*x*x
    trunk=smax(side,floor,.92)
    rr=smin(root(x,y,d,True),root(x,y,d,False),.44)
    return blend(blend(side,smin(trunk,rr,1.05),smooth(.05,3.31,d)),rr,smooth(3.42,5.75,d))
# (centre in native mm, external axis, two semiaxes, rotation, modeled terminal depth).
# Two separate mesial exits, one wider distal exit. Ends are capped inside the root.
ports=[
    ((-2.013, .853,-13.875),(.445,.21,-.870),.154,.200,.22,.97),
    ((-2.031,-.299,-13.858),(.391,-.29,-.875),.150,.185,-.27,.91),
    (( 5.480, .119,-13.217),(.333,-.12,-.935),.176,.264,.14,1.08)]
def opening(x,y,z,port):
    centre,axis,a,b,ang,depth=port
    n=np.array(axis);n=n/np.linalg.norm(n)
    u=np.cross(n,[0,1,0]);u=u/np.linalg.norm(u)
    w=np.cross(u,n)
    e=u*math.cos(ang)+w*math.sin(ang);g=w*math.cos(ang)-u*math.sin(ang)
    X,Y,Z=x-centre[0],y-centre[1],z-centre[2]
    def dot(d):return X*d[0]+Y*d[1]+Z*d[2]
    t=-dot(n)
    wide=1.-.177*smooth(-.015,.38,t)+.065*smooth(.42,.93,t)
    r=np.sqrt((dot(e)/a)**2+(dot(g)/b)**2)
    tube=(r-wide)*a
    return smax(tube,t-depth,.091),t,r

def build(step,stage):
    started=time.time();origin=[-6.57,-6.18,-14.38]
    xx,yy,zz=[np.arange(a,b,step) for a,b in zip(origin,[6.84,5.7,8.2])]
    x,y=np.meshgrid(xx,yy);top=occlusal(x,y);neck=cej(x,y)
    if stage>=4:
        from relief import sculpt
        top=sculpt(x,y,top,stage)[0]
    if stage>=7:
        import natural
        top=natural.worn(x,y,top)
    F=np.empty((len(zz),len(yy),len(xx)),'f')
    for i,z in enumerate(zz):F[i]=body(x,y,float(z),top,neck,stage)
    if stage>=8:
        for port in ports:
            (px,py,pz)=port[0]
            I=np.flatnonzero(abs(xx-px)<1.50);J=np.flatnonzero(abs(yy-py)<1.45)
            s=np.s_[J.min():J.max()+1,I.min():I.max()+1]
            for i,z in enumerate(zz):
                if z>pz+1.50 or z<pz-.43:continue
                cut,_,_=opening(x[s],y[s],z,port)
                F[i][s]=smax(F[i][s],-cut,.073)
    v,f=nets(F,step,origin)
    if stage>=7:
        from shade import directions
        v=natural.texture(v,directions(v,f))
    x,y,z=v.T
    c=np.where((z>cej(x,y))[:,None],[252,240,217],[222,188,148])
    extra={}
    if stage>=6:
        from shade import paint
        c,extra=paint(v,f,step,stage)
    if stage>=8:
        # Darken the recessed lining with distance inside, without painting discs on the surface.
        for idx,port in enumerate(ports):
            cut,t,r=opening(x,y,z,port)
            inside=smooth(-.009,.42,t)*smooth(1.33,.98,r)*smooth(1.12,1.02,t/port[-1])
            shadow=smooth(-.03,.22,t)*smooth(1.32,.92,r)*smooth(1.15,1.02,t/port[-1])
            weight=np.maximum(shadow,inside)
            c=blend(c,np.array([56,36,24])+np.clip(1.-t[:,None]*2.4,0,1)*[51,39,26],weight[:,None])
            extra['port'+str(idx)]=(smooth(1.43,1.04,r)*smooth(-.14,-.014,t)*smooth(1.13,1.04,t/port[-1])).astype('f')
    if stage>=6:
        v[:,0]*=1.0068;v[:,1]*=.9955;v[:,2]*=np.where(v[:,2]>0,.98843,1.)
    if stage>=7:
        v[:,0]*=11/np.ptp(v[v[:,2]>0,0]);v[:,1]*=10.5/np.ptp(v[v[:,2]>0,1])
        v[:,2]*=np.where(v[:,2]>0,7.5/v[:,2].max(),-14/v[:,2].min())
    print('seconds',time.time()-started,'dimensions',np.ptp(v,axis=0),'chi',len(v)-len(f))
    publish(v,f,c,'46  •  0'+str(stage)+'   '+['双根塑形与根分叉','主沟与点隙','三角嵴与副沟','牙颈色阶与窝沟着色','精修与抛光','根尖孔与末端短段'][stage-3],**extra)
if __name__=='__main__':build(float(sys.argv[1]),int(sys.argv[2]))
