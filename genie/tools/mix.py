"""Soundtrack: voiceover + synthesised effects + score. usage: python3 tools/mix.py <voiceover.mp3> public/audio/mix.wav"""
import numpy as np,subprocess,sys
from scipy.signal import butter,sosfilt,oaconvolve; from scipy.io import wavfile
sr=48000; OFF=.6; END=960.8; N=round((OFF+END)*sr); R=np.random.default_rng(5); fx=np.zeros((N,2),np.float32); mu=np.zeros((N,2),np.float32); sin=np.sin; pi=np.pi; E=np.exp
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
tune(73.7,78.4,.9); sneak(82.6,85.8); tune(87.8,97.4,.85); tune(103.4,109.0,.9,112,5); sad(109.6,116.4); march(117.3,119.7); [pluck(123.4+i*.2,m(x),.04,.4,9) for i,x in enumerate((69,66,63,62))]; tune(125.8,130.9,.7); tune(133.6,136.5,.9,120,2)
march(136.7,139.6,.9); sneak(139.8,144.1,.9); sad(144.2,153.4,.95); tune(156.9,160.1,.45,84,0,0); sad(160.3,162.5); tune(162.6,168.6,1,112,2); march(171.1,172.3); tune(172.4,174.9,.9)
pad(175.1,180.9,[m(33),m(39),m(45)],.030); sneak(177.6,180.8,.7); pad(180.9,186.9,[m(26+12),m(39),m(44),m(51)],.036); sad(196.8,217.3,1.0); sneak(217.5,222.3,1,92,3); tune(222.5,225.4,.9); sneak(228.9,231.2,.8); march(231.4,234.0,.8)
tune(234.3,238.8,.8,96); sneak(239.0,241.2,1.1,150,2); sneak(244.9,252.3,.95,88); tune(252.6,256.3,.8,108,-3); sneak(256.5,262.5,.8); tune(262.7,266.2,.9,116,2); march(266.4,268.4,.5); tune(268.5,272.2,.9,116); sneak(272.4,276.1,.8,104)
sad(276.4,279.4,.8,3); tune(279.5,289.9,.7,92,-2); pad(290.0,295.3,[m(43),m(50),m(55),m(59)],.018); march(295.5,299.4,.8); pad(299.5,304.8,[m(38),m(45),m(53),m(57)],.024); [pluck(301.4+i*.45,m(x),.03,1.2,3) for i,x in enumerate((74,77,81,84,81,77,74))]
pad(315.4,323.2,[m(43),m(50),m(55),m(59),m(62)],.024); [pluck(317.8+i*.33,m(x),.036,1.2,3.2) for i,x in enumerate((67,71,74,79,78,74,71,74,67,71,74,79,83,86))]
# ================= Arabian music. Original, synthesised here: oud (plucked string model), ney, darbuka and riq, maqam Hijaz on D
from scipy.signal import lfilter
_ks={}
def oudk(n,d=1.1):                              # Karplus-Strong double course
    key=(n,round(d,1))
    if key not in _ks:
        L=int((d+.1)*sr); out=0; Q=np.random.default_rng(n)
        for cents in(-3,4):
            f=m(n)*2**(cents/1200); P=int(sr/f-.5); x=np.zeros(L); e=Q.uniform(-1,1,P); e=np.convolve(e,np.ones(5)/5,'same'); e-=np.roll(e,max(1,P//6))*.8; x[:P]=e
            den=np.zeros(P+2); den[0]=1; g=.9965 if n<60 else .994; den[P]=-.5*g; den[P+1]=-.5*g; y=lfilter([1],den,x); r=f*(P+.5)/sr; out=out+np.interp(np.arange(int(d*sr))*r,np.arange(L),y)
        t=T(d); out=out[:len(t)]+.35*bp(out[:len(t)],90,420); out=out*np.minimum(1,(d-t)*12)+nz(d,1800,5200,lambda t:E(-t*260))*.5; _ks[key]=out/np.abs(out).max()
    return _ks[key]
def ou(g,n,v,d=1.1,p=-.18): put(g,oudk(n,d),v,p,mu)
def trem(g,n,d,v):                              # risha: fast repeated picking
    k=int(d/.085)
    for i in range(k): ou(g+i*.085,n,v*(.55+.45*i/k),.4)
def ney(g,notes,v,pan=.15):                     # [(midi, seconds)] with slides, vibrato and breath
    d=sum(x for _,x in notes); t=T(d); f=np.zeros(len(t)); a=np.zeros(len(t)); s=0
    for n,x in notes:
        i,j=int(s*sr),min(len(t),int((s+x)*sr)); f[i:j]=n if n else 0; a[i:j]=0 if not n else 1; s+=x
    ix=np.where(a>0)[0]; f=np.interp(np.arange(len(t)),ix,f[ix]); w=int(.055*sr); f=np.convolve(np.pad(f,w,'edge'),np.ones(w)/w,'same')[w:-w]; a=np.convolve(a,np.ones(w)/w,'same')
    vib=np.minimum(1,(t%1.6)/.8)*.22*sin(2*pi*5.1*t); ph=2*pi*np.cumsum(m(f+vib))/sr
    x=sin(ph)+.32*sin(2*ph+.4)+.2*sin(3*ph)+.07*sin(4*ph); br_=bp(R.standard_normal(len(t)),900,4200)*(.22+.1*sin(ph)); put(g,(x*.8+br_)*a*np.minimum(1,t*9)*np.minimum(1,(d-t)*6)*(1+.12*sin(2*pi*5.1*t)),v,pan,mu)
def dum(g,v): put(g,thud(175,82,.34,11)+.25*np.pad(nz(.05,200,1800,lambda t:E(-t*80)),(0,int(.34*sr)-int(.05*sr))),v,.05,mu)
def tek(g,v): put(g,ring([(780,.4),(1420,.35),(2350,.2)],.12,42),v,-.1,mu); put(g,nz(.07,2200,8000,lambda t:E(-t*75)),v*.9,-.1,mu)
def riq(g,v): put(g,nz(.11,5200,12000,lambda t:E(-t*32)*(.6+.4*sin(t*210))),v,.35,mu)
HJ=[62,63,66,67,69,70,72,74]
PH=[[0,1,2,3,4,3,2,1],[4,5,4,3,2,3,2,1],[2,3,4,5,6,5,4,3],[7,6,5,4,3,2,1,0]]
MQ=[('d',0),('t',1),('t',3),('d',4),('t',6)]                     # maqsum
ML=[('d',0),('t',3),('t',6)]                                       # malfuf
def groove(a,b,q=1,bpm=104,rh=MQ,mel=1,flute=1):
    h=30/bpm; g=a; i=0; k=0
    while g<b-.12:
        for s,p in rh:
            if p==i%8: (dum if s=='d' else tek)(g,(.20 if s=='d' else .075)*q)
        if i%2: riq(g,.028*q)
        if i%8 in(5,7): tek(g+h/2,.03*q)
        if mel:
            n=HJ[PH[(i//8)%4][i%8]]; ou(g,n,.115*q,.9)
            if i%8==6: ou(g+h/2,n+1 if n in(62,66,69) else n,.05*q,.5)
        if i%8==0: ou(g,38,.15*q,1.6,.1); ou(g,50,.08*q,1.4,.1)
        if i%8==4: ou(g,45,.09*q,1.2,.1)
        g+=h; i+=1
    pad(a,b,[m(38),m(45)],.012*q)
    if flute and b-a>5:
        g=a+h*16; LN=[[(74,h*3),(75,h),(74,h*2),(72,h),(70,h),(69,h*4),(0,h*4)],[(69,h*2),(70,h*2),(72,h),(70,h),(69,h),(67,h),(66,h*4),(0,h*4)]]; j=0
        while g+h*16<b: ney(g,LN[j%2],.035*q); g+=h*16; j+=1
def lament(a,b,q=1,oudq=1,fl=1):                # free time: drone, slow oud, ney on top
    pad(a,b,[m(38),m(45),m(50)],.020*q); g=a; j=0; A0=[[62,66,69,67],[63,67,70,69],[62,67,70,69],[61,66,69,66]]
    while g<b-.8:
        for k,x in enumerate(A0[j%4]):
            if g+k*.46<b-.4: ou(g+k*.46,x,.085*q*oudq,1.8)
        ou(g,(38,43,39,38)[j%4],.11*q*oudq,2.2,.1); g+=2.3; j+=1
    if fl:
        g=a+.6; j=0; LN=[[(74,1.3),(75,.35),(74,.5),(72,.45),(70,1.2),(0,.5)],[(69,.5),(70,.5),(72,.9),(70,.35),(69,.35),(67,.4),(66,1.3),(0,.5)],[(66,.4),(67,.4),(69,1.4),(70,.4),(69,.4),(67,.4),(66,.4),(63,.4),(62,1.3),(0,.4)]]
        while g<b-1.6:
            L=LN[j%3]; s=0; o=[]
            for n,x in L:
                if g+s+x<b-.2: o.append((n,x)); s+=x
            if any(n for n,_ in o): ney(g,o,.05*q)
            g+=sum(x for _,x in L); j+=1
# where it plays in the first five minutes
groove(9.75,13.72,.95,112); lament(71.0,73.45,.9,1,0); lament(97.6,103.4,.75); groove(187.6,196.6,.6,96); groove(304.9,315.4,.6,92)
# the desert: a flourish as they take off, then the full band
trem(119.72,69,.36,.10); ney(119.95,[(69,.22),(70,.18),(72,.2),(74,1.15),(75,.2),(74,.25),(72,.2),(70,.2),(69,.65)],.085); groove(120.08,123.32,1.25,124,MQ,1,0); ou(123.34,62,.12,1.0); ou(123.34,38,.14,1.2)
# old Cairo and Baghdad
groove(333.4,342.1,.6,100); lament(461.7,468.3,.95); groove(468.35,473.7,1.0,132,ML,1,0); groove(473.9,477.4,.75,104); groove(477.6,488.4,.7,96); lament(488.6,504.5,.8); groove(504.6,515.2,.65,92); groove(515.35,522.7,.85,104,ML,1,0); groove(522.8,529.5,1.0,144,ML,1,0)
lament(529.6,551.5,1.0); groove(608.1,618.1,.65,100); lament(835.3,865.3,.9); lament(865.5,883.3,.85); lament(925.0,927.2,.8,1,0)
# ================= 5:22 onwards: effects
def buzz(g,d=.32,v=.12): t=T(d); put(g,bp(np.sign(sin(2*pi*165*t)),120,900)*(.7+.3*sin(t*150))*sin(pi*t/d)**.3,v)
def heart(a,b,v=.3,step=.9):
    for g in np.arange(a,b,step): put(g,thud(85,45,.2,16),v); put(g+.22,thud(70,40,.2,16),v*.7)
def gust(a,b,v=.05): put(a,nz(b-a,180,900,lambda t:np.minimum(1,t*2)*np.minimum(1,(b-a-t)*2)*(.6+.3*sin(t*1.7))),v)
def water(a,b,v=.03): put(a,nz(b-a,300,1800,lambda t:np.minimum(1,t)*np.minimum(1,(b-a-t))*(.6+.3*sin(t*2.1)*sin(t*.9))),v)
def crick(a,b,v=.010):
    for g in np.arange(a,b,.62): chirp(g,4300,v,.5 if int(g*2)%2 else -.5)
def fire(a,b,v=.05):
    for _ in range(int((b-a)*9)): put(R.uniform(a,b-.05),nz(.03,900,5000,lambda t:E(-t*130)),R.uniform(.2,1)*v*2,R.uniform(-.6,.6))
def step1(g,v=.14,p=0): steps([g],v,p)
def scream(a,b,n,v=.018,lo=330,hi=760): [voice(R.uniform(a,max(a,b-.5)),.5,R.uniform(lo,hi),v,R.uniform(-.8,.8)) for _ in range(n)]
def laughs(a,b,n,v=.022):
    for _ in range(n):
        g=R.uniform(a,b-.5); f=R.uniform(220,480); p=R.uniform(-.7,.7); [voice(g+i*.13,.1,f*(1-.03*i),v,p) for i in range(4)]
def shim(g,d=1.2,v=.04): [put(g+i*d/9,ring([(1319*2**(k/12),.4),(2637*2**(k/12),.2)],1.0,5),v*.6,(-1)**i*.4) for i,k in enumerate((0,3,7,12,10,7,12,15,19))]
def swell(a,b,v=.2): d=b-a; put(a,nz(d,80,700,lambda t:(t/d)**2),v)
def horse(g,v=.12): [steps([g+x],v) for x in(0,.12,.24)]
wv=lambda i,k:A[i]['w'][k][1]
whoosh(322.3,.3,.08); pop(324.6,560,.10); ding(325.0,1568,.05); put(330.5,ring([(784,.4),(1175,.3)],.8,4),.08); whoosh(333.4,.3,.09); put(333.6,thud(200,80,.3,10),.3); [pop(336.9+i*.3,500+i*70,.07) for i in range(5)]; shim(343.6,1.2,.03); tada(345.8,.03); pop(351.2,520,.10); pop(352.1,440,.10); ding(354.5,988,.07)
put(357.15,ring([(660,.4),(990,.3)],1.0,5),.08); pop(358.6,420,.09); laughs(364.0,365.3,26,.035); crowd(364.0,365.3,.16,400,2600); laughs(362.7,363.9,5,.02); heart(365.4,369.9,.32,.62); put(366.7,nz(3.0,200,900,lambda t:(t/3)**2),.12); boom(370.25,.45); [whoosh(370.4+i*.4,.3,.08,(-1)**i*.5) for i in range(4)]
put(372.7,ring([(98,.6),(147,.4)],2.4,1.1),.18); shim(373.4,1,.03); put(375.2,ring([(110,.5),(131,.4)],1.5,1.6),.16); buzz(377.2); buzz(378.6); buzz(379.0); [buzz(379.8+i*.18,.15,.10) for i in range(26)]; whoosh(383.3,.5,.14,.5); put(383.95,ring([(1700,.3),(2600,.2)],.4,8),.08); put(383.95,thud(300,120,.12,25),.3)
[pop(384.5+i*.16,420+i*22,.06,R.uniform(-.7,.7)) for i in range(18)]; tada(388.15,.03); put(391.4,nz(1.3,2500,7000,lambda t:.5+.4*np.sign(sin(t*160))),.05); sadq(393.2,.03); crowd(394.4,401.9,.13); laughs(394.5,401,8,.012); [put(399.8+i*.28,nz(.12,900,4800,lambda t:E(-t*28)),.16) for i in range(6)]
crowd(401.9,404.4,.12,250,1500); [put(402.1+i*.36,thud(130,60,.16,16),.22) for i in range(6)]; [whoosh(404.6+i*.25,.2,.05,R.uniform(-.6,.6)) for i in range(8)]; rustle(407.4,408.0,.06); crowd(407.3,413.2,.05,200,900); put(413.2,nz(1.4,300,1800,lambda t:(1-t/1.4)),.12); gust(413.6,424,.05); swell(414.9,417.0,.2)
put(417.0,nz(1.1,60,500,lambda t:sin(pi*t/1.1)**.7),.28); [step1(418.3+i*.42,.2) for i in range(3)]; ding(421.5,2637,.06); put(422.5,ring([(65,.7),(98,.4),(104,.3)],2.0,1.6),.3); [blip(424.2+i*.12,1200+i*70,.03,.06) for i in range(9)]; [put(425.6+i*.1,nz(.05,1200,6000,lambda t:E(-t*60)),.09) for i in range(8)]; [pop(427.0+i*.2,360+i*20,.05,R.uniform(-.7,.7)) for i in range(16)]
put(430.9,ring([(62,.6),(93,.4)],3,.9),.18); ding(438.8,392,.05); swell(440.5,443.6,.2); boom(443.75,.35); [buzz(445.8+i*.28,.14,.06) for i in range(12)]; heart(446,453.7,.32,.8); put(454.35,thud(210,60,.4,9),.7); put(454.35,nz(.18,300,4000,lambda t:E(-t*26)),.4)
crick(455.4,461.5,.012); [put(458.8+i*.7,nz(.03,2500,8000,lambda t:E(-t*180)),.05) for i in range(4)]; put(461.6,nz(1.4,200,1400,lambda t:sin(pi*t/1.4)**2),.16); whoosh(466.9,.3,.09); steps(np.arange(468.5,473.6,.17),.11); voice(469.3,.5,190,.05); voice(471.2,.5,175,.05); boing(472.4,300,.07); [boing(474.1+i*.52,320,.06) for i in range(6)]
pop(478.1,420,.12); pop(479.4,420,.12); put(481.4,thud(500,200,.12,22),.2); [put(484.4+i*.55,ring([(196,.4),(294,.3),(392,.3)],.8,4),.09) for i in range(2)]; [pop(486.2+i*.4,460,.07) for i in range(4)]; pop(492.0,620,.10); pop(494.6,330,.10); pop(500.5,520,.10); put(503.4,nz(.05,1200,6000,lambda t:E(-t*90)),.4); put(503.4,thud(600,260,.06,45),.3)
shim(511.0,1,.03); put(513.4,nz(.07,1500,6000,lambda t:E(-t*50)),.3); put(514.3,thud(260,120,.12,24),.4); [put(g,thud(110,55,.18,18),.24) for g in np.arange(515.5,522.7,.52)]; put(518.3,ring([(294,.4),(440,.3),(587,.2)],1.0,3.5),.10); steps(np.arange(522.9,525,.2),.12); [put(wv(247,k)-.02,thud(520,300,.08,32),.4) for k in(2,3,4)]; [put(wv(247,k)-.02,nz(.04,1500,6000,lambda t:E(-t*110)),.2) for k in(2,3,4)]
water(527.8,551.5,.03); fire(529.6,546.5,.05); whoosh(529.7,.3,.1); put(531.5,thud(120,50,.5,8),.4); heart(534.6,546.4,.22,1.05); boom(548.9,.6); put(550.2,ring([(147,.5),(220,.3),(311,.2)],1.6,2),.14); put(551.7,ring([(55,.7),(82,.4)],3,.8),.3); boom(553.2,.3)
crick(555.9,575,.008); steps(np.arange(557.9,559,.33),.10); steps(np.arange(559.2,560.6,.33),.09); put(564.75,nz(.05,1200,6000,lambda t:E(-t*90)),.4); put(564.75,thud(600,260,.06,45),.3); shim(568.6,1.4,.03); put(574.2,nz(.1,900,4000,lambda t:E(-t*40)),.1); put(577.7,thud(170,70,.25,12),.4); put(578.4,thud(170,70,.25,12),.3); rustle(581.9,582.7,.07); put(584.4,nz(.15,400,2500,lambda t:E(-t*28)),.2)
[blip(585.55+i*.24,1760,.05,.16) for i in range(5)]; [chirp(585.9+i*.8,3300,.022,(-1)**i*.5) for i in range(5)]; rustle(588,589,.05); whoosh(589.2,.3,.12); put(589.35,ring([(147,.5),(155,.4)],1.6,2),.16); pop(590.9,520,.12); [put(593.4+i*.27,thud(260,150,.09,28),.6) for i in range(3)]; [put(593.4+i*.27,nz(.03,700,3500,lambda t:E(-t*120)),.35) for i in range(3)]; put(594.6,nz(.5,200,900,lambda t:sin(pi*t/.5)),.07)
shim(600.8,1.8,.045); shim(603.3,1.2,.03); boom(608.0,.2); rustle(608,608.5,.08); ding(613.9,784,.10); ding(614.4,1175,.10); shim(616.9,1.2,.05)
# Khatam
[put(618.25+i*.07,ring([(1568+i*180,.3)],.4,8),.05) for i in range(8)]; pop(618.3,820,.14); pop(619.4,700,.08); [voice(627.2+i*.32,.26,760-i*30,.05) for i in range(6)]; [blip(627.4+i*.21,1400+300*(i%2),.02,.07) for i in range(8)]; tada(630.8,.045); pop(633.2,600,.09); pop(641.3,560,.07)
[blip(643.7+i*.16,700+i*60,.06,.08) for i in range(8)]; put(645.9,ring([(587,.4),(784,.3),(988,.2)],1.0,4),.10); [put(648.95+i*.22,nz(.08,1500,8000,lambda t:E(-t*20)),.12) for i in range(8)]; boom(650.8,.3); crowd(651,663.4,.09); [put(656.2+i*.45,nz(.5,120,2500,lambda t:E(-t*7)),.14,(-1)**i*.6) for i in range(4)]; swell(659.8,661.3,.15); shim(659.9,1.2,.04); boom(661.4,.35); crowd(663.2,669,.2); steps(np.arange(663.5,668.9,.11),.08); scream(663.5,668.8,10,.010)
rustle(669.2,669.9,.10); [put(670.7+i*.13,ring([(2900+300*(i%3),.3),(4100,.2)],.3,12),.07) for i in range(8)]; [put(673.4+i*.5,ring([(3100,.3),(4300,.2)],.2,14),.03) for i in range(4)]; pop(676.0,480,.12)
t=T(1.8); put(679.35,bp(np.sign(sin(2*pi*np.cumsum(70+60*t)/sr)),60,700)*np.minimum(1,t*6)*np.minimum(1,(1.8-t)*5),.14); put(679.5,nz(.5,1500,4000,lambda t:sin(pi*t/.5)),.10); put(680.5,nz(.5,1500,4000,lambda t:sin(pi*t/.5)),.10,.4)
[put(681.3+i*.3,nz(.2,1200,5000,lambda t:sin(pi*t/.2)**2),.07) for i in range(4)]; crowd(681.1,694.1,.04,200,900); sadq(682.55,.025); [put(683.7+i*.13,nz(.1,1200,5500,lambda t:sin(pi*t/.1)**2),.11) for i in range(16)]; [put(686.2+i*.7,nz(.05,3000,9000,lambda t:E(-t*60)),.14,(-1)**i*.6) for i in range(5)]; crick(691.3,694,.012); gust(691.3,694,.03)
laughs(694.1,696.0,46,.032); crowd(694.1,699.1,.24); scream(696,699,12,.010); groan(695.9,3.2,52,.24); put(699.95,nz(.3,400,5000,lambda t:E(-t*14)),.3); boom(700.35,.6); put(700.35,nz(.7,200,5000,lambda t:E(-t*8)),.3); groan(700.9,1.0,60,.22); scream(700.5,703.9,18,.018); crowd(700.4,704,.26,400,3000)
put(702.05,ring([(620,.5),(1130,.3),(1700,.2)],.6,8),.14); steps(np.arange(702.2,703.8,.14),.2,.5); [put(704.15+i*.21,ring([(700+(i%3)*90,.4),(1250,.3)],.25,14),.09*(1-i*.03),-.6+i*.05) for i in range(12)]; put(706.75,ring([(1046,.5),(2093,.2)],.7,7),.14); crowd(704,713.3,.05,250,1200); [put(709.7+i*.31,nz(.2,900,4500,lambda t:sin(pi*t/.2)**2),.10) for i in range(6)]; swell(712.2,713.4,.3)
boom(713.4,1.0); put(713.4,nz(1.0,50,2800,lambda t:E(-t*4)),.5); tada(714.0,.04); put(715.4,thud(140,40,.8,5),.4); crowd(715.4,723.9,.18,400,3200); scream(716.5,723,60,.020); steps(np.arange(716.7,721.4,.09),.09)
t=T(.7); put(721.75,(sin(2*pi*(150*t)+9*sin(2*pi*19*t)*E(-t*5))+.5*sin(2*pi*303*t))*E(-t*5),.24); put(721.75,nz(.25,700,6000,lambda t:E(-t*18)),.4); groan(721.9,1.4,56,.2); crowd(723.9,743,.05,250,1100); put(725.8,nz(1.6,200,1800,lambda t:sin(pi*t/1.6)**1.5),.20); [ding(728.0+i*.12,784+i*130,.05) for i in range(3)]; [put(728.5+i*.16,thud(500,180,.12,24),.14) for i in range(2)]
groan(735.5,1.6,48,.10); heart(737.2,745,.24,1.0); groan(741.6,1.5,50,.10); put(745.3,nz(.02,2000,8000,lambda t:E(-t*180)),.2)
[ding(746.4+i*.21*(1-.01*i),(1319,1568,1760,2093,2349,2637)[i%6],.018) for i in range(26)]; pop(757.9,560,.10); whoosh(758.5,.25,.09); pop(758.7,480,.12); whoosh(760.4,.25,.09); pop(760.6,520,.12); put(760.7,nz(.04,1500,7000,lambda t:E(-t*80)),.2); put(762.9,nz(.4,300,2000,lambda t:sin(pi*t/.4)),.08); [pop(766.1+i*.045,420+i*28,.05,R.uniform(-.6,.6)) for i in range(15)]
[blip(767.9+i*.12,988+i*220,.07,.14) for i in range(3)]; boom(768.9,.3); crowd(768.7,769.8,.2,400,2800); put(769.8,nz(1.4,300,2200,lambda t:E(-t*2.6)),.18); [buzz(770.5+R.uniform(0,1.4),.2,.05) for _ in range(9)]; gust(771,797,.03)
for i in range(46): put(775.8+(i/46)**1.6*2.2,nz(.02,2500,8000,lambda t:E(-t*190)),.14,R.uniform(-.8,.8))
shim(777.7,2.2,.05); [put(782.3+i*.17,thud(130,70,.15,18),.2) for i in range(3)]; put(787.9-1.6,nz(.05,900,4000,lambda t:E(-t*60)),.14)
for g in np.arange(787.8,799.4,.56): steps([g,g+.05,g+.11],.05)
[put(791.0+i*.4,nz(.1,900,4800,lambda t:E(-t*28)),.10) for i in range(4)]; groan(797.9,1.6,50,.34); boom(799.6,.5); groan(799.9,1.1,64,.16); put(799.64,nz(.5,200,4000,lambda t:E(-t*9)),.18); gust(800.8,805,.05); [put(w,thud(210,80,.18,15),.45) for w in(802.1,803.25,804.2)]; [ding(w,988,.06) for w in(802.1,803.25,804.2)]; steps(np.arange(805.5,808.8,.42),.13)
t=T(.5); put(808.35,bp(np.sign(sin(2*pi*np.cumsum(620+260*sin(pi*t/.5))/sr)),700,3200)*sin(pi*t/.5)**.7,.06); boom(809.35,1.0); put(809.35,nz(1.6,40,2600,lambda t:E(-t*2.6)),.6); put(809.95,nz(1.8,300,5000,lambda t:E(-t*2.4)),.35)
# the river
water(810.5,883.3,.035); crick(811,833,.009); crowd(822.8,826.2,.05,250,1100); shim(832.8,2.2,.05); put(832.9,ring([(294,.4),(440,.3),(587,.3),(880,.2)],3,.9),.10); fire(836.8,865,.03); steps(np.arange(838.4,840.2,.24),.10); [put(854.4+i*.52,nz(.2,1200,5000,lambda t:sin(pi*t/.2)**2),.06) for i in range(4)]; put(856.05,ring([(131,.5),(139,.4)],.9,4),.14); shim(859.7,1.6,.04)
put(867.45,thud(240,70,.3,10),.55); put(867.45,ring([(420,.4),(630,.3)],.5,8),.12); shim(872,1.4,.025); put(882.55,nz(.05,900,4000,lambda t:E(-t*70)),.12)
water(886.4,925,.03); crick(887,924,.007); put(887.0,thud(95,38,.7,6),.6); put(887.0,nz(.6,80,700,lambda t:E(-t*7)),.25); put(892.2,nz(.15,300,2000,lambda t:E(-t*20)),.12); rustle(896.3,897.6,.05); pop(900.4,560,.08)
shim(902.5,2.4,.06); swell(901.9,902.6,.12); put(902.6,ring([(392,.4),(494,.3),(587,.3),(784,.2)],3,.9),.12); put(907.0,thud(110,45,.5,8),.6); put(907.0,nz(.3,100,900,lambda t:E(-t*12)),.25); tada(907.9,.035); put(912.0,nz(.1,1800,7000,lambda t:E(-t*30)),.2); pop(913.9,520,.12); ding(916,784,.06); [put(919.3+i*.07,thud(330-i*6,150,.08,28),.16) for i in range(15)]; pop(923.6,600,.08)
put(926.5,nz(.05,1200,6000,lambda t:E(-t*90)),.4); put(926.5,thud(600,260,.06,45),.3)
# a week later
whoosh(927.3,.25,.12); pop(927.5,640,.12); [chirp(g,f,.022,p) for g,f,p in((928.4,3300,-.5),(929.2,3700,.5),(935.4,3400,-.4),(939,3600,.5),(951.6,3300,.4))]
t=T(4.3); put(929.95,bp(np.sign(sin(2*pi*np.cumsum(62+18*sin(t*3)+8*t)/sr)),60,600)*np.minimum(1,t*5)*np.minimum(1,(4.3-t)*5),.10); [put(g,nz(.55,1500,4200,lambda t:sin(pi*t/.55)),.13,p) for g,p in((931.1,-.4),(932.2,.4),(933.3,-.2))]; put(932.0,ring([(415,.5),(523,.5)],.35,3),.10); put(932.5,ring([(415,.5),(523,.5)],.5,3),.10)
[blip(934.6+i*.15,1175+i*150,.04,.1) for i in range(3)]; pop(939.0,620,.12); ding(940.2,1319,.08); pop(941.3,420,.10); [put(942.2+i*.85,(lambda t:sin(2*pi*1050*t)*np.minimum(1,t*80)*np.minimum(1,(.42-t)*80))(T(.42)),.045,.3) for i in range(3)]; t=T(3); put(941.8,bp(np.sign(sin(2*pi*58*t)),50,420)*np.minimum(1,t*3)*np.minimum(1,(3-t)*4),.10)
laughs(945.1,946.3,3,.03); put(947.8,ring([(700,.4),(1250,.2)],.4,9),.10); [snore(g,.12) for g in(948.85,)]; put(950.0,ring([(110,.5),(116,.4)],2.2,1.2),.16); laughs(951.4,952.6,3,.02); snore(952.75,.12); put(953.95,ring([(82,.6),(87,.5)],5,.5),.18); put(956.8,ring([(55,.7),(58,.5)],3.5,.7),.17); heart(957.9,960.2,.26,.8)
t=T(.9); put(958.35,bp(np.sign(sin(2*pi*np.cumsum(240+130*t+30*sin(t*40))/sr)),300,2400)*sin(pi*t/.9)**.6,.09); put(958.5,ring([(1480,.3),(2217,.2)],1.2,4),.04); put(959.05,ring([(65,.7),(69,.6),(98,.3)],1.6,1.5),.38)
# ---------- score, third part
def tense(a,b,q=1,bpm=112,tr=0):
    h=30/bpm; g=a; i=0
    while g<b-.12: bass(g,m((38 if (i//8)%2==0 else 36)+tr),.13*q,.28); tick(g+h/2,.02*q); g+=h; i+=1
    pad(a,b,[m(38+tr),m(45+tr),m(51+tr)],.018*q)
def warm(a,b,q=1,tr=0):                         # open and hopeful
    C=[(48,[64,67,72]),(43,[62,67,71]),(45,[60,64,69]),(41,[60,65,69])]; g=a; i=0
    while g<b-.6:
        c,n=C[i%4]; e=min(b,g+2.8); pad(g,e,[m(x+tr) for x in(c,*n)],.017*q); bass(g,m(c-12+tr),.10*q,1.2)
        for j,x in enumerate((n[0],n[1],n[2],n[1]+12,n[2],n[1],n[0]+12,n[1])):
            if g+j*.35<b-.3: pluck(g+j*.35,m(x+12+tr),.030*q,1.0,4)
        g+=2.8; i+=1
dreamy=lambda a,b,q=1:warm(a,b,q,-2)
dreamy(322.4,333.2,.8); warm(342.4,350.0,.9); pad(350.1,357.0,[m(38),m(45),m(53)],.024); [pluck(350.3+i*.8,m(x),.03,1.2,3) for i,x in enumerate((74,77,81,77,74,72,70))]; tune(357.3,364.0,.7,100,2); sneak(364.2,366.6,.9,100); tense(366.7,370.2,1,126); sad(372.7,376.8,.9); sneak(377.0,379.6,.9,120,2); tense(379.7,384.4,.8,140,3); tune(384.6,394.3,.75,120,4); march(394.5,401.8,.55); tense(404.5,407.3,.8,120); sneak(407.4,413.2,.9,80)
pad(413.2,424.0,[m(33),m(40),m(45),m(51)],.030); sneak(417,430.8,1.0,84,-5); pad(424.0,445.5,[m(33),m(40),m(48)],.020); sneak(431,443.6,.6,72,-7); sad(445.7,453.8,.9,-2); sad(455.4,461.4,.8)
sad(551.7,563.6,.9); sad(565.4,571.4,.7); warm(571.5,585.4,.75); tune(585.6,588.9,.7,96); pad(589.0,597,[m(38),m(44),m(50)],.028); sneak(590.6,600.6,.8,88); pad(600.8,608,[m(50),m(57),m(62),m(69)],.018)
tune(618.3,627.0,.7,112,5); sad(627.0,629.6,.6,5); warm(629.7,634.9,.8,2); tune(635.0,643.3,.65,108,5); tense(643.6,649,.7,108); march(649.0,659.7,.7); pad(659.8,663.4,[m(33),m(45),m(52),m(57)],.032); tense(663.5,673.0,1,132); tune(673.2,679.3,.7,104); march(679.4,681.0,.8); sneak(681.2,691.2,.95,92); tune(694.2,695.7,.6,120,3); tense(695.8,700.3,1.1,138); tense(701.5,704.0,1.1,152,2)
pad(704.1,713.3,[m(38),m(45),m(50)],.022); tense(715.4,724.3,1.1,140); sad(724.4,745.0,1.0); pad(746.0,752,[m(50),m(57),m(62),m(66)],.024); tense(752.0,757.6,.6,104,2); tense(757.7,768.7,.95,120,2); pad(768.9,775.3,[m(38),m(45),m(50)],.022); warm(775.4,797.8,1.1); [ney(781+i*8,[(76,1.2),(79,.8),(81,1.6),(79,.6),(76,1.2),(74,1.6)],.022) for i in range(2)]; tense(798,805.3,1,96); tense(805.4,809.3,.8,104,2)
warm(812,822.7,.9,-2); tune(822.9,829.3,.7,108,2); sad(829.4,832.7,.7); warm(832.7,835.2,.7,2)
sad(886.5,894.5,.9); warm(894.6,901.6,.7,-3); warm(902.5,909.5,1.25); sad(909.6,911.4,.6); warm(911.5,924.9,.95,0); tune(927.4,944.9,.9,112,2); tune(945.0,948.7,.8,112,2); pad(953.0,958.2,[m(38),m(39),m(45)],.022)
# ---------- voice, room, duck, master
raw=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-t',str(END-.35),'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout; v=np.frombuffer(raw,np.float32).astype(float); v=v[:int((END-.35)*sr)]; vo=np.zeros(N); i=int(OFF*sr); vo[i:i+len(v)]=v[:N-i]
k=np.zeros(int(.35*sr)); q=R.standard_normal(len(k))*E(-np.arange(len(k))/sr*13); wet=np.stack([oaconvolve(fx[:,c],np.roll(q,c*431))[:N] for c in(0,1)],1); fx+=wet*.012
from scipy.ndimage import uniform_filter1d as uf; env=np.sqrt(np.maximum(0,uf(vo**2,2400))); a=np.clip(env/(.25*np.percentile(env[env>1e-3],80)),0,1); w=4800; a=uf(a,w)
rms=np.sqrt(np.mean(vo[np.abs(vo)>.01]**2)); vo*=.17/rms
mu+=np.stack([oaconvolve(mu[:,c],np.roll(q,c*733))[:N] for c in(0,1)],1)*.010
if len(sys.argv)>3: [wavfile.write(sys.argv[3]+n,sr,np.asarray(x,np.float32)) for n,x in(('vo.wav',vo),('fx.wav',fx),('mu.wav',mu))]
mix=vo[:,None]+fx*(.95-.42*a)[:,None]+mu*(1.25-.62*a)[:,None]
mix[-int(.9*sr):]*=np.linspace(1,0,int(.9*sr))[:,None]
wavfile.write(sys.argv[2]+'.raw.wav',sr,(np.tanh(mix*1.0)*32767*.9).astype(np.int16))
af='loudnorm=I=-14.6:TP=-1.8:LRA=11'
subprocess.run(['ffmpeg','-y','-v','error','-i',sys.argv[2]+'.raw.wav','-af',af+',aresample=48000','-c:a','pcm_s16le',sys.argv[2]],check=True)
import os; os.remove(sys.argv[2]+'.raw.wav')
x=wavfile.read(sys.argv[2])[1]/32768; print('dur',len(x)/sr,'vo rms vs fx/mu',.17,np.sqrt((fx**2).mean()),np.sqrt((mu**2).mean()))
