"""Solid, continuous cast of the pulp space. Distances are in native model mm."""
from mesh import *
from shade import directions,ambient
import json
# chamber centre, tip, horizontal base semiaxes, height, twist
horns=[
 (-1.84,1.05,-2.36,1.65,1.06,1.05,3.54,.22),
 ( .61,1.17, .85,1.60, .98,1.03,3.02,-.26),
 (1.87,.30,2.60,.54,.79,.78,2.40,-.22),
 (-1.77,-1.62,-2.05,-2.52,1.09,1.04,3.34,-.29),
 ( .82,-1.48,1.39,-2.26,1.05,.99,2.83,.24)]
def ellipse(x,y,cx,cy,a,b,theta=0,p=2):
    X=x-cx;Y=y-cy;u=math.cos(theta);w=math.sin(theta)
    xx=(u*X+w*Y)/a;yy=(u*Y-w*X)/b
    return (np.sqrt(xx*xx+yy*yy)-1)*min(a,b) if p==2 else ((abs(xx)**p+abs(yy)**p)**(1/p)-1)*min(a,b)
def chamber(x,y,z):
    # Rounded asymmetric quadrilateral. A domed floor above the furcation.
    t=smooth(-1.9,.9,z)
    X=(x+.17-.028*y)/2.99
    Y=(y+.35+t*.11-.089*x)/((2.44+.21*t)*(1-.167*X))
    p=3.37
    wall=((abs(X)**p+abs(Y)**p)**(1/p)-1)*2.65
    wall+=.144*g((x+.73)/.59)*g((y-1.95)/.89)+.11*g((y+.22)/.87)*g((x+3)/.93)
    wall+=.102*g((x-.24)/.78)*g((y+3.)/.57)
    floor=-1.24-.48*X**2-.215*Y**2-.128*g((x+2.03)/.49)-.048*np.sin(1.34*x+1.64*y)
    roof=.485+.115*(x/2.5)**2+.327*Y**2+.083*np.sin(2.13*x-.92*y)
    base=smax(smax(wall,floor-z,.66),z-roof,.78)
    for i,(ax,ay,bx,by,a,b,hi,rot) in enumerate(horns):
        if z>hi+.5 or z<-.97:continue
        k=clamp((z-.16)/(hi-.16))
        width=(1-.81*k**1.19)*(.93+.07*np.cos(5.1*k+i))
        X=blend(ax,bx,k)+.061*math.sin(5.7*k+i)
        Y=blend(ay,by,k)-.058*math.sin(4.32*k-.58*i)
        field=ellipse(x,y,X,Y,a*width,b*width,rot+.16*k)
        field=smax(field,z-hi,.275)
        field=smax(field,-.27-z,.31)
        base=smin(base,field,.825 if i!=2 else .65)
    return base
def naturalize(F,x,y,z):
    # Anatomical ridges and diffuse dentine deposition. No regular surface grain.
    import natural
    take=abs(F)<.23
    if np.any(take):
        a,b=x[take],y[take]
        F[take]+=smooth(-12,-1,z)*(.016*np.sin(3.47*a+np.cos(2.3*z+3.1*b)+4.42*z)+.011*np.cos(3.1*z-.74+2.8*a+np.sin(5.6*b+z)))
    return F
def display(v,f,title):
    np.savez(D/'endo_temp.npz',v=np.asarray(v,'f'),f=np.asarray(f,'i'),title=title)
    os.replace(D/'endo_temp.npz',D/'endo_live.npz')
    print(title,len(v),len(f),v.min(axis=0),v.max(axis=0),flush=True)
def stage_one():
    step=.047
    x,y=np.meshgrid(np.arange(-3.85,3.83,step),np.arange(-3.84,3.36,step))
    F=np.array([naturalize(chamber(x,y,z),x,y,z) for z in np.arange(-2.87,4.52,step)],'f')
    v,f=nets(F,step,[-3.85,-3.84,-2.87])
    display(v,f,'46  •  01   髓室顶、髓室底与五个髓角')
