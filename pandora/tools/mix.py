"""Soundtrack: voice-over + synthesised effects + original score. usage: python3 tools/mix.py <voiceover.mp3> audio/mix.wav [stem dir]"""
import numpy as np,subprocess,sys,os
from scipy.signal import butter,sosfilt,oaconvolve,lfilter; from scipy.io import wavfile
sr=48000; OFF=.4; END=980.0; CUT=978.0; N=round((OFF+END)*sr); R=np.random.default_rng(5); fx=np.zeros((N,2),np.float32); mu=np.zeros((N,2),np.float32); sin=np.sin; pi=np.pi; E=np.exp
def T(d): return np.arange(int(d*sr))/sr
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def put(g,x,v=1,pan=0,bus=None):
    b=fx if bus is None else bus; i=int((g+OFF)*sr); x=np.array(x,float)
    if i<0: x=x[-i:]; i=0
    x=x[:max(0,N-i)]; n=min(len(x),240)
    if n>8: x[:24]*=np.linspace(0,1,24); x[-n:]*=np.linspace(1,0,n)
    b[i:i+len(x),0]+=x*v*(1-max(0,pan)); b[i:i+len(x),1]+=x*v*(1+min(0,pan))
m=lambda n:440*2**((n-69)/12)
def ring(fr,d,dec): t=T(d); return sum(sin(2*pi*f*t)*a*E(-t*dec*(1+.4*i)) for i,(f,a) in enumerate(fr))
def thud(f0,f1,d,dec): t=T(d); return sin(2*pi*(f1*t+(f0-f1)*(1-E(-t*30))/30))*E(-t*dec)
def nz(d,a,b,env): t=T(d); return bp(R.standard_normal(len(t)),a,b)*env(t)
def saw(f,t,n=14): return sum(sin(2*pi*f*k*t+k*.7)/k for k in range(1,n))
# ---------- effects
def whoosh(g,d=.28,v=.16,pan=0,a=300,b=2600): put(g,nz(d,a,b,lambda t:sin(pi*t/d)**2),v,pan)
def pop(g,f=600,v=.17,pan=0): t=T(.10); put(g,sin(2*pi*(f*t+f*6*t*t))*E(-t*38),v,pan)
def boing(g,f=260,v=.12): t=T(.5); put(g,sin(2*pi*(f*t+f*.5*t*t)+2.4*sin(t*66)*E(-t*5))*E(-t*6.5),v)
def boom(g,v=.55): put(g,thud(150,40,.9,5),v); put(g,nz(.5,60,900,lambda t:E(-t*9)),v*.7)
def slam(g,v=.4): put(g,thud(210,70,.3,14),v); put(g,nz(.12,200,3500,lambda t:E(-t*45)),v*.9)
def stampfx(g,v=.34): put(g,thud(190,85,.16,24),v); put(g,nz(.06,600,5000,lambda t:E(-t*70)),v*.6); whoosh(g-.12,.13,.10,0,900,5000)
def ding(g,f=988,v=.08,d=1.2): put(g,ring([(f,.6),(f*2,.25),(f*3.01,.1)],d,5),v)
def bell(g,f,v=.12): put(g,ring([(f,.6),(f*2.76,.28),(f*5.4,.12),(f*2,.2)],1.8,3),v)
def thunder(g,v=.4): put(g,nz(2.2,40,420,lambda t:(E(-t*2)*(1+.6*sin(t*23)*sin(t*9)))),v); put(g,nz(.22,900,7000,lambda t:E(-t*22)),v*.45)
def roar(g,d,v=.3,f=58): t=T(d); w=sin(pi*np.minimum(1,t/d))**.45; x=saw(1,np.cumsum(f*(1+.18*sin(2*pi*3.1*t)+.05*R.standard_normal(len(t))))/sr,18); put(g,(bp(x,90,700)+.6*bp(x,700,2400)*(.5+.5*sin(2*pi*31*t))+.25*nz(d,300,2500,lambda t:1+0*t))*w,v)
def scream(g,d,f=780,v=.10,vib=9): t=T(d); p=np.cumsum(f*(1+.10*np.minimum(1,t*5)+.035*sin(2*pi*vib*t)))/sr; x=saw(1,p,12); put(g,(bp(x,700,1500)+.7*bp(x,2300,3900))*np.minimum(1,t*30)*np.minimum(1,(d-t)*8),v)
def meow(g,v=.07,d=.45,f=620): t=T(d); f=f*(1+.45*sin(pi*t/d)); x=saw(1,np.cumsum(f)/sr,10); put(g,bp(x,600,2600)*sin(pi*t/d)**.6,v)
def purr(a,b,v=.05): t=T(b-a); put(a,nz(b-a,70,420,lambda t:(.5+.5*np.sign(sin(2*pi*24*t)))*(.55+.45*sin(2*pi*.8*t))),v)
def lick(g,v=.08): put(g,nz(.16,700,3200,lambda t:sin(pi*t/.16)*(.6+.4*sin(t*190))),v)
def flap(g,v=.07,p=0): put(g,nz(.075,250,2200,lambda t:sin(pi*t/.075)**2),v,p)
def step(g,v=.12,p=0): put(g,thud(140,75,.08,40),v,p); put(g,nz(.05,900,3800,lambda t:E(-t*80)),v*.35,p)
def tickt(g,v=.12,f=2100): put(g,ring([(f,.7),(f*1.51,.3)],.06,70),v)
def drip(g,v=.08): t=T(.12); f=700+R.uniform(0,500); put(g,sin(2*pi*(f*t+f*5*t*t))*E(-t*30),v,R.uniform(-.5,.5))
def shim(g,d=1.1,v=.04): [put(g+i*d/9,ring([(m(84+k),.4),(m(96+k),.2)],1.0,5),v*.7,(-1)**i*.4) for i,k in enumerate((0,4,7,12,16,12,16,19,24))]
def scrib(a,b,v=.09): put(a,nz(b-a,1800,6500,lambda t:np.abs(sin(t*17))**2*(.6+.4*sin(t*61))),v)
def steam(a,b,v=.12): d=b-a; put(a,nz(d,2500,11000,lambda t:(t/d)**1.4),v)
def swell(a,b,v=.2): d=b-a; put(a,nz(d,80,900,lambda t:(t/d)**2),v)
def rew(a,b,v=.12): t=T(b-a); put(a,saw(1,np.cumsum(500+2600*(t/(b-a))+300*sin(t*90))/sr,6)*(.6+.4*sin(t*140)),v*.5); put(a,nz(b-a,1500,8000,lambda t:1+0*t),v*.5)
def crash(g,v=.2): put(g,nz(1.3,3000,14000,lambda t:E(-t*3.4)),v)
def slide(g,a,b,d,v=.09): t=T(d); f=a*(b/a)**(t/d); put(g,(sin(2*pi*np.cumsum(f)/sr)+.2*sin(4*pi*np.cumsum(f)/sr))*np.minimum(1,t*25)*np.minimum(1,(d-t)*14),v)
def fire(a,b,v=.05):
    put(a,nz(b-a,150,1200,lambda t:.6+.4*sin(t*9)*sin(t*3.7)),v*.6)
    for g in np.arange(a,b,.07):
        if R.random()<.6: put(g,nz(.02,1500,8000,lambda t:E(-t*200)),v*3*R.random(),R.uniform(-.6,.6))
