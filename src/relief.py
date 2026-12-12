from mesh import *
# All coordinates are millimetres. Terminal value controls local relief and stain.
primary=[
[(-3.59,-.69,.92),(-3.24,-.80,.84),(-2.87,-.75,.76),(-2.23,-.93,.62),(-1.85,-.95,.68),(-1.32,-.80,.88),(-.91,-.82,.95),(-.42,-.64,1),(-.08,-.95,.91),(.25,-1.15,.99),(.57,-1.09,.84),(1.05,-1.16,.71),(1.55,-1.04,.71),(2.09,-.94,.85),(2.45,-.75,.96),(2.94,-.95,.86),(3.36,-1.1,.97)],
[(-.42,-.64,1),(-.54,-.22,.96),(-.5,.07,.85),(-.73,.60,.81),(-.71,1.19,.73),(-.87,1.93,.72),(-.79,2.4,.74),(-.96,3.04,.71),(-.93,3.64,.52),(-1.04,4.14,.24),(-1.05,4.49,0)],
[(.25,-1.15,.94),(.084,-1.67,.88),(.108,-2.16,.76),(-.12,-2.71,.69),(-.18,-3.36,.71),(-.32,-3.9,.61),(-.26,-4.41,.4),(-.33,-5.24,0)],
[(2.45,-.75,.94),(2.48,-.32,.84),(2.62,.17,.74),(2.56,.68,.71),(2.83,1.34,.66),(2.81,1.77,.62),(3.11,2.33,.53),(3.28,2.91,.37),(3.61,3.63,0)]]
pits=[(-3.59,-.69,.16),(-.42,-.64,.195),(.25,-1.15,.106),(2.45,-.75,.096),(3.36,-1.1,.154)]
def stroke(x,y,pts):
    # Arc-length ordered nearest projection on a centripetal interpolated polyline
    p=np.asarray(pts)
    p=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]])
    result=np.full_like(x,80.);strength=np.zeros_like(x)
    for a,b,c,d in zip(p,p[1:],p[2:],p[3:]):
        p0=b;m1=(c-a)*.39;m2=(d-b)*.39
        for t in [.25,.5,.75,1.]:
            p1=(1-t)**2*((1+2*t)*b+t*m1)+t*t*((3-2*t)*c+(t-1)*m2)
            X,Y=x-p0[0],y-p0[1];dx,dy,ds=p1-p0
            k=clamp((X*dx+Y*dy)/(dx*dx+dy*dy+1e-14))
            r2=(X-k*dx)**2+(Y-k*dy)**2
            mask=r2<result
            strength=np.where(mask,p0[2]+k*ds,strength);result=np.minimum(result,r2)
            p0=p1
    return np.sqrt(result),strength
def sculpt(x,y,top,stage):
    x,y=np.array(x,float),np.array(y,float)
    h=top.copy();depth=np.zeros_like(x); stain=depth.copy();wash=depth.copy()
    X=x+.012*np.sin(10*y+3*x)+.006*np.sin(y*18.6-5*x)
    Y=y+.007*np.sin(12*x-3*y)+.013*np.sin(6*x+4*y)
    for i,points in enumerate(primary):
        r,w=stroke(X,Y,points)
        core=g(r/.089); shoulder=g(r/.26); basin=g(r/.54)
        d=w*(.144*core+.164*shoulder+.113*basin)
        if i:d*=1.08
        depth=np.maximum(depth,d)+.083*np.minimum(depth,d)
        stain=np.maximum(stain,(w**1.55)*(.67*core+.23*g(r/.17)))
        wash=np.maximum(wash,w*(.38*shoulder+.32*basin))
    for a,b,k in pits:
        r=np.sqrt((x-a)**2+(y-b)**2)
        depth+=k*(.66*g(r/.132)+.34*g(r/.265))
        stain=np.maximum(stain,1.05*g(r/.112))
        wash+=k*1.04*g(r/.444)
    if stage>=5:
        from detail import refine
        h,stain,wash=refine(X,Y,h,stain,wash)
    return h-depth,stain,wash
