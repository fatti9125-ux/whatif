"""Soundtrack: voiceover + synthesised effects + score. usage: python3 tools/mix.py <voiceover.mp3> public/audio/mix.wav"""
import numpy as np,subprocess,sys
from scipy.signal import butter,sosfilt,fftconvolve; from scipy.io import wavfile
sr=48000; OFF=.6; END=323.4; N=round((OFF+END)*sr); R=np.random.default_rng(5); fx=np.zeros((N,2)); mu=np.zeros((N,2)); sin=np.sin; pi=np.pi; E=np.exp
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
# ================= 1:11 onwards
def blip(g,f,v=.05,d=.12): t=T(d); put(g,(sin(2*pi*f*t)+.3*sin(4*pi*f*t))*E(-t*18),v)
def scrib(a,b,v=.07):
    for g in np.arange(a,b,.11): put(g,nz(.09,1800,6500,lambda t:sin(pi*t/.09)**2),v*R.uniform(.6,1))
def rustle(a,b,v=.08): put(a,nz(b-a,1500,7000,lambda t:np.minimum(1,t*6)*np.minimum(1,(b-a-t)*6)*(.55+.45*sin(t*31)*sin(t*13.7))),v)
def tada(g,v=.06): [put(g+i*.09,ring([(f,.5),(2*f,.2)],.9,5),v) for i,f in enumerate((523,659,784,1047))]
def sadq(g,v=.045): [put(g+i*.34,bp(np.sign(sin(2*pi*(f*T(.32)-(14 if i==2 else 0)*T(.32)**2))),200,1300)*sin(pi*T(.32)/.32)**.5,v) for i,f in enumerate((196,185,175))]
put(70.9,nz(2.6,200,900,lambda t:.5+.3*sin(t*2)),.05); snore(71.0,.10); snore(72.4,.10); ding(71.95,392,.08); whoosh(73.45,.2,.16); ding(73.7,988,.10); [blip(73.75+i*.1,1568,.03) for i in range(2)]
put(78.62,ring([(1200,.5),(2400,.25),(1810,.2)],.5,10),.16); put(78.6,thud(420,130,.15,20),.45); boing(78.7,420,.12)
[voice(80.0+i*.03,1.0,f,.07) for i,f in enumerate((300,310,455))]; whoosh(81.05,.45,.30,-.3); put(81.5,thud(130,55,.3,10),.35)
[put(82.8+i*.09,nz(.03,1800,5000,lambda t:E(-t*120)),.045,-.3) for i in range(17)]; boing(83.25,180,.07); ding(83.45,1319,.07); [whoosh(84.8+i*.35,.2,.05) for i in range(3)]
whoosh(85.8,.2,.12); [put(86.1+i*.31,thud(300,190,.08,30),.10,.5) for i in range(4)]; [put(g,nz(.12,600,2500,lambda t:E(-t*30)),.07) for g in(87.7,88.0,88.35)]; pop(88.98,620,.16); rustle(89,89.3,.05); whoosh(90.5,.16,.05)
pop(94.1,520,.13); put(95.95,0*T(.1)); ding(96.95,330,.06)
whoosh(97.45,.35,.13); 
def wt(i,k): return A[i]['w'][k][1]
import json,os.path; A=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../src/align.json'))); A=A['lines'] if isinstance(A,dict) and 'lines' in A else A
A={int(q.get('i',n)):q for n,q in enumerate(A)} if isinstance(A,list) else {int(k):v for k,v in A.items()}
for i in(5,6,8): pop(wt(50,i)-.05,500+60*i,.13); put(wt(50,i),thud(240,90,.1,25),.18)
pop(wt(50,13),380,.14); put(102.4,nz(.2,900,4000,lambda t:sin(pi*t/.2)),.08); whoosh(103.5,1.8,.14,0,200,1500); [pop(wt(51,10)-.35+i*.11,430+i*55,.09,(-1)**i*.3) for i in range(8)]
[put(107.8+i*.21,nz(.07,700,4200,lambda t:E(-t*45)),.10) for i in range(6)]; put(109.4,thud(120,45,.4,8),.5); [put(110.0+i*.42,(lambda t:sin(2*pi*(420*t-180*t*t)+3*sin(2*pi*7*t)))(T(.3))*sin(pi*T(.3)/.3),.028) for i in range(5)]
whoosh(117.1,.3,.2); boom(117.25,.35); tada(117.4,.055); whoosh(120.0,.5,.2,-.4); put(120.05,nz(3.2,250,1500,lambda t:.6+.3*sin(t*5)),.10); whoosh(123.2,.25,.10); whoosh(123.8,.18,.07)
put(124.65,nz(1.1,90,1200,lambda t:sin(pi*t/1.1)),.34); sadq(127.05,.03)
for r_ in(131.0,132.2): [put(r_+i*.07,ring([(880 if i%2 else 1109,.5),(1760,.15)],.07,8),.07) for i in range(9)]
[put(133.5+i*.31,(lambda t:sin(2*pi*(500*t+1500*t*t))*E(-t*22))(T(.15)),.045,R.uniform(-.5,.5)) for i in range(5)]; put(134.95,nz(.7,500,5500,lambda t:E(-t*5)),.30); put(135,thud(260,90,.25,12),.25); put(136.4,ring([(480,.5),(620,.3)],.25,8),.07)
[whoosh(136.7+i*.22,.2,.05,(-1)**i*.5) for i in range(4)]; put(136.6,ring([(110,.6),(165,.4),(220,.3)],2.8,.9),.08); whoosh(140.0,.18,.08); pop(140.2,620,.10); whoosh(141.2,.35,.08); put(145.6,nz(2.6,300,1600,lambda t:sin(pi*t/2.6)**2),.055)
[pluck(g,m(n),.10,.4,9) for g,n in((153.6,72),(153.85,76),(154.1,79),(154.35,84))]; put(154.72,nz(.03,1500,6000,lambda t:E(-t*120)),.22); ding(154.76,1568,.05); pop(155.45,560,.15); scrib(155.6,156.1,.04)
put(159.12,thud(260,140,.12,26),.22); put(159.12,nz(.04,1500,6000,lambda t:E(-t*110)),.10); whoosh(159.35,.4,.04)
whoosh(162.45,.25,.10); pop(164.75,480,.18); put(167.5,ring([(784,.6),(1568,.2),(2350,.1)],.8,4),.17); put(167.95,ring([(622,.6),(1244,.2),(1866,.1)],1.0,4),.17)
put(169.12,nz(.04,1200,6000,lambda t:E(-t*90)),.35); put(169.12,thud(320,140,.1,30),.35); tada(169.2,.05); whoosh(170.9,.25,.3); boom(171.1,.55)
[ding(173.55+i*.16,1175+i*200,.06) for i in range(3)]; put(174.98,ring([(2637,.4),(3520,.2)],.5,6),.05); put(175.0,ring([(82,.7),(87,.5),(123,.2)],2.3,1.2),.24); whoosh(177.6,.2,.05)
for g in np.arange(180.85,184.0,.17): put(g+R.uniform(0,.08),bp(np.sign(sin(2*pi*100*T(.07))),200,5000)*E(-T(.07)*20),.05*R.uniform(.5,1.3),R.uniform(-.5,.5))
put(180.85,nz(3.2,40,180,lambda t:(t/3.2)),.40); [groan(182.3+i*.16,.6,170+i*36,.06) for i in range(5)]; [put(182.3+i*.16,ring([(1700+i*130,.3),(2900,.2)],.5,7),.03) for i in range(5)]
for i,k in enumerate((0,2,3,4)): boom((184.1 if k==0 else wt(91,k)-.03),.5+.14*i)
put(186.85,nz(1.0,40,300,lambda t:E(-t*3)),.35); put(187.25,thud(150,60,.35,9),.35); rustle(187.3,187.7,.10); pop(190.2,380,.14); put(192.4,nz(.22,900,4500,lambda t:sin(pi*t/.22)),.12); ding(192.75,1319,.08); ding(192.85,1760,.07)
[ding(193.75+i*.2,(784,880,988,1175,1319,1568)[i%6]*(1+(i//6)),.04) for i in range(11)]; whoosh(199.1,.8,.07); rustle(199.1,200.1,.05); whoosh(209.5,.5,.09)
[put(217.6+i*.4,nz(.025,2500,8000,lambda t:E(-t*180)),.10) for i in range(4)]; [chirp(g,4300,.012,p) for g,p in((217.7,-.6),(218.3,.5),(218.8,-.4))]
scrib(219.25,219.75,.09); scrib(219.75,220.2,.09); [put(220.25+i*.12,nz(.18,900,4500,lambda t:sin(pi*t/.18)),.10) for i in range(2)]; scrib(220.55,220.95,.09); put(221.0,nz(.55,900,4500,lambda t:sin(pi*t/.55)),.09)
put(224.87,nz(.03,1200,7000,lambda t:E(-t*100)),.55); put(224.87,thud(900,500,.05,60),.3); ding(224.95,1760,.07); [chirp(225.9+i*.45,4300,.02,.4) for i in range(2)]
groan(226.95,1.7,70,.20); [put(R.uniform(227.2,228.8),nz(.05,700,5000,lambda t:E(-t*70)),R.uniform(.08,.22),R.uniform(-.5,.5)) for _ in range(16)]; whoosh(230.05,.18,.06); pop(230.12,420,.12)
whoosh(231.2,.25,.12); rustle(231.6,234.0,.10); [blip(231.8+i*.075,700+i*42,.028,.06) for i in range(20)]; whoosh(234.2,.7,.05); put(235.15,thud(300,160,.08,30),.16); ding(235.7,1319,.08); pop(237.4,560,.12)
[put(238.95+i*.12,thud(170-i*4,60,.14,20),.13+i*.012) for i in range(17)]; rustle(238.9,241.0,.13); groan(239.6,2.4,58,.28); boom(241.25,.7); groan(242.5,1.5,48,.24); rustle(242.5,243.9,.05); [put(R.uniform(242.8,243.9),nz(.05,700,5000,lambda t:E(-t*70)),.22,R.uniform(-.5,.5)) for _ in range(12)]
boom(243.95,1.0); put(243.95,nz(1.5,50,3500,lambda t:E(-t*3.2)),.65); rustle(243.95,246.5,.2); steps(244.85+np.arange(0,3)*.33,.14,-.4); whoosh(246.4,.25,.05); whoosh(247.65,.25,.05); steps(252.1+np.arange(0,2)*.2,.14,-.5)
[put(252.5+i*.13,ring([(1568-i*300,.5),(3136-i*600,.2)],.8,5),.06) for i in range(2)]; rustle(254.5,254.9,.06); put(257.72,ring([(180,.6),(240,.5)],.3,4),.10)
[put(259.5+i*.07,nz(.05,1500,6500,lambda t:E(-t*60)),.09) for i in range(12)]; [blip(261.0+i*.06,1100+i*45,.03,.06) for i in range(12)]; pop(262.7,460,.13); [pop(263.6+i*.12,420+i*50,.045+.004*i,R.uniform(-.7,.7)) for i in range(14)]; boom(264.72,.35)
steps([266.3,266.62],.12,-.4); pop(266.5,440,.12); whoosh(268.45,1.4,.16,-.2,300,3000); rustle(268.45,269.8,.13); pop(268.65,520,.12); [put(268.6+i*.2,ring([(2093,.4),(2637,.3)],.3,9),.035) for i in range(6)]
t=T(.5); put(270.65,bp(np.sign(sin(2*pi*np.cumsum(620+260*sin(pi*t/.5))/sr)),700,3200)*sin(pi*t/.5)**.7,.07,.1); put(270.7,thud(240,110,.12,20),.2)
put(276.2,nz(3.1,300,1500,lambda t:.45+.3*sin(t*2)),.035); [chirp(g,3000,.018,p) for g,p in((276.8,-.6),(278.1,.4),(290.0,-.5),(303.5,.5))]
[(put(279.3+q,nz(.2,1200,5200,lambda t:sin(pi*t/.2)**2),.05),blip(279.42+q,1300,.018,.05)) for q in(.35,.8,1.35,1.75,2.1,2.4,2.7,3.0,3.3,3.6)]
def bleat(g,f=360,v=.06): t=T(.6); put(g,bp(np.sign(sin(2*pi*(f*t)+2.2*sin(2*pi*9*t))),500,2800)*(.6+.4*sin(2*pi*9*t))*sin(pi*t/.6)**.6,v)
bleat(280.1,.0+350); bleat(281.8,430,.045); bleat(284.8,370,.05); whoosh(290.0,.3,.06)
w=A[143]['w'][-1]; [(pop(w[1]+i*(w[2]-w[1])/3,440+i*110,.12)) for i in range(3)]; [pop(298.3+i*.08,500+i*70,.08) for i in range(5)]; [put(299.8+i*.12,thud(500,300,.05,40),.09) for i in range(6)]
put(302.15,ring([(2093,.3),(2217,.3),(3136,.15)],1.5,2.2),.05); whoosh(302.2,.6,.06); put(304.75,ring([(196,.5),(294,.4),(392,.3),(588,.15)],2.5,1.6),.14); pop(304.95,430,.10)
scrib(310.25,311.7,.07); q=A[153]['w'][-1][1]-.25; scrib(q,q+.95,.08); [boom(315.45+i*.55,.2+.17*i) for i in range(3)]; ding(316.6,1047,.08); whoosh(317.6,.35,.09); tada(A[155]['w'][4][1],.05)
# score, second part: small grooves per scene, each thin under the voice
CH=[(48,[60,64,67]),(45,[60,64,69]),(41,[60,65,69]),(43,[59,62,67])]
def tune(a,b,q=1,bpm=104,tr=0,sw=1):          # sunny, bouncy
    h=30/bpm; g=a; i=0
    while g<b-.2:
        c,n=CH[(i//8)%4]
        if i%4==0: bass(g,m(c+tr),.10*q)
        if i%8 in(2,3,6): [pluck(g,m(x+tr),.022*q) for x in n]
        if i%8 in(0,3,5): pluck(g,m(n[(i*2)%3]+12+tr),.036*q,.4,10)
        if i%2 and sw: tick(g,.011*q)
        g+=h; i+=1
def sneak(a,b,q=1,bpm=96,tr=0):                # tiptoe bass
    h=30/bpm; g=a; i=0; L=[45,0,48,0,51,50,48,0,45,0,44,0,45,0,40,0]
    while g<b-.2:
        n=L[i%16]
        if n: bass(g,m(n+tr),.11*q,.3)
        if i%8 in(3,7): [pluck(g,m(x+tr),.018*q,.25,16) for x in(60,64,69)]
        g+=h; i+=1
def sad(a,b,q=1,tr=0):                          # slow, lonely
    C=[(45,[57,60,64]),(41,[57,60,65]),(38,[57,62,65]),(40,[56,59,64])]; g=a; i=0
    while g<b-.6: c,n=C[i%4]; e=min(b,g+3.0); pad(g,e,[m(x+tr) for x in(c,*n)],.017*q); [pluck(g+.15+j*.62,m(x+12+tr),.034*q,1.1,3.2) for j,x in enumerate((n[2],n[1],n[0],n[1])) if g+.15+j*.62<b-.3]; g+=3; i+=1
def march(a,b,q=1):                             # Barq's little fanfare
    g=a; i=0
    while g<b-.15:
        bass(g,m([38,38,45,38,39,39,46,39][i%8]),.15*q,.3); (i%4==0) and [br(g,m(x),.024*q) for x in((50,57,62) if (i//4)%2==0 else (51,58,63))]; (i%2==1) and oud(g,m([74,75,78,79][(i//2)%4]),.042*q); g+=60/132/2; i+=1
def dream(a,b,q=1):                             # hijaz oud, old Baghdad
    g=a; i=0; L=[62,66,69,70,69,67,66,63,62,63,66,67,69,66,63,62]
    pad(a,b,[m(38),m(45),m(50)],.018*q)
    while g<b-.3: oud(g,m(L[i%16]),.05*q); (i%4==0) and bass(g,m(38),.10*q); g+=.32; i+=1
dream(71.0,73.4); tune(73.7,78.4,.9); sneak(82.6,85.8); tune(87.8,97.4,.85); dream(97.6,103.3,.9); tune(103.4,109.0,.9,112,5); sad(109.6,116.4); march(117.3,123.2); [pluck(123.4+i*.2,m(x),.04,.4,9) for i,x in enumerate((69,66,63,62))]; tune(125.8,130.9,.7); tune(133.6,136.5,.9,120,2)
march(136.7,139.6,.9); sneak(139.8,144.1,.9); sad(144.2,153.4,.95); tune(156.9,160.1,.45,84,0,0); sad(160.3,162.5); tune(162.6,168.6,1,112,2); march(171.1,172.3); tune(172.4,174.9,.9)
pad(175.1,180.9,[m(33),m(39),m(45)],.030); sneak(177.6,180.8,.7); pad(180.9,186.9,[m(26+12),m(39),m(44),m(51)],.036); dream(187.6,196.6,1); sad(196.8,217.3,1.0); sneak(217.5,222.3,1,92,3); tune(222.5,225.4,.9); sneak(228.9,231.2,.8); march(231.4,234.0,.8)
tune(234.3,238.8,.8,96); sneak(239.0,241.2,1.1,150,2); sneak(244.9,252.3,.95,88); tune(252.6,256.3,.8,108,-3); sneak(256.5,262.5,.8); tune(262.7,266.2,.9,116,2); march(266.4,268.4,.5); tune(268.5,272.2,.9,116); sneak(272.4,276.1,.8,104)
sad(276.4,279.4,.8,3); tune(279.5,289.9,.7,92,-2); pad(290.0,295.3,[m(43),m(50),m(55),m(59)],.018); march(295.5,299.4,.8); pad(299.5,304.8,[m(38),m(45),m(53),m(57)],.024); [pluck(301.4+i*.45,m(x),.03,1.2,3) for i,x in enumerate((74,77,81,84,81,77,74))]
dream(304.9,315.4,1.0); pad(315.4,323.2,[m(43),m(50),m(55),m(59),m(62)],.024); [pluck(317.8+i*.33,m(x),.036,1.2,3.2) for i,x in enumerate((67,71,74,79,78,74,71,74,67,71,74,79,83,86))]; [put(322.0,sin(2*pi*m(x)*T(1.3))*E(-T(1.3)*2.4),.03,0,mu) for x in(55,67,71,74,79)]
# ---------- voice, room, duck, master
raw=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-t',str(END-.35),'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout; v=np.frombuffer(raw,np.float32).astype(float); v=v[:int((END-.35)*sr)]; vo=np.zeros(N); i=int(OFF*sr); vo[i:i+len(v)]=v[:N-i]
k=np.zeros(int(.35*sr)); q=R.standard_normal(len(k))*E(-np.arange(len(k))/sr*13); wet=np.stack([fftconvolve(fx[:,c],np.roll(q,c*431))[:N] for c in(0,1)],1); fx+=wet*.012
env=np.sqrt(np.convolve(vo**2,np.ones(2400)/2400,'same')); a=np.clip(env/(.25*np.percentile(env[env>1e-3],80)),0,1); w=4800; a=np.convolve(a,np.ones(w)/w,'same')
rms=np.sqrt(np.mean(vo[np.abs(vo)>.01]**2)); vo*=.17/rms
mix=vo[:,None]+fx*(.95-.42*a)[:,None]+mu*(1.25-.62*a)[:,None]
mix[-int(.9*sr):]*=np.linspace(1,0,int(.9*sr))[:,None]
wavfile.write(sys.argv[2]+'.raw.wav',sr,(np.tanh(mix*1.0)*32767*.9).astype(np.int16))
af='loudnorm=I=-14.6:TP=-1.8:LRA=11'
subprocess.run(['ffmpeg','-y','-v','error','-i',sys.argv[2]+'.raw.wav','-af',af+',aresample=48000','-c:a','pcm_s16le',sys.argv[2]],check=True)
import os; os.remove(sys.argv[2]+'.raw.wav')
x=wavfile.read(sys.argv[2])[1]/32768; print('dur',len(x)/sr,'vo rms vs fx/mu',.17,np.sqrt((fx**2).mean()),np.sqrt((mu**2).mean()))
