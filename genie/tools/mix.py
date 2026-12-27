"""Soundtrack: voiceover + synthesised effects + score. usage: python3 tools/mix.py <voiceover.mp3> public/audio/mix.wav"""
import numpy as np,subprocess,sys
from scipy.signal import butter,sosfilt,fftconvolve; from scipy.io import wavfile
sr=48000; OFF=.6; END=71.6; N=round((OFF+END)*sr); R=np.random.default_rng(5); fx=np.zeros((N,2)); mu=np.zeros((N,2)); sin=np.sin; pi=np.pi; E=np.exp
def T(d): return np.arange(int(d*sr))/sr
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def put(g,x,v=1,pan=0,bus=None):
    b=fx if bus is None else bus; i=int((g+OFF)*sr); x=np.array(x,float)
    if i<0: x=x[-i:]; i=0
    x=x[:max(0,N-i)]; n=min(len(x),240)
    if n>8: x[:24]*=np.linspace(0,1,24); x[-n:]*=np.linspace(1,0,n)
    b[i:i+len(x),0]+=x*v*(1-max(0,pan)); b[i:i+len(x),1]+=x*v*(1+min(0,pan))
def ring(fr,d,dec): t=T(d); return sum(sin(2*pi*f*t)*a*E(-t*dec*(1+.4*i)) for i,(f,a) in enumerate(fr))
def thud(f0,f1,d,dec): t=T(d); return sin(2*pi*(f1*t+(f0-f1)*(1-E(-t*30))/30))*E(-t*dec)
def nz(d,a,b,env): t=T(d); return bp(R.standard_normal(len(t)),a,b)*env(t)
def whoosh(g,d=.28,v=.16,pan=0,a=300,b=2600): put(g,nz(d,a,b,lambda t:sin(pi*t/d)**2),v,pan)
def pop(g,f=600,v=.2,pan=0): t=T(.10); put(g,sin(2*pi*(f*t+f*6*t*t))*E(-t*38),v,pan)
def boing(g,f=300,v=.14): t=T(.45); put(g,sin(2*pi*(f*t+f*.5*t*t)+2.2*sin(t*70)*E(-t*6))*E(-t*7),v)
def ding(g,f=988,v=.1): put(g,ring([(f,.6),(f*2,.25),(f*3,.08)],1.0,6),v)
def boom(g,v=.7): put(g,thud(150,42,.8,6),v); put(g,nz(.5,60,900,lambda t:E(-t*9)),v*.8)
def steps(ts,v=.16,p=0):
    for g in ts: put(g,thud(180,85,.09,38),v,p); put(g,nz(.04,900,4000,lambda t:E(-t*110)),v*.4,p)
def groan(g,d,f=62,v=.3): t=T(d); w=sin(pi*t/d)**.7; x=sin(2*pi*f*t+5*sin(2*pi*.9*t)+3*sin(2*pi*3.7*t)); put(g,bp(np.sign(x)*.4+x,70,1400)*w,v)
def crowd(a,b,v,lo=300,hi=2200): put(a,nz(b-a,lo,hi,lambda t:np.minimum(1,t*5)*np.minimum(1,(b-a-t)*6)*(.6+.25*sin(t*17)*sin(t*7)+.15*sin(t*3.1))),v)
def voice(g,d,f,v,p=0):  # synthetic crowd scream
    t=T(d); fr=f*(1+.25*sin(pi*t/d))+f*.03*sin(t*46); ph=2*pi*np.cumsum(fr)/sr; put(g,bp(sin(ph)+.6*sin(2*ph)+.4*sin(3*ph),600,3600)*sin(pi*t/d)**.5,v,p)
def snore(g,v=.16):       # one 1.6 s breath: rattling in, whistling out
    put(g,nz(.62,110,900,lambda t:sin(pi*t/.62)**1.3*(.35+.65*(sin(2*pi*31*t)>0))),v*2.0); t=T(.6); put(g+.8,sin(2*pi*(900*t-420*t*t))*sin(pi*t/.6)**2,v*.16); put(g+.8,nz(.6,900,4200,lambda t:sin(pi*t/.6)**2),v*.5)
