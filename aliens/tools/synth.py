"""Instrument and effect synthesis (shared with the earlier episodes); everything is generated, nothing is sampled."""
import numpy as np,subprocess,sys,os
from scipy.signal import butter,sosfilt,oaconvolve,lfilter; from scipy.io import wavfile
sr=48000; OFF=float(os.environ.get("OFF",".4")); END=float(os.environ.get("END","123.6")); CUT=END-1.3; N=round((OFF+END)*sr); R=np.random.default_rng(5); fx=np.zeros((N,2),np.float32); mu=np.zeros((N,2),np.float32); sin=np.sin; pi=np.pi; E=np.exp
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
def every(a,b,d,fn): [fn(g) for g in np.arange(a,b,d)]
def knock(g,v=.5): put(g,ring([(190,.6),(415,.35),(760,.2),(1240,.1)],.28,22),v); put(g,nz(.03,300,3000,lambda t:E(-t*90)),v*.5)
def clay(g,v=.12): put(g,ring([(820,.5),(1370,.3),(2210,.2)],.3,18),v)
def clap(g,v=.4): [put(g+i*.011,nz(.10,800,5000,lambda t:E(-t*45)),v*(.6 if i<2 else 1)) for i in range(3)]
def poof(g,v=.15,p=0): put(g,nz(.32,300,3000,lambda t:np.minimum(1,t*60)*E(-t*12)),v,p)
def bag(g,v=.4,p=0): put(g,nz(.09,400,6000,lambda t:E(-t*40)),v,p); put(g+.05,nz(.35,1800,8000,lambda t:E(-t*9)*(.4+.6*(sin(t*170)>0))),v*.3,p)
def crowd(a,b,v=.05): put(a,nz(b-a,250,1100,lambda t:(.5+.25*sin(t*13+3*sin(t*5))+.25*sin(t*21+2*sin(t*7)))*np.minimum(1,t*3)*np.minimum(1,(b-a-t)*3)),v)
def crickets(a,b,v=.02):
    for g in np.arange(a,b,.62): put(g,sin(2*pi*4300*T(.30))*(sin(2*pi*28*T(.30))>0)*np.minimum(1,(.3-T(.30))*20),v,.4)
def heart(a,b,v=.4,r=.92): every(a,b,r,lambda g:(put(g,thud(88,44,.2,18),v),put(g+.2,thud(74,40,.2,18),v*.65)))
def rumble(a,b,v=.2): put(a,nz(b-a,28,150,lambda t:(.7+.3*sin(t*17)*sin(t*6))*np.minimum(1,t*2)*np.minimum(1,(b-a-t)*3)),v)
def motor(a,b,v=.05,f=92): t=T(b-a); put(a,bp(saw(1,np.cumsum(f*(1+.06*sin(t*2.6)))/sr,14),120,1500)*(.7+.3*sin(2*pi*23*t))*np.minimum(1,t*4)*np.minimum(1,(b-a-t)*4),v)
def horn(g,v=.07): put(g,bp(saw(415,T(.16),10)+saw(522,T(.16),10),350,2600)*np.minimum(1,(.16-T(.16))*30),v)
def night(a,b,v=.010): put(a,nz(b-a,300,900,lambda t:.6+.4*sin(t*.7)),v); crickets(a+.4,b-.6,v*.6)
def lull(a,b,q=1,tr=0,bpm=92,mel=1):              # Hope: a small music-box waltz over a plucked bouzouki
    s=60/bpm/2; PH=[[76,None,81,None,80,None],[78,None,76,None,73,None],[74,None,78,None,76,74],[73,None,None,71,None,None],[73,None,76,None,81,None],[83,None,81,None,78,None],[76,None,74,None,71,None],[69,None,None,None,None,None]]
    CH=[(45,57,61,64),(42,57,61,66),(50,57,62,66),(40,56,59,64),(45,57,61,64),(50,57,62,66),(40,56,59,62),(45,57,61,64)]; k=0; g=a
    while g<b-.1:
        i,j=(k//6)%8,k%6; c=CH[i]
        if j==0: bz(g,c[0]+tr,.075*q,1.5,-.15)
        elif j in(2,4): pz(g,c[1+j//2-1]+tr,.03*q,-.25); pz(g,c[3]+tr,.022*q,.3)
        if mel and PH[i][j]: cel(g,PH[i][j]+tr,.075*q)
        g+=s;k+=1
def pad(a,b,ns,v=.012): choir(a,b,ns,v,1.0)
def sad(a,b,q=1,tr=0): 
    PH=[69,None,72,76,None,74,72,None,71,None,68,71,None,None,69,None]; g=a;k=0
    while g<b-.2:
        n=PH[k%16]
        if n: cel(g,n+tr,.075*q)
        if k%8==0: bz(g,[45,41,40,45][(k//8)%4]+tr,.06*q,1.6)
        g+=.42;k+=1