if __name__=='__main__' and sys.argv[1]=='horns':stage_one()
# Level, X,Y centre, semiaxes, rotation. MB and ML share a lumen before redivision.
MB=[
 (.26,-1.84,1.19,.73,.81,.21),(1.36,-2.16,1.52,.535,.64,.19),
 (2.31,-2.51,1.77,.368,.464,.16),(3.55,-2.96,1.88,.304,.419,.03),
 (4.72,-3.39,1.77,.265,.454,-.10),(5.45,-3.61,1.69,.251,.36,-.19),
 (6.34,-3.83,1.471,.231,.391,-.186),(7.22,-3.98,1.22,.205,.367,-.09),
 (7.92,-3.94,.76,.175,.332,.028),(8.33,-3.90,.39,.166,.31,.152),
 (8.81,-3.83,.071,.175,.32,.11),(9.42,-3.80,-.055,.186,.305,.078),
 (10.10,-3.69,-.032,.164,.35,-.137),(10.61,-3.53,.39,.159,.262,-.109),
 (11.24,-3.23,.712,.160,.203,.16),(11.94,-2.912,.836,.144,.171,-.08),
 (12.50,-2.695,.69,.142,.159,-.13),(13.17,-2.37,.683,.137,.17,-.18),
 (13.90,-2.007,.855,.155,.20,-.163)]
ML=[
 (.26,-1.78,-1.38,.74,.85,-.34),(1.34,-2.11,-1.73,.516,.694,-.31),
 (2.31,-2.21,-1.93,.334,.488,-.12),(3.5,-2.54,-1.94,.292,.443,.17),
 (4.45,-2.81,-1.88,.288,.384,.10),(5.15,-3.055,-1.819,.247,.46,.12),
 (6.31,-3.426,-1.632,.229,.364,.02),(7.10,-3.691,-1.273,.198,.348,.113),
 (7.89,-3.787,-.787,.201,.321,.068),(8.4,-3.91,-.301,.165,.312,.192),
 *MB[10:13],(10.60,-3.63,-.423,.151,.249,-.117),
 (11.31,-3.435,-.773,.153,.211,-.17),(12.08,-3.055,-.738,.127,.182,.234),
 (12.67,-2.627,-.357,.132,.193,.12),(13.15,-2.356,-.127,.142,.184,.12),
 (13.93,-2.001,-.278,.14,.18,.11)]
def path_at(d,points):
    return [curve(d,[(row[0],row[i]) for row in points]) for i in range(1,6)]
def section(x,y,d,line):
    cx,cy,a,b,t=path_at(d,line)
    u=math.cos(t);w=math.sin(t)
    X=(x-cx)*u+(y-cy)*w;Y=(y-cy)*u-(x-cx)*w
    # Off-axis flutes become smaller near the foramina.
    amount=smooth(13,5,d)
    X=X+amount*.096*a*np.sin((Y/b)*3.14+d*1.72)
    r=(X/a)**2+(Y/b)**2
    return (np.sqrt(r)-1)*min(a,b)
def to_port(x,y,d,field,i):
    port=ports[i]
    if d<-port[0][2]-.962:return field
    longport=(*port[:5],3.)
    tube,_,_=opening(x,y,-d,longport)
    return blend(field,tube,smooth(-port[0][2]-.962,-port[0][2]-.529,d))
def finish_root(x,y,d,field,mes,cast):
    if d<11.38 or not cast:return field
    # Recess terminal openings slightly inside the root surface.
    rim=root(x,y,d,mes)
    return smax(field,rim+.042,.043)
def connection(x,y,d,x1,y1,d1,x2,y2,d2,thickness,height,bend=.1,sag=.08):
    u=clamp((y-y1)/(y2-y1))
    w=np.sin(np.pi*u)
    cx=x1+(x2-x1)*u+w*bend+.029*w*np.sin(u*9.8)
    depth=d1+(d2-d1)*u+sag*w+.041*np.sin(10.1*u)*w
    h=height*(1.53-.6*w+.17*np.sin(8*u+.3))
    r=np.sqrt(((x-cx)/thickness)**2+((d-depth)/h)**2)
    return smax((r-1)*min(thickness,height),abs(y-(y1+y2)*.5)-abs(y2-y1)*.5,.04)