def chirp(g,f=3200,v=.03,p=0): t=T(.09); [put(g+i*.13,sin(2*pi*(f*t+5200*t*t*(1 if i%2 else -1)))*sin(pi*t/.09),v,p) for i in range(3)]
def pluck(g,f,v,d=.5,k=9): t=T(d); put(g,(sin(2*pi*f*t)+.35*sin(4*pi*f*t)+.12*sin(6*pi*f*t))*E(-t*k),v,R.uniform(-.3,.3),mu)
def oud(g,f,v): t=T(.7); put(g,sum(sin(2*pi*f*n*t+.5*n)/n**1.1*E(-t*(4+n*1.6)) for n in range(1,9)),v,R.uniform(-.25,.25),mu)
def pad(a,b,fs,v): d=b-a; put(a,sum(sin(2*pi*f*T(d)+i)+.4*sin(4*pi*f*T(d)*1.003) for i,f in enumerate(fs))*np.minimum(1,T(d)*2.5)*np.minimum(1,(d-T(d))*2.5),v,0,mu)
def bass(g,f,v=.12,d=.4): t=T(d); put(g,(sin(2*pi*f*t)+.3*sin(4*pi*f*t))*E(-t*6),v,0,mu)
def tick(g,v=.02): put(g,nz(.04,5000,11000,lambda t:E(-t*110)),v,.2,mu)
m=lambda n:440*2**((n-69)/12)
# ---------- bridge
crowd(-.6,4.05,.20); [voice(R.uniform(-.4,3.6),.4,R.uniform(330,640),.016,R.uniform(-.8,.8)) for _ in range(16)]
[put(R.uniform(-.5,3.9),nz(.05,900,4500,lambda t:E(-t*60)),.10,R.uniform(-.8,.8)) for _ in range(60)]
pop(-.05,520); whoosh(2.42,.24,.16); put(2.62,thud(240,75,.25,14),.4); groan(1.5,2.5,55,.24); put(3.5,ring([(143,.5),(377,.3),(612,.2)],.7,3),.10)
t=T(.7); put(4.2,(sin(2*pi*(150*t)+9*sin(2*pi*19*t)*E(-t*5))+.5*sin(2*pi*303*t+6*sin(2*pi*23*t)*E(-t*5)))*E(-t*5),.34); put(4.2,nz(.25,700,6000,lambda t:E(-t*18)),.4); whoosh(4.26,.3,.26,.4)
whoosh(4.5,.45,.26,.2,200,1800); boing(4.62,170,.08); [ding(5.68+i*.1,784+i*130,.05) for i in range(3)]; [put(5.97+i*.16,thud(500,180,.12,24),.16) for i in range(2)]; ding(6.42,1568,.08)
put(6.98,nz(2.8,60,260,lambda t:np.minimum(1,t*3)*np.minimum(1,(2.8-t)*3)),.30); put(8.45,nz(.7,300,1400,lambda t:sin(pi*t/.7)**2),.07)
# shadow puppet
put(9.72,nz(.12,900,5000,lambda t:E(-t*40)),.2)
for g in np.arange(9.75,13.7,pi/5.2): put(g,thud(420,220,.06,45),.16); put(g,nz(.03,1500,5000,lambda t:E(-t*140)),.10)
pop(13.0,430,.16)
# Barq fumes
[put(13.8+i*.714,nz(.5,900,5200,lambda t:sin(pi*t/.5)**2),.07,-.4 if i%2 else .4) for i in range(4)]; pop(14.55,300,.14)
for i in range(17): put(14.95+i*.095,nz(.02,2000,7000,lambda t:E(-t*190)),.12)
ding(16.57,392,.12); crowd(16.95,18.92,.10); [voice(R.uniform(17,18.6),.4,R.uniform(420,760),.013,R.uniform(-.8,.8)) for _ in range(9)]
boom(18.95,.62); crowd(18.95,19.6,.42,500,3400); [voice(18.95+R.uniform(0,.1),.55,f,.035,R.uniform(-.8,.8)) for f in(420,510,620,700,830)]; groan(18.95,.66,70,.4)
# ---------- garden
[chirp(g,f,.03,p) for g,f,p in((19.8,3300,-.6),(20.5,3800,.5),(21.6,3100,-.3),(23.0,3600,.6),(27.6,3300,-.5),(30.2,3700,.5))]
put(19.62,nz(11,1800,6000,lambda t:.5+.3*sin(t*1.1)),.010); pop(19.76,640,.14)
steps(21.07+np.arange(0,6)*.394,.09,-.3); whoosh(21.45,.3,.07,.4); ding(24.44,1047,.09); pop(24.42,520,.12)
[(put(25.83+i*.27,thud(330,120,.1,26),.42),put(25.83+i*.27,nz(.05,900,5000,lambda t:E(-t*70)),.22)) for i in range(3)]
for i in range(20): put(26.97+i*.122,nz(.02,2300,7500,lambda t:E(-t*200)),.13,(-1)**i*.3)
for i in range(11): voice(27.05+i*.21,.13,300+90*sin(i*2.1),.030,.35)
whoosh(29.42,.5,.09); [snore(g,.14+.05*(i>0)) for i,g in enumerate((29.75,31.1,32.7,34.1))]; put(31.55,thud(700,500,.1,30),.13); put(31.55,ring([(1330,.4),(2110,.2)],.5,9),.06); put(32.28,nz(.35,800,3200,lambda t:sin(pi*t/.35)**2),.07)
[snore(g,.075) for g in(35.0,36.6)]; whoosh(35.95,.2,.09); whoosh(38.2,.22,.06); [put(42.85+i*.5,ring([(2093+i*300,.4),(3136,.3),(4186,.15)],.9,5),.05) for i in range(3)]
whoosh(45.85,.2,.08); [put(47.55+i*.314,nz(.2,1200,5000,lambda t:sin(pi*t/.2)**2),.07,(-1)**i*.3) for i in range(6)]
put(49.75,ring([(98,.7),(147,.4),(207,.25)],1.8,1.6),.22); put(49.7,nz(1.7,70,300,lambda t:np.minimum(1,t)*np.minimum(1,(1.7-t)*4)),.25)
ding(51.62,1319,.10); ding(51.74,1760,.10); put(51.62,nz(.05,3000,9000,lambda t:E(-t*60)),.15)
# ---------- home
steps([53.10,53.46,53.83],.15); snore(53.1,.06); whoosh(54.15,.25,.12); pop(54.22,560,.12); pop(55.27,430,.14); put(55.98,nz(.2,900,5200,lambda t:E(-t*14)),.16); pop(56.99,700,.18); [put(57.2+i*.26,(lambda t:sin(2*pi*(1500*t-2600*t*t))*E(-t*34))(T(.14)),.08) for i in range(6)]
snore(58.0,.06); put(59.02,nz(.42,900,5200,lambda t:sin(pi*t/.42)*(.6+.4*sin(t*60))),.22)
t=T(.62); put(59.66,(sin(2*pi*(90*t+190*t*t)))*(t/.62)**1.5*(.6+.4*sin(t*90)),.34); put(59.66,nz(.6,300,5000,lambda t:(t/.6)**2.2),.34); [put(59.72+i*.055,ring([(900+40*i,.4),(1700,.2)],.12,30),.07) for i in range(9)]
boom(60.25,1.0); put(60.25,nz(1.1,50,2800,lambda t:E(-t*4)),.55); put(60.3,thud(90,30,1.2,3),.55); whoosh(60.72,.5,.2,0,200,1800)
for g,v in((60.92,.34),(62.6,.3),(63.94,.34),(64.75,.3)): put(g,thud(95,36,.7,5),v)
whoosh(63.88,.2,.14); whoosh(66.62,.22,.10); put(67.2,thud(150,120,.1,20),.0); whoosh(67.28,.25,.08); whoosh(67.86,.2,.14); pop(68.2,480,.18); boing(68.3,260,.05)
t=T(1.0); put(69.35,0*t,0); put(70.62,bp(sum(np.sign(sin(2*pi*np.cumsum(f*(1-.10*t))/sr)) for f in(233,)),150,1500)*sin(pi*t)**.4,.05)
[chirp(g,3400,.02,.5) for g in(70.75,71.15)]
# ---------- score
bt=60/112
g=-.55; i=0
while g<3.95:                                          # driving tension on the bridge
    bass(g,m(38 if (i//8)%2==0 else 36),.13); tick(g+bt/4,.02); oud(g,m([62,65,69,65,63,67,70,67][i%8]),.030); g+=bt/2; i+=1
pad(4.55,9.7,[m(38),m(50),m(57),m(62)],.022); [pluck(5.7+i*.42,m([74,77,81,77,74,72,69,70,69][i]),.035,.8,5) for i in range(9)]
g=9.75; i=0                                              # hijaz oud tune for the puppets
ml=[62,63,66,67,69,67,66,63,62,66,69,70,69,67,66,63]
while g<13.7: oud(g,m(ml[i%16]),.085); (i%4==0) and bass(g,m(38),.15); (i%2==1) and tick(g,.03); g+=.25; i+=1
g=13.8; i=0
while g<16.6: bass(g,m([38,38,39,38][i%4]),.15,.35); put(g,thud(75,45,.2,14),.22); g+=.42; i+=1
pad(13.8,16.7,[m(26+12),m(45),m(51)],.030)
g=19.75; i=0; ch=[(48,[60,64,67]),(45,[60,64,69]),(41,[60,65,69]),(43,[59,62,67])]; b2=60/104
while g<49.3:                                          # sunny garden tune, thin under dialogue
    c,n=ch[(i//8)%4]; q=.75 if (35<g<49.3) else 1
    if i%4==0: bass(g,m(c),.10*q)
    if i%8 in(2,3,6): [pluck(g,m(x),.022*q) for x in n]
    if i%8 in(0,3,5): pluck(g,m(n[(i*2)%3]+12),.036*q,.4,10)
    if i%2: tick(g,.011*q)
    g+=b2/2; i+=1
g=51.55; i=0
while g<58.9:
    c,n=ch[(i//8)%4]
    if i%4==0: bass(g,m(c),.10)
    if i%8 in(2,3,6): [pluck(g,m(x),.022) for x in n]
    if i%8 in(0,3,5): pluck(g,m(n[(i*2)%3]+12),.036,.4,10)
    if i%2: tick(g,.012)
    g+=b2/2; i+=1
g=60.35; i=0; br=lambda g,f,v,d=.5:put(g,bp(sum(np.sign(sin(2*pi*f*k*T(d)+k)) for k in(1,1.005,.5)),90,1700)*np.minimum(1,T(d)*30)*E(-T(d)*3.2),v,0,mu)
while g<66.4:                                          # genie fanfare
    bass(g,m([38,38,45,38,39,39,46,39][i%8]),.17,.3); tick(g+.13,.026); (i%4==0) and [br(g,m(x),.030) for x in((50,57,62) if (i//4)%2==0 else (51,58,63))]; (i%2==1) and oud(g,m([74,75,78,79][(i//2)%4]),.05); g+=60/132/2*1.0; i+=1
[pluck(68.1+i*.16,m([69,66,63,62][i]),.05,.5,8) for i in range(4)]
# ---------- voice, room, duck, master
raw=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-t',str(END-.35),'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout; v=np.frombuffer(raw,np.float32).astype(float); v=v[:int((END-.35)*sr)]; vo=np.zeros(N); i=int(OFF*sr); vo[i:i+len(v)]=v[:N-i]
k=np.zeros(int(.35*sr)); q=R.standard_normal(len(k))*E(-np.arange(len(k))/sr*13); wet=np.stack([fftconvolve(fx[:,c],np.roll(q,c*431))[:N] for c in(0,1)],1); fx+=wet*.012
env=np.sqrt(np.convolve(vo**2,np.ones(2400)/2400,'same')); a=np.clip(env/(.25*np.percentile(env[env>1e-3],80)),0,1); w=4800; a=np.convolve(a,np.ones(w)/w,'same')
rms=np.sqrt(np.mean(vo[np.abs(vo)>.01]**2)); vo*=.17/rms
mix=vo[:,None]+fx*(.95-.42*a)[:,None]+mu*(1.25-.62*a)[:,None]
mix[-int(.12*sr):]*=np.linspace(1,0,int(.12*sr))[:,None]
wavfile.write(sys.argv[2]+'.raw.wav',sr,(np.tanh(mix*1.0)*32767*.9).astype(np.int16))
af='loudnorm=I=-14.6:TP=-1.8:LRA=11'
subprocess.run(['ffmpeg','-y','-v','error','-i',sys.argv[2]+'.raw.wav','-af',af+',aresample=48000','-c:a','pcm_s16le',sys.argv[2]],check=True)
import os; os.remove(sys.argv[2]+'.raw.wav')
x=wavfile.read(sys.argv[2])[1]/32768; print('dur',len(x)/sr,'vo rms vs fx/mu',.17,np.sqrt((fx**2).mean()),np.sqrt((mu**2).mean()))