def buzz(g,d=.35,v=.12): t=T(d); put(g,bp(np.sign(sin(2*pi*148*t)),110,900),v)
# ---------- instruments
_k={}
def ks(n,d=1.0,br=.5):
    k=(n,d,br)
    if k not in _k:
        L=int((d+.1)*sr); out=0; Q=np.random.default_rng(n)
        for c in (-4,4):
            f=m(n)*2**(c/1200); P=int(sr/f-.5); x=np.zeros(L); e=Q.uniform(-1,1,P); e=np.convolve(e,np.ones(3)/3,'same'); e-=np.roll(e,max(1,P//7))*.7; x[:P]=e; den=np.zeros(P+2); den[0]=1; g=.996 if n<60 else .992; den[P]=-br*g; den[P+1]=-(1-br)*g
            y=lfilter([1],den,x); r=f*(P+.5)/sr; out=out+np.interp(np.arange(int(d*sr))*r,np.arange(L),y)
        t=T(d); out=out*np.minimum(1,(d-t)*12); _k[k]=out/np.abs(out).max()
    return _k[k]
def bz(g,n,v,d=.8,p=-.2): put(g,ks(n,d),v,p,mu)                       # bouzouki
def bzt(g,n,d,v):
    k=max(2,int(d/.09)); [bz(g+i*.09,n,v*(.6+.4*i/k),.3) for i in range(k)]
def pz(g,n,v=.07,p=.15): t=T(.35); f=m(n); put(g,(sin(2*pi*f*t)+.5*sin(4*pi*f*t)*E(-t*9)+.25*sin(6*pi*f*t)*E(-t*18))*E(-t*13),v,p,mu)
def cel(g,n,v=.04,p=.25): f=m(n); put(g,ring([(f,.7),(f*4,.18),(f*2,.12)],1.4,3.6),v,p,mu)
def ba(g,n,v=.13,d=.38): t=T(d); f=m(n); put(g,(sin(2*pi*f*t)+.35*sin(4*pi*f*t)+.12*sin(6*pi*f*t))*E(-t*5.5)*np.minimum(1,(d-t)*30),v,0,mu)
def kick(g,v=.2): put(g,thud(130,48,.22,16),v,0,mu)
def snap(g,v=.06): put(g,nz(.07,1500,6000,lambda t:E(-t*60)),v,.2,mu)
def hat(g,v=.025): put(g,nz(.05,6000,14000,lambda t:E(-t*80)),v,-.25,mu)
def tamb(g,v=.03): put(g,nz(.1,5200,12000,lambda t:E(-t*32)*(.6+.4*sin(t*210))),v,.35,mu)
def brass(g,ns,d,v=.05): t=T(d); put(g,sum(bp(saw(m(n)*(1+.002*i),t,16),120,900+1400) for i,n in enumerate(ns))*np.minimum(1,t*28)*np.minimum(1,(d-t)*9)*(.75+.25*E(-t*5)),v,0,mu)
def choir(a,b,ns,v=.03,u=2.2): d=b-a; t=T(d); put(a,sum(bp(saw(1,np.cumsum(m(n)*(1+.006*sin(2*pi*5*t+i)+.003*(i%3-1)))/sr,12),500,1250) for i,n in enumerate(ns))*np.minimum(1,t*u)*np.minimum(1,(d-t)*4),v,0,mu)
def low(a,b,ns,v=.05): d=b-a; t=T(d); put(a,sum(bp(saw(m(n),t,10),45,420) for n in ns)*np.minimum(1,t*3)*np.minimum(1,(d-t)*4)*(.8+.2*sin(2*pi*.7*t)),v,0,mu)
def whis(g,notes,v=.04):
    d=sum(x for _,x in notes); t=T(d); f=np.zeros(len(t)); s=0
    for n,x in notes: f[int(s*sr):int((s+x)*sr)]=n; s+=x
    w=int(.05*sr); f=np.convolve(np.pad(f,w,'edge'),np.ones(w)/w,'same')[w:-w]; f[f==0]=60; p=2*pi*np.cumsum(m(f+.25*sin(2*pi*5.6*t)))/sr; put(g,(sin(p)+.06*sin(2*p)+.05*nz(d,1500,4500,lambda t:1+0*t))*np.minimum(1,t*12)*np.minimum(1,(d-t)*5),v,.1,mu)
# ---------- score patterns
def island(a,b,q=1,bpm=118,tr=0,mel=1):
    q*=1.5                   # sunny Greek island bounce: bouzouki over bass and off-beats
    s=60/bpm/2; PH=[[69,71,73,76,73,71,69,68],[69,73,76,78,76,73,71,73],[74,73,71,69,71,73,71,69],[68,71,74,76,74,71,69,None]]; CH=[(45,57,61),(50,57,62),(40,56,59),(45,57,61)]; k=0; g=a
    while g<b-.05:
        i,j=(k//8)%4,k%8; c=CH[i]
        if j in(0,4): ba(g,c[0]+tr-(0 if j==0 else 5),.13*q); kick(g,.10*q)
        if j in(2,3,6,7) and j%2==0: [pz(g,n+tr,.035*q,.3) for n in c[1:]]; snap(g,.035*q)
        if j%2: tamb(g,.016*q)
        if mel and PH[i][j]:
            n=PH[i][j]+tr; bzt(g,n,s*2,.055*q) if j==0 and i%2==0 else bz(g,n,.075*q)
        g+=s;k+=1
def sly(a,b,q=1,bpm=104,tr=0):                    # the cat: tiptoe bass, finger snaps, muted plucks
    s=60/bpm/2; L=[45,None,48,49,50,None,49,48,45,None,52,None,51,50,48,None]; k=0; g=a
    while g<b-.05:
        n=L[k%16]
        if n: ba(g,n+tr,.16*q,.3)
        if k%4==2: snap(g,.07*q)
        if k%2: hat(g,.018*q)
        if k%8 in(3,6): pz(g,69+tr,.035*q); pz(g,72+tr,.03*q)
        g+=s;k+=1
def tense(a,b,q=1,bpm=132,tr=0):
    s=60/bpm/2; k=0; g=a
    while g<b-.05:
        ba(g,(38 if k%8<6 else 39)+tr,.13*q,.18)
        if k%4==0: kick(g,.16*q)
        if k%8 in(3,6): pz(g,62+tr,.05*q); pz(g,65+tr,.04*q)
        g+=s;k+=1
def chase(a,b,q=1,bpm=168,tr=0):
    s=60/bpm/2; L=[62,65,69,68,69,65,62,61,60,63,67,66,67,63,60,58]; k=0; g=a
    while g<b-.04:
        if k%2==0: ba(g,(38 if k%16<8 else 36)+tr,.14*q,.2); kick(g,.13*q)
        else: snap(g,.05*q)
        hat(g,.02*q); bz(g,L[k%16]+tr,.06*q,.35); g+=s;k+=1
def creep(a,b,q=1,tr=0):
    g=a;k=0; L=[74,None,77,76,None,73,None,None]
    low(a,b,[38+tr,44+tr],.035*q)
    while g<b-.1:
        n=L[k%8]
        if n: cel(g,n+tr,.05*q)
        if k%4==0: pz(g,50+tr,.07*q)
        g+=.3;k+=1
stab=lambda g,r,v=.07:(brass(g,[r,r+7,r+12,r+16],.42,v),kick(g,.25),crash(g,.06))
# ================= score
low(-.4,2.5,[26,33,39],.075); choir(-.4,2.45,[62,65,68,74],.030,9); kick(-.38,.4); kick(.9,.3); kick(1.72,.3)
[pz(2.6+i*.19,n,.08) for i,n in enumerate((69,73,76,73,69,73,76,81,78,76,73,71,69))]; [ba(2.6+i*.38,n,.13) for i,n in enumerate((45,52,45,52,45,40,45))]
tense(5.3,8.3,1.0,138); choir(8.33,10.25,[62,66,69,74,78],.036,6); shim(8.4,1.3,.05); cel(10.3,81,.03); cel(10.9,78,.03)
creep(11.75,13.2,.7,2); [brass(13.4+i*.42,[c,c+4,c+7],.34,.035) for i,c in enumerate((57,57,60,62))]; brass(15.31,[57,61,64,69],.7,.05); 
low(16.1,19.05,[33,40,45],.07); choir(16.4,19.06,[57,64,69,73,76],.04,1.2); tense(16.4,19.0,1.0,160,-5)
[cel(19.45+i*.24,n,.055) for i,n in enumerate((81,85,83,88))]; creep(20.65,22.25,.7)
stab(22.95,45,.06); sly(23.2,24.8,1.1,112)
island(24.9,27.4,1.0,126); island(28.7,37.4,.8); island(37.6,39.7,.55,118); island(41.6,50.1,.72,124,2,1)
low(39.75,40.55,[33,40],.05); tense(50.4,54.3,.85,112,-2); creep(54.5,58.6,.8); island(58.8,64.8,.6,112); [pz(65.0+i*.17,n,.05) for i,n in enumerate((57,57,57))]; creep(66.6,69.1,.5,3)
[pz(69.6+i*.12,n,.05) for i,n in enumerate((81,78,74,71,69))]; creep(70.5,72.7,.6); 
choir(74.45,77.0,[69,73,76,81],.028,3); [cel(74.5+i*.12,n,.05) for i,n in enumerate((69,73,76,81,85,88,93,88,85,81,76,81,85,88,93,97))]; island(77.05,82.6,.75,130)
sly(83.0,84.9,.6,120); sly(85.75,89.4,1.15); sly(89.6,93.9,.8); low(94.0,97.1,[38,45],.05); [kick(95.3+i*.46,.22) for i in range(4)]
choir(97.14,98.75,[62,66,69,74,78,81],.045,5); shim(97.2,1.2,.05); sly(100.45,102.0,.8,112)
whis(102.05,[(69,.16),(74,.16),(69,.16),(74,.16),(69,.7)],.05); [bz(102.95+i*.25,n,.07,1.0) for i,n in enumerate((50,57,62,57))]; low(103.5,104.35,[38,45],.04)
low(105.4,113.4,[26,33,34],.055); creep(106.5,112.9,.7,-3); swell(111.9,113.5,.22)
choir(113.5,114.2,[50,57,63,69,75],.05,20)
for g,r in((114.22,50),(117.98,45),(122.02,48),(126.3,53),(130.98,46),(137.94,43)): stab(g,r)
sly(115.0,117.9,1.0,126,5); chase(118.95,121.9,.8,150); island(122.9,126.2,.9,140,3); creep(127.05,129.5,.9,3); chase(129.6,130.9,1.0,180,5); sly(131.8,135.0,1.1,96,-2); choir(135.2,137.3,[57,61,64],.018,2)
[ba(139.0+i*.55,n,.15,.5) for i,n in enumerate((45,44,43,42,41,40,40,40,45,45))]; choir(142.3,143.95,[62,66,69,74],.030,3); cel(144.8,69,.05); cel(144.95,73,.05)
chase(145.1,147.6,1.05,172); [pz(151.5+i*.2,n,.05) for i,n in enumerate((57,61,64,61,57,61,64))]
for i,g in enumerate((153.04,153.84,154.52,155.18,155.87,156.59)): brass(g,[57+i*2,61+i*2,64+i*2],.22,.04); ba(g,45+i*2,.16)
brass(157.67,[57,61,64,69,73],.7,.06); creep(158.85,169.8,1.05,-2); low(161.7,169.8,[31,38],.045)
island(170.65,175.9,.75,124); [cel(176.7+i*.3,n,.05) for i,n in enumerate((76,73,69,73,76))]; choir(177.75,178.5,[69,73,76],.028,4)
low(180.3,182,[26,33,39],.10); choir(180.62,182,[62,65,68,71],.035,9); kick(180.6,.4)
# ================= effects
roar(-.4,1.5,.34); boom(-.38,.6); whoosh(.14,.6,.32,0,200,3000); thunder(.92,.42); thunder(1.72,.36); roar(1.2,1.2,.16,50)
whoosh(2.36,.25,.2); boing(2.45,220,.10); boing(3.94,340,.16); pop(3.98,700,.2); 
for i,g in enumerate((5.35,5.5,5.62,5.78,5.9)): whoosh(g,.16,.16,(-1)**i*.6,400,4000); pop(g+.14,420+i*70,.12,(-1)**i*.5)
whoosh(8.25,.2,.18); [tickt(9.38+i*.05,.05,900) for i in range(4)]; [step(11.27+i*.06,.07) for i in range(2)]
slide(11.95,300,760,.22,.05); slam(13.06,.28); tickt(13.08,.1,1200)
[tickt(13.75+i*.052,.05,1500+i*25) for i in range(29)]; ding(15.31,1318,.12); crash(15.55,.10); [slide(15.6,700,1050,.5,.05),buzz(15.62,.4,.035)]; pop(15.6,500,.2)
swell(16.1,16.7,.3); boom(16.69,.5); [thunder(g,.16) for g in(17.1,17.9,18.5)]; put(18.95,nz(.10,200,4000,lambda t:E(-t*50)),.12)
pop(19.55,500,.10); [ding(19.9+i*.5,3200,.012,.3) for i in range(2)]
step(21.5,.3); boing(21.5,180,.08); step(22.08,.28); rew(22.28,22.72,.16); slam(22.72,.3)
[lick(g,.10) for g in(23.0,23.45,23.9,24.35)]; scrib(22.95,23.15,.14); whoosh(23.76,.24,.3); boom(23.98,.4); meow(24.45,.05,.3,520)
whoosh(24.8,.25,.2); [(put(g,nz(.35,1200,7000,lambda t:sin(pi*t/.35)*(.5+.5*sin(t*80))),.12)) for g in(25.45,26.1)]; stampfx(26.36,.25)
whoosh(27.38,.2,.2); tickt(27.96,.14,800); bell(27.98,784,.15); bell(28.22,622,.15)
pop(31.36,520,.14); pop(31.78,700,.08); [slide(32.62+i*.22,300-i*30,220-i*20,.18,.05) for i in range(3)]; put(33.18,nz(.12,300,2000,lambda t:E(-t*30)),.12)
scrib(33.45,33.9,.07); pop(34.05,480,.1); [flap(g,.10+.05*(i%2),(-1)**i*.3) for i,g in enumerate(np.arange(34.8,37.4,.092))]; slide(35.5,420,700,.6,.035)
whoosh(37.5,.2,.2); slam(37.74,.22); scrib(38.42,39.3,.16); ding(39.33,1568,.06)
slide(40.0,1500,300,.56,.07); boom(40.56,.75); crash(40.56,.10); boing(40.62,200,.12); [tickt(40.9+i*.07,.03,700) for i in range(4)]
[stampfx(42+i*.026,.07) for i in range(0,46,3)]; [stampfx(g,.42) for g in(43.03,43.8,44.55,45.38,47.71)]; buzz(45.7,.12,.05); whoosh(46.4,.4,.16); [drip(g,.09) for g in np.arange(47.9,50.1,.13)]; put(48.95,nz(.35,400,5000,lambda t:sin(pi*t/.35)*E(-t*4)),.22); boing(49.1,420,.08); [flap(49.2+i*.09,.12) for i in range(5)]
whoosh(50.2,.5,.14); [ (boom(g,.45),stampfx(g,.35)) for g in(52.6,52.92,53.4)]; whoosh(54.3,.7,.16); ding(55.4,1760,.05); [tickt(g,.08,1700) for g in(56.86,57.14,57.51,57.65,57.9)]; ding(58.3,2093,.04)
pop(58.95,500,.08); put(59.98,nz(.18,200,1200,lambda t:sin(pi*t/.18)),.08); whoosh(61.42,.2,.14); [pop(62.74+i*.13,480+i*110,.16,(-1)**i*.4) for i in range(4)]
[step(63.8+i*.171*2,.14) for i in range(4)]; slide(64.93,520,360,.14,.05); whoosh(65.58,.2,.18); pop(65.8,600,.13); slide(66.68,480,700,.18,.04)
slide(69.2,500,1800,.2,.10); whoosh(69.36,.45,.3); pop(69.42,900,.2); [flap(69.7+i*.17,.04) for i in range(4)]
whoosh(70.35,.25,.14); scrib(72.05,72.4,.18); boom(72.05,.3); whoosh(72.86,.24,.24); bell(73.46,1046,.14); slide(73.75,400,180,.45,.06)
shim(74.45,1.2,.05); [(pop(75.9+i*.28,600+i*120,.13),ding(75.98+i*.28,1318+i*260,.06)) for i in range(3)]
[whoosh(g,.16,.14) for g in(77.05,78.0)]; [(scrib(g,g+.16,.2),ding(g+.14,1568,.09)) for g in(77.62,78.6)]
whoosh(79.55,.45,.2); boom(80.06,.4); [step(80.8+i*.21,.13,.1*i-.4) for i in range(9)]; pop(81.6,560,.09)
bell(82.8,1318,.07); [tickt(83.0+i*.141,.16,2100 if i%2 else 1700) for i in range(11)]; [bell(84.55+i*.07,1760,.05) for i in range(5)]; [step(83.3+i*.26,.06) for i in range(8)]
[step(85.38+i*.12,.1) for i in range(3)]; put(85.74,nz(.05,1500,9000,lambda t:E(-t*60)),.35); boom(85.75,.35); purr(85.9,87.5,.06); pop(86.74,520,.12)
slide(87.6,900,260,.26,.07); boom(87.86,.65); [boing(88.0+i*.2,240-i*30,.07) for i in range(3)]; [tickt(87.95+i*.06,.06,1300) for i in range(10)]; boing(88.72,520,.18); crash(88.72,.08); buzz(88.72,.2,.06)
[put(g,nz(1.1,90,700,lambda t:sin(pi*t/1.1)**2*(.7+.3*sin(t*150))),.11) for g in(89.7,92.0)]; [tickt(91.4+i*.045,.05,2600) for i in range(20)]; [slide(91.55+i*.2,2200,2900,.06,.025) for i in range(3)]
[slide(92.1+i*.13,2600,3500,.07,.035) for i in range(3)]; [flap(92.08+i*.05,.05) for i in range(5)]; boing(92.91,480,.18); [stampfx(g,.16) for g in(91.72,92.43,93.13)]; boing(93.6,360,.07)
slide(94.05,220,420,.5,.05); [step(94.5,.12),step(94.62,.12)]; slide(95.4,700,560,.1,.03); ding(96.1,1976,.06)
shim(97.85,.9,.05); step(98.75,.08); slide(98.98,300,1100,.3,.10); slide(99.28,1100,350,.28,.08); boom(99.57,.8); put(99.57,nz(.6,300,3500,lambda t:E(-t*5)*(.6+.4*np.sign(sin(t*88)))),.24); boing(99.7,170,.14); purr(99.9,100.4,.06)
whoosh(100.42,.24,.2); slide(100.45,900,500,.12,.06); whoosh(101.26,.2,.18); slam(101.86,.16); [tickt(101.9+i*.08,.08,1200) for i in range(3)]
whoosh(102.92,.12,.14); whoosh(103.5,.12,.14); put(104.44,ring([(2350,.6),(3720,.35),(5230,.15)],1.2,7),.30); [tickt(104.86+i*.07*(1-i*.05),.13-i*.012,1500+i*60) for i in range(8)]
[buzz(105.36+i*.07,.05,.10) for i in range(5)]; put(105.75,thud(90,30,.8,5),.5); pop(105.98,300,.05); tickt(106.05,.05,900); tickt(106.07,.05,1000)
steam(106.6,108.4,.16); scream(107.3,1.05,1450,.085,12); [bz(107.4,n,.0) for n in ()]
[tickt(109.2+i*.06,.05,1100+R.uniform(-200,300)) for i in range(12)]; whoosh(109.95,1.0,.2); [tickt(g,.12,900) for g in(110.95,111.05,111.2,111.3,111.42)]; [stampfx(g,.3) for g in(111.82,112.07)]; boom(111.82,.35); boom(112.07,.35)
swell(113.05,113.5,.4); boom(113.49,.85); crash(113.49,.22); [whoosh(113.52+i*.055,.35,.14,(-1)**i*.6,300,4500) for i in range(6)]; scream(113.55,.5,900,.04)
for g in(114.2,117.96,122.0,126.28,130.96,137.92): put(g,nz(.05,1500,9000,lambda t:E(-t*60)),.3); whoosh(g-.1,.14,.2)
slide(114.95,240,900,1.0,.07); [slide(116.36+i*.24,500+i*40,640+i*40,.2,.05) for i in range(6)]
[step(119.0+i*.2417,.16) for i in range(6)]; pop(119.6,420,.15); [boom(120.52+i*.2417,.28) for i in range(6)]; steam(120.3,121.5,.07); roar(120.45,.7,.10,150)
[tickt(122.87+i*.028,.06,1500+i*22) for i in range(28)]; ding(123.67,1568,.10); [ding(123.0+i*.12,2600+i*130,.045,.4) for i in range(7)]
whoosh(124.05,.4,.18); ding(124.74,2793,.14); pop(124.72,800,.2); [step(125.4+i*.12,.18) for i in range(6)]; slide(125.4,400,900,.5,.05)
slide(127.05,300,900,.45,.08); [tickt(127.05+i*.03,.05,1200+i*50) for i in range(14)]; [tickt(g,.03,2500) for g in np.arange(127.6,128.9,.07)]; meow(129.08,.10,.4,640); scream(129.6,1.2,880,.15,8); whoosh(130.3,.5,.3,.5); [step(129.7+i*.12,.12) for i in range(9)]
shim(131.0,.8,.04); ding(132.42,2637,.06); pop(132.1,500,.12); whoosh(133.0,.2,.16); pop(133.12,560,.12); [boing(134.3+i*.13,300+40*(i%2),.05) for i in range(5)]; fire(135.12,137.35,.07)
put(138.95,nz(1.5,150,900,lambda t:sin(pi*t/1.5)*(.6+.4*sin(t*40))),.16); slide(139.0,420,160,1.4,.06); pop(141.05,480,.1); whoosh(141.55,.2,.08); shim(143.0,.9,.05); put(143.98,nz(.5,100,900,lambda t:E(-t*7)),.4); boing(144.0,130,.13)
[step(145.1+i*.09,.13,R.uniform(-.4,.4)) for i in range(26)]; whoosh(145.05,.5,.2); scream(145.6,1.3,820,.035); slide(145.8,500,1300,.9,.045)
slide(147.7,1000,300,.26,.07); boom(147.98,.85); slam(147.98,.4); boing(148.1,180,.12)
for g in np.arange(np.ceil(149.5*2.6)/2.6,151.4,1/2.6): put(g,thud(92,46,.2,18),.62); put(g+.086,thud(78,42,.2,18),.42)
[pop(g,440*2**(i*2/12),.2) for i,g in enumerate((153.04,153.84,154.52,155.18,155.87,156.59))]; ding(157.67,1568,.12); crash(157.7,.12); boing(157.7,260,.1)
whoosh(158.95,.9,.14); pop(159.38,360,.14); slide(159.42,900,400,.25,.05); slide(162.3,180,240,.6,.05); boom(163.1,.5); [(boing(g,170-i*30,.10)) for i,g in enumerate((163.9,164.14))]
step(166.0,.3); step(166.4,.3); slide(166.7,380,560,.2,.04); [tickt(168.05+i*.449,.10,700) for i in range(4)]; slide(168.9,420,560,.25,.035)
tickt(170.3,.14,600); t_=T(.5); put(170.34,bp(np.sign(sin(2*pi*np.cumsum(150+120*t_)/sr)),300,2200)*sin(pi*t_/.5),.05); slam(170.62,.22); [step(170.35+i*.13,.09) for i in range(3)]; pop(171.65,560,.16); ding(172.24,1568,.07)
whoosh(174.28,.18,.18); slide(174.15,300,800,.7,.05); [slide(175.0+i*.25,640,760,.2,.03) for i in range(4)]
drip(176.8,.1); drip(177.3,.1); shim(177.9,.8,.05); [tickt(178.95+i*.28,.2,1300) for i in range(5)]; buzz(180.28,.12,.08)
whoosh(180.4,.4,.28,-.4,150,1800); boom(180.62,.55); slide(181.05,300,240,.5,.04)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mix2.py')).read())   # 3:00 to the end
# ================= voice, room, ducking, master
raw=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-t',str(CUT),'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout; v=np.frombuffer(raw,np.float32).astype(float).copy(); v[-2400:]*=np.linspace(1,0,2400); vo=np.zeros(N); i=int(OFF*sr); vo[i:i+len(v)]=v[:N-i]
k=np.zeros(int(.4*sr)); q=R.standard_normal(len(k))*E(-np.arange(len(k))/sr*12); wet=lambda b:np.stack([oaconvolve(b[:,c],np.roll(q,c*431))[:N] for c in(0,1)],1)
fx+=wet(fx)*.011; mu+=wet(mu)*.012
from scipy.ndimage import uniform_filter1d as uf; env=np.sqrt(np.maximum(0,uf(vo**2,2400))); a=uf(np.clip(env/(.25*np.percentile(env[env>1e-3],80)),0,1),4800)
vo*=.17/np.sqrt(np.mean(vo[np.abs(vo)>.01]**2))
mix=vo[:,None]+fx*(1.0-.45*a)[:,None]+mu*(1.7-.85*a)[:,None]; mix[-int(.35*sr):]*=np.linspace(1,0,int(.35*sr))[:,None]
if len(sys.argv)>3:
    os.makedirs(sys.argv[3],exist_ok=True); [wavfile.write(sys.argv[3]+'/'+n,sr,np.asarray(x,np.float32)) for n,x in(('vo.wav',np.stack([vo,vo],1)),('fx.wav',fx*(1.0-.45*a)[:,None]),('mu.wav',mu*(1.7-.85*a)[:,None]))]
wavfile.write(sys.argv[2]+'.raw.wav',sr,(np.tanh(mix)*32767*.9).astype(np.int16))
subprocess.run(['ffmpeg','-y','-v','error','-i',sys.argv[2]+'.raw.wav','-af','loudnorm=I=-14.6:TP=-1.8:LRA=11,aresample=48000','-c:a','pcm_s16le',sys.argv[2]],check=True); os.remove(sys.argv[2]+'.raw.wav')
