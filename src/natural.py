from mesh import *
# Deterministic band-limited variations, all reached in object space.
sin=np.sin;cos=np.cos
def field(x,y,z,seed):
    # Independent random knots and a rotated basis for each band. No repeating tiles.
    rng=np.random.default_rng(seed)
    q=np.linalg.qr(rng.normal(size=(3,3)))[0]
    def axis(k):
        a=q[k,0]*x+q[k,1]*y+q[k,2]*z
        u=np.floor(a).astype('i');f=a-u
        return u-u.min(),f*f*f*(10+f*(-15+6*f))
    i,a=axis(0);j,b=axis(1);k,c=axis(2)
    lattice=rng.standard_normal((i.max()+2,j.max()+2,k.max()+2)).astype('f')
    def pair(y,z):
        return blend(lattice[i,y,z],lattice[i+1,y,z],a)
    return blend(blend(pair(j,k),pair(j+1,k),b),blend(pair(j,k+1),pair(j+1,k+1),b),c)
def cloudy(x,y,z):
    return .57*field(x*1.12,y*1.12,z*1.12,4631)+.26*field(x*2.35,y*2.35,z*2.35,4651)+.12*field(x*4.7,y*4.7,z*4.7,4693)
def worn(x,y,h):
    from relief import stroke
    # convex secondary crests, alternating with shallow spillways
    lines=[
    [(-3.97,.8,0),(-3.41,1.3,.43),(-3.04,1.75,0)],
    [(-2.66,1.9,0),(-2.13,1.34,.87),(-1.99,.65,.59),(-1.68,.17,0)],
    [(-2.64,-3.53,0),(-3.02,-2.62,.75),(-3.48,-2.12,0)],
    [(-2.03,-3.4,0),(-1.77,-2.95,.77),(-1.71,-2.22,.57),(-1.52,-1.62,0)],
    [(-.72,-3.57,0),(-.61,-2.98,.49),(-.2,-2.49,0)],
    [(.43,-3.43,0),(.66,-2.83,.56),(1.2,-2.06,0)],
    [(2.1,-3.43,0),(2.47,-2.79,.93),(2.93,-2.39,.52),(3.36,-2.17,0)],
    [(.59,1.77,0),(.33,1.13,.53),(.47,.21,0)],
    [(1.31,1.95,0),(1.71,1.46,.87),(1.92,.93,.53),(1.88,.18,0)],
    [(3.01,.54,0),(3.33,1.17,.54),(3.72,1.16,0)]]
    for path in lines:
        d,w=stroke(x,y,path)
        h+=w*(.145*g(d/.274)+.025*g(d/.42))
    from detail import ridges
    for path in ridges:
        d,w=stroke(x,y,path)
        h+=.137*w*(g(d/.43)-.88*g((d-.84)/.45))
    # shallow planar wear on the load-bearing cusps
    for a,b,hi,u,v,s in [(-2.85,1.79,7.035,-.106,.102,.99),(.94,1.84,6.875,.043,.081,.87),(3.78,.65,6.491,.028,.06,.65)]:
        r=((x-a)/s)**2+((y-b)/s)**2
        plane=hi+u*(x-a)+v*(y-b)
        h=blend(h,smin(h,plane,.046),smooth(1,.33,r))
    h+=.015*cloudy(x,y,h)
    for a,b,w,q in [(-2.89,1.66,.196,.023),(-1.66,1.04,.129,.026),(2.31,-1.02,.094,.035),(1.34,1.58,.119,.021),(-3.77,-.17,.101,.03),(-.73,-1.51,.125,.027),(3.25,.04,.119,.028),(-.44,2.88,.17,.025),(-3.52,-2.92,.13,.021)]:
        h-=q*g((x-a)/w)*g((y-b)/(w*.73))
    return h
def texture(v,n):
    x,y,z=v.T
    zc=z-cej(x,y)
    # No embossed stripes or crosshatching. Keep only a slow, shallow undulation.
    enamel=smooth(-.04,.2,zc)
    body=field(x*.91,y*.91,z*.65,4663)
    broad=field(x*1.5,y*1.5,z*.48,4690)
    height=(.005*body+.002*broad)*smooth(6.7,3.8,z)
    return v+height[:,None]*n
def chroma(x,y,z,oc,enamel,stain,wash,base,crown):
    c=cloudy(x,y,z);spots=field(x*5.33,y*5.33,z*5.33,4698)*.53
    base+=((2*c+.86*spots)[:,None]*[.78,.91,1.03])
    # minute local opacity variations and warm translucent valleys
    mask=smooth(3.9,5.32,z)
    ivory=(.54+.46*c)*(.32+.68*mask)
    shelf=(.8+.16*c+.10*spots)*mask*smooth(6.91,5.39,z)
    crown-=shelf[:,None]*[3,12,25]
    crown-=smooth(6.21,7.46,z)[:,None]*[5,3,-4]
    crown+=c[:,None]*[4.4,6.8,10.4]+spots[:,None]*[1.3,1.8,2.2]
    for a,b,wx,wy,l in [(-2.65,1.69,.55,.31,.93),(-1.31,1.91,.37,.11,.73),(.77,1.76,.46,.32,.72),(1.55,1.4,.22,.15,.68),(-2.81,-3.51,.26,.23,.67),(2.07,-3.42,.51,.19,.68),(3.28,.93,.27,.15,.74),(.63,-3.28,.38,.16,.51),(-4.05,-2.21,.17,.26,.58)]:
        fi=l*g((x-a+.048*spots)/wx)*g((y-b+.042*c)/wy)*mask
        crown+=fi[:,None]*[10,12,23]
    crown-=np.minimum(.85,oc*1.35)[:,None]*[6,10,14]
    stain*=.86+.194*sin(3.84*x-2.37*y+1.12*c)+.101*spots
    # Slightly clearer enamel bridge near the crest of the mesiobuccal groove
    stain*=1-.56*g((x+.86)/.38)*g((y-1.99)/.51)
    return base,crown,np.clip(stain,0,.91)