def mesial(x,y,d,cast=True,details=True):
    mb=to_port(x,y,d,section(x,y,d,MB),0)
    ml=to_port(x,y,d,section(x,y,d,ML),1)
    f=smin(mb,ml,.075)
    if details:
        # Incomplete fins facing each other and an oblique, thin, communicating sheet.
        if 2.5<d<8.05:
            for i,line in enumerate((MB,ML)):
                cx,cy,a,b,theta=path_at(d,line)
                L=(.58+.14*np.sin(d*3.71+i*4.4)+.14*np.cos(5.31*d+i))*smooth(2.5,4,d)*smooth(8.05,6.45,d)
                cy2=cy+(1 if i else -1)*(b*.72+L*.51)
                fin=ellipse(x+.041*np.sin(y*5+d*1.8),y,cx+(.132 if not i else -.055),cy2,.102,.069+.64*L,.15 if not i else .06)
                f=smin(f,smax(fin,max(2.78-d,d-7.78),.14),.125)
        if 4.0<d<7.7:
            f=smin(f,connection(x,y,d,-3.80,1.56,6.18,-3.605,-1.49,6.71,.085,.234,-.048,-.187),.105)
            f=smin(f,connection(x,y,d,-3.543,1.68,5.23,-3.23,-1.67,5.70,.066,.073,.072,-.037),.09)
        if 10.77<d<12.2:
            f=smin(f,connection(x,y,d,-3.186,.735,11.38,-3.211,-.735,11.73,.059,.068,-.04,.018),.071)
    return finish_root(x,y,d,f,True,cast)
def lumen(x,y,z,stage,cast=True):
    d=-z
    field=chamber(x,y,z) if d<2.99 else np.full_like(x,7.)
    if d>.32:
        m=mesial(x,y,d,cast,stage!=1)
        if stage in [3,4]:
            m=np.minimum(m,distal(x,y,d,stage,cast))
        m=smax(m,.62-d,.13)
        field=smin(field,m,.12+.59*smooth(3.41,1.29,d))
    return naturalize(field,x,y,z)
def generate(stage,step=.046,final=False):
    a0=[-4.92,-3.88,-14.5]
    xx,yy,zz=[np.arange(a,b,step) for a,b in zip(a0,[6.27,3.37,4.24])]
    x,y=np.meshgrid(xx,yy);F=np.empty((len(zz),len(yy),len(xx)),'f')
    for i,z in enumerate(zz):
        F[i]=lumen(x,y,float(z),stage)
    v,f=nets(F,step,a0)
    v*=np.array([1.0061,.9953,1.00145],dtype='f')
    v[v[:,2]>0,2]*=.987
    title=['','近中双管','近中根  2-1-2   ·   峡部与交通支','远中根  1-2-1   ·   三个根尖孔','对照  ·  远中根  2-1'][stage]
    display(v,f,'46  •  0'+str(stage+1)+'   '+title)
    if final:finalize(v,f,stage,step)
if __name__=='__main__' and sys.argv[1]=='mesial':generate(2)
# A broad, fluted distal trunk in III, separate orifices in II.
COMMON=[
 (.26,1.52,-.23,.89,1.36,-.17),(1.54,1.99,-.223,.558,1.04,-.11),
 (2.31,2.24,-.17,.471,.887,-.17),(3.24,2.47,-.172,.391,.747,-.12),
 (3.98,2.59,-.116,.347,.675,-.201),(4.47,2.705,-.082,.302,.813,-.27)]
DB=[(1,1.78,1.12,.526,.634,.2),(1.77,2.27,1.26,.396,.528,.111),
 (2.96,2.76,1.425,.312,.438,-.07),(4.23,3.015,1.243,.265,.401,-.19)]
DL=[(1,1.46,-1.47,.58,.735,-.26),(1.71,1.83,-1.51,.382,.572,-.307),
 (2.93,2.124,-1.585,.286,.406,-.171),(4.22,2.51,-1.52,.244,.431,-.12)]
D_JOIN=[(9.86,4.234,.169,.227,.39,.098),(10.69,4.48,.265,.204,.299,.11),
 (11.54,4.792,.335,.177,.299,.04),(12.47,5.095,.217,.151,.208,.26),
 (13.39,5.535,.12,.19,.272,.2)]
