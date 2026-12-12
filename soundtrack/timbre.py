from pathlib import Path
import sys,os,math
os.chdir(Path(__file__).parent)
sys.path.insert(0,'lib')
import numpy as np
from scipy import signal
from scipy.io import wavfile
sr=48000
N=sr*60
rng=np.random.default_rng(20261212)
R=rng.uniform
pi=np.pi
def smooth(x):
 x=np.clip(x,0,1)
 return x*x*(3-2*x)
def freq(n):return 440*2**((n-69)/12)
def note(s):
 if not isinstance(s,str):return s
 return 12+12*int(s[-1])+dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[s[0]]+s.count('#')-s.count('b')
def filt(x,fc,mode='lowpass',order=2):
 return signal.sosfilt(signal.butter(order,fc,mode,fs=sr,output='sos'),x,axis=0).astype('float32')
def noise(n,f1,f2):
 a=filt(rng.standard_normal(n,dtype='float32'),[f1,f2],'bandpass')
 return a/max(.0001,a.std())
def clock(length):return np.arange(int(length*sr),dtype=np.float32)/sr
names=['piano','voice','glass','strings','root','pulse','air']
buses={k:np.zeros((N,2),dtype=np.float32) for k in names}
def place(part,start,a,level,pan=0):
 i=round(start*sr);s=max(0,-i);e=min(len(a),N-i)
 if e<=s:return
 amp=np.array([math.cos((1+pan)*pi/4),math.sin((1+pan)*pi/4)],dtype='float32')*level
 buses[part][s+i:e+i]+=a[s:e,None]*amp
def decay(t,hold,tau):return np.exp(-np.maximum(t-hold,0)/tau)*smooth((t[-1]-t)/.065)
def struck(start,key,hold,level,pan,lead=False):
 n=note(key);f=freq(n)
 f*=2**((.65*(n-60)/12+R(-.68,.68))/1200)
 t=clock(hold+1.35);x=2*pi*f*t
 # Piano string stiffness, beating unisons, two-stage felt damping.
 B=.000125+.00014*((n-52)/22)**2
 bright=R(.88,1.08)*(.75+.46*level)
 rt=np.clip(1.48*pow(2,(57-n)/33),.52,2.1)*R(.89,1.12)
 partials=[1,.52,.275,.173,.068,.058,.035,.012,.022,.015,.008,.004,.005,.003]
 out=np.zeros_like(t)
 tail=np.zeros_like(t)
 for k,mag in enumerate(partials,1):
  if k*f>11000:break
  mag*=bright**min(k-1,4)*R(.82,1.1)
  a=mag*np.exp(-t/rt*(1+.36*(k-1)**1.27))
  z=x*(k*np.sqrt((1+B*k*k)/(1+B)))+R(-.63,.63)
  if k<=4:
   z+=.032*np.sin(2*pi*t*R(1.5,2.2))
   wave=.57*np.sin(z)+.25*np.sin(z+2*pi*t*f*k*0.0014+.08)+.18*np.sin(z-2*pi*t*f*k*.00104-.12)
   tail+=mag*.18*np.sin(z-2*pi*t*f*k*.0008+.27)*np.exp(-t/(rt*1.8)*(.9+.52*k))
  else:wave=np.sin(z)
  out+=a*wave
 out=(out+tail)*(1-np.exp(-t/.0037))*decay(t,hold,.144)
 m=clock(.13)
 # Low wooden action and a brush of felt on the strings.
 out[:len(m)]+=(noise(len(m),370,3900)*.042*np.exp(-m/.013)+noise(len(m),80,515)*.048*np.exp(-m/.024))*smooth(m/.002)
 out*=1+.012*np.sin(2*pi*t*4.7+R(0,6.2))
 place('voice' if lead else 'piano',start,out,level,pan)
def drop(start,key,hold,level,pan):
 # Rounded vibrating tine doubled with a quiet, inharmonic glass resonator.
 n=note(key);f=freq(n)*R(.9998,1.0003)
 t=clock(hold+1.8);x=2*pi*f*t;z=x+.015*np.sin(2*pi*t*4.3)
 body=np.sin(z+.44*np.exp(-t/.081)*np.sin(x*2.002))
 body=.77*body+.23*np.sin(z*1.0021)
 out=body*np.exp(-t/.68)
 for ratio,mag,tau in [(2.003,.14,.29),(3.007,.064,.24),(4.13,.052,.11),(5.31,.02,.08)]:
  out+=mag*np.sin(x*ratio)*np.exp(-t/tau)
 out*=smooth(t/.009)*decay(t,hold,.37)
 place('glass',start,out,level,pan)
