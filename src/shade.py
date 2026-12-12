from detail import *
def directions(v,f):
    # Area-weighted normals, with a short diffusion step for contour continuity.
    a,b,c,d=v[f].transpose(1,0,2)
    nf=np.cross(c-a,d-b)
    ids=f.ravel()
    def agg(v):return np.stack([np.bincount(ids,weights=x) for x in v.T],axis=1).astype('f')
    def unit(n):return n/np.linalg.norm(n,axis=1,keepdims=True).clip(min=1e-8)
    n=unit(agg(nf.repeat(4,axis=0)))
    for i in range(2):
        n=unit(.46*n+.54*unit(agg(n[np.roll(f,1,1).ravel()])))
    return n
def ambient(v,f,n,unit):
    # Visibility of a diffuse sphere. Common to the web and Blender materials.
    c=v[f].mean(axis=1)
    P=np.concatenate([v,c]);N=len(v)
    AO=np.zeros(N,'f'); tot=np.zeros(N,'f')
    for i in range(52):
        z=2*(i+.5)/52-1
        a=i*math.pi*(3-math.sqrt(5));r=math.sqrt(1-z*z)
        d=np.array([r*math.cos(a),r*math.sin(a),z],'f')
        u=np.array([-math.sin(a),math.cos(a),0],'f');b=np.cross(d,u)
        def dot(p,t):return p[:,0]*t[0]+p[:,1]*t[1]+p[:,2]*t[2]
        w=np.maximum(dot(n,d),0)
        res=math.ceil(34/unit)
        ix=((dot(P,u)+17)/unit).astype('i')+res*((dot(P,b)+17)/unit).astype('i')
        H=dot(P,d);buf=np.full(res*res,-100,'f')
        np.maximum.at(buf,ix,H)
        gap=buf[ix[:N]]-H[:N]
        AO+=w*smooth(.074,.21,gap*(.4+.6*w))*(1-.63*smooth(1.3,9,gap))
        tot+=w
    occ=AO/tot
    ids=f.ravel();nbr=np.roll(f,1,1).ravel();count=np.bincount(ids)
    for k in range(8):occ=.58*occ+.42*np.bincount(ids,weights=occ[nbr])/count
    return occ.astype('f')
def paint(v,f,step,stage):
    x,y,z=v.T
    enamel=smooth(-.05,.083,z-cej(x,y))
    n=directions(v,f)
    oc=ambient(v,f,n,step*1.65)
    a=np.arctan2(y,x)
    # long bands of subtle variation in the root, less chroma towards cusp edges
    import natural
    undulation=natural.field(.77*x,.77*y,.52*z,461)
    rootLine=natural.field(3.4*x,3.4*y,.73*z,462)
    grain=np.random.default_rng(4616).normal(0,.64,len(x))
    b=.5+.5*undulation
    # Trace the grooves on the crown only
    mask=z>3.25
    stain=np.zeros_like(z);wash=stain.copy()
    _,st,w=sculpt(x[mask],y[mask],np.zeros(mask.sum()),5)
    stain[mask]=st;wash[mask]=w
    contact=smooth(3.35,5.08,z)
    stain*=contact;wash*=contact
    mb=x+.97-.067*(z-4)
    db=x-3.59+.27*(z-4)
    ling=x+.33-.04*(z-4)
    stain=np.maximum(stain,smooth(2.2,3.8,y)*(.46*g(mb/.081)*smooth(2.58,3.0,z)+.204*g(db/.102)*smooth(3.1,4.55,z)))
    stain=np.maximum(stain,smooth(-2.2,-4.6,y)*.15*g(ling/.094)*smooth(4.12,5.44,z))
    stain=np.maximum(stain,.78*g(mb/.122)*g((z-2.85)/.143)*smooth(2.4,4,y))
    stain*=.92+.113*np.sin(5.3*x-3.5*y)+.05*grain
    base=np.array([217,180,136])+smooth(-1,-12,z)[:,None]*[12,17,19]
    base+=(3.7*undulation+1.05*rootLine+.78*grain)[:,None]
    base-=g((z-cej(x,y)+.095)/.115)[:,None]*[7,10,12]
    crown=np.array([249,239,216])-g((z-cej(x,y)+.1)/2.54)[:,None]*[10,24,36]
    crown+=smooth(5.68,7.23,z)[:,None]*[-1,4,16]
    crown+=((2.4*undulation+.46*rootLine+.30*grain)[:,None])
    crown-=wash[:,None]*[17,35,48]
    if stage>=7:
        import natural
        base,crown,stain=natural.chroma(x,y,z,oc,enamel,stain,wash,base,crown)
    crown=blend(crown,np.array([127,71,34]),clamp(.89*stain[:,None]))
    rgb=blend(base,crown,enamel[:,None])
    rgb*=1-.14*oc[:,None]
    return rgb,dict(n=n.astype('f'),enamel=enamel.astype('f'),occ=oc,stain=stain.astype('f'))