DB_T=[(5.55,3.25,.871,.251,.384,-.024),(6.68,3.61,1.116,.239,.32,-.115),
 (7.42,3.92,1.03,.22,.295,-.214),(8.64,4.17,.819,.201,.30,.03),
 (9.31,4.17,.497,.176,.32,.151),*D_JOIN]
DL_T=[(5.55,2.91,-1.167,.203,.326,-.19),(6.4,3.07,-1.27,.196,.266,-.077),
 (7.41,3.26,-1.184,.19,.309,.062),(8.34,3.571,-.875,.155,.31,.069),
 (9.30,4.105,-.18,.16,.297,.12),*D_JOIN]
D_PATHS={3:([*COMMON[:-1],(4.44,2.867,.252,.237,.45,-.28),*DB_T],
            [*COMMON[:-1],(4.44,2.6,-.49,.222,.412,-.19),*DL_T]),4:(DB+DB_T,DL+DL_T)}
def distal(x,y,d,stage,cast):
    db,dl=D_PATHS[stage]
    f=section(x,y,d,db)
    if d<10.69 and (stage==4 or d>3.18):
        other=section(x,y,d,dl)
        f=smin(f,other,.078*(1 if stage==4 else smooth(3.21,4.19,d))+.00001)
    if 2.0<d<4.46 and stage==3:
        cx,cy,a,b,t=path_at(d,COMMON)
        f+=.086*g((y-cy+.217)/.23)*smooth(2.,2.85,d)*smooth(4.46,3.7,d)*smooth(cx+.048,cx+.32,x)
    if 5.85<d<9.3:
        cx,cy,a,b,t=path_at(d,dl)
        ext=.384+.133*np.cos(4.8*d)+.053*np.cos(9.7*d)
        fin=ellipse(x+.038*np.sin(y*5+d*3),y,cx+.07,cy+b*.68+.41*ext,.084,.093+.55*ext,-.195)
        f=smin(f,smax(fin,max(6.11-d,d-8.99),.162),.113)
    return finish_root(x,y,d,to_port(x,y,d,f,2),False,cast)
if __name__=='__main__' and sys.argv[1]=='distal':generate(3)
def audit(v,f):
    p=np.arange(len(v),dtype='i');a=f.ravel();b=np.roll(f,-1,1).ravel()
    while True:
        s,t=p[a],p[b];idx=s!=t
        if not idx.any():break
        np.minimum.at(p,np.maximum(s[idx],t[idx]),np.minimum(s[idx],t[idx]))
        while not np.array_equal(p,p[p]):p=p[p]
    ids,cnt=np.unique(p,return_counts=True)
    print('components',cnt,flush=True)
    if len(cnt)>1:
        mask=p==ids[cnt.argmax()]
        print('stray',v[~mask].min(0),v[~mask].max(0))
        assert np.mean(mask)>.999
        v=v[mask];f=(np.cumsum(mask)-1)[f[mask[f[:,0]]]].astype('i')
    a=f.ravel().astype('int64');b=np.roll(f,-1,1).ravel().astype('int64')
    assert np.array_equal(np.sort(a*len(v)+b),np.sort(b*len(v)+a))
    assert len(np.unique(a*len(v)+b))==len(a)
    A,B,C,E=v[f].astype('d').transpose(1,0,2)
    vol=np.sum(A*(np.cross(B,C)+np.cross(C,E)))/6
    print('Euler',len(v)-len(f),'vol',vol,'number vertices',len(v),flush=True)
    assert vol>0
    return v,f
def finalize(v,f,stage,step):
    v,f=audit(v,f)
    n=directions(v,f);occ=ambient(v,f,n,step*1.65)
    factor=smooth(-3,2,v[:,2])
    rgb=np.array([249,36,47])-occ[:,None]*[65,31,34]+factor[:,None]*[1,8,2]
    np.savez(D/f'pulp{stage}.npz',v=v,f=f,n=n,rgb=np.clip(np.rint(rgb),0,255).astype('B'),stage='46 • 髓腔',occ=occ,enamel=factor,stain=np.zeros_like(occ))
if __name__=='__main__' and sys.argv[1]=='casts':
    for i in [4,3]:generate(i,.035,True)