def velvet(start,key,hold,level,pan):
 n=note(key);f=freq(n);t=clock(hold+1.8)
 # Independent bow envelopes and pitch wander for the two sides.
 for side in (-1,1):
  pitch=f*(1+side*.00155+R(-.00055,.00055))
  phases=2*pi*pitch*t + .21*np.sin(2*pi*R(.25,.55)*t+R(0,6.28))+.028*np.sin(2*pi*t*R(3.9,5.3))
  slow=np.sin(2*pi*R(.12,.34)*t+R(0,6.28))
  a=np.zeros_like(t)
  for k,mag in enumerate([1,.39,.18,.082,.046,.023,.013,.008],1):
   a+=mag*np.sin(phases*k+R(0,6.28))*(1+.14*slow+.088*np.cos(2*pi*t*R(.39,1)+R(0,6.28)))
  a+=.025*noise(len(t),f,f*4.3)
  a*=smooth(t/R(.52,1.18))*smooth((hold+1.6-t)/1.94)
  place('strings',start,a,level*.66,pan+side*.43)
def low(start,key,hold,level):
 f=freq(note(key));t=clock(hold+1.14);z=2*pi*t*f+.032*np.sin(t*7)
 a=np.sin(z)+.37*np.sin(z*2+.09)+.17*np.sin(z*3-.4)+.065*np.sin(z*4-.12)
 a+=np.exp(-t/.16)*(.20*np.sin(z*3)+.064*np.sin(z*6))
 a=(.7*np.exp(-t/1.94)+.3)*np.tanh(1.14*a)*smooth(t/.06)*decay(t,hold,.27)
 place('root',start,a,level,0)
def muted(start,key,level,pan,short=.21):
 f=freq(note(key));t=clock(1.1);z=2*pi*f*t
 a=np.sin(z+.18*np.exp(-t/.045)*np.sin(2*z))+.33*np.sin(z*2)*np.exp(-t/.125)+.18*np.sin(z*3.012)*np.exp(-t/.064)
 a+=.065*noise(len(t),930,4650)*np.exp(-t/.013)
 a*=smooth(t/.0045)*np.exp(-t/short)*smooth((t[-1]-t)/.075)
 place('pulse',start,a,level,pan)
def bloom(at,key,dur,level,pan):
 t=clock(dur+.28);f=freq(note(key));z=2*pi*t*f
 a=.63*np.sin(z)+.31*np.sin(z*.997)+.14*np.sin(z*2.002)+.06*noise(len(t),500,4000)
 a*=np.exp(np.minimum(t-dur,0)*3.9/dur)*smooth(t/(dur*.65))*np.exp(-np.maximum(t-dur,0)/.055)*smooth((t[-1]-t)/.05)
 place('air',at-dur,a,level,pan)
def space(track):
 # Sparse asymmetric early reflections and a band-limited stereo hall tail.
 out=np.zeros_like(track);t=clock(3.1)
 for side in range(2):
  ir=np.zeros_like(t)
  for lowHz,highHz,tau,w in [(148,750,.54,1),(690,2600,.433,.89),(2510,7200,.293,.48)]:
   y=noise(len(t),lowHz,highHz)*np.exp(-t/tau)*smooth((t-.026)/.087)
   ir+=y*(w/(np.linalg.norm(y)+1e-8))
  ir*=.42
  for delay,g in [(17,.20),(27,.16),(43,-.11),(54,.09),(76,.06),(101,-.053)]:
   ir[int((delay+R(-3.3,3.3))*sr/1000)]+=g
  # Center energy is stable on mono speakers.
  src=track[:,side]*.73+track[:,1-side]*.27
  out[:,side]=signal.oaconvolve(src,ir)[:N]
 return filt(filt(out,7300),145,'highpass')
def mix():
 gains={'voice':1.,'piano':.84,'glass':.87,'strings':.95,'root':.95,'pulse':.93,'air':.9}
 send={'voice':.29,'piano':.235,'glass':.41,'strings':.28,'root':.025,'pulse':.12,'air':.47}
 dry=np.zeros((N,2),dtype=np.float32);room=dry.copy()
 for k,a in buses.items():
  a*=gains[k]
  print(k,round(10*np.log10(1e-13+np.mean(a*a)),1),flush=True)
  dry+=a;room+=a*send[k]
 # A few filtered echoes live in the space between phrases.
 stem=filt(filt(buses['glass']*.9+buses['voice']*.4,3400),400,'highpass')
 for delay,g in [(.398,.116),(.82,.063)]:
  i=round(delay*sr)
  dry[i:]+=stem[:-i,::-1]*g
  room[i:]+=stem[:-i,::-1]*g*.65
 out=filt(dry+space(room),37,'highpass')
 t=clock(60)
 out*= (smooth(t/.044)*smooth((60-t)/1.03))[:,None]
 out=np.tanh(out*.67)
 wavfile.write('rough.wav',sr,(out*.94).astype('float32'))

