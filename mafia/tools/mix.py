"""Soundtrack: voice-over + synthesised effects (cued by src/film.mjs) + original score. usage: python3 tools/mix.py <voiceover> <out.wav>"""
import json,os,sys
D=os.path.dirname(os.path.abspath(__file__)); exec(open(D+'/synth.py').read())
from scipy.ndimage import uniform_filter1d as uf
cues=json.load(open(D+'/../src/events.json'))   # node tools/sfx.mjs > src/events.json
def vio(g,ns,v=.05):                              # a tiny pathetic violin
    d=sum(x for _,x in ns); t=T(d); f=np.concatenate([np.full(int(x*sr),float(n)) for n,x in ns]); f=np.pad(f,(0,len(t)),'edge')[:len(t)]; w=int(.07*sr); f=np.convolve(np.pad(f,w,'edge'),np.ones(w)/w,'same')[w:-w]
    p=np.cumsum(m(f+.32*sin(2*pi*5.8*t)*np.minimum(1,t*4)))/sr; put(g,bp(saw(1,p,16),350,4200)*np.minimum(1,t*9)*np.minimum(1,(d-t)*6),v,.1)
def trom(g,ns=((58,.22),(57,.22),(56,.22),(55,.7)),v=.07):
    for i,(n,d) in enumerate(ns): t=T(d); f=m(n)*(1+(.025*sin(2*pi*6*t) if i==len(ns)-1 else 0)-.03*np.maximum(0,.05-t)*20); put(g,bp(saw(1,np.cumsum(f)/sr,16),130,1500)*(.6+.4*np.minimum(1,t*12))*np.minimum(1,t*40)*np.minimum(1,(d-t)*14),v); g+=d
def burp(g,d=.35,f=95,v=.35): t=T(d); p=np.cumsum(f*(1-.35*t/d+.08*sin(2*pi*13*t)+.1*R.standard_normal(len(t))))/sr; x=saw(1,p,20); put(g,(bp(x,140,520)+.7*bp(x,600,1100))*(.55+.45*sin(2*pi*27*t))*np.minimum(1,t*40)*np.minimum(1,(d-t)*12),v)
def squeak(g,v=.05,f=900): slide(g,f,f*1.7,.16,v); slide(g+.17,f*1.6,f,.12,v*.7)
def guitar(g,v=.1): t=T(1.1); x=np.tanh(3*sum(saw(m(n)*(1+.0015*i),t,14) for i,n in enumerate((45,52,57,61)))); put(g,bp(x,120,3200)*E(-t*2.6),v)
def cashreg(g,v=1): tickt(g,.12*v,1500); put(g+.05,ring([(2093,.5),(2637,.4),(4186,.2)],.9,5),.10*v); clay(g+.06,.05*v)
def gulpf(g,v=.12): slide(g,320,150,.12,v); pop(g+.13,240,v)
def dn(g,v=.1): [put(g+i*.13,ring([(f,.6),(f*2,.2)],.8,6),v) for i,f in enumerate((784,587))]
def crunchf(g,v=.3): [put(g+i*.045,nz(.05,900,6500,lambda t:E(-t*60)),v*(1-.2*i)) for i in range(4)]
def shut(g): put(g,nz(.05,1500,9000,lambda t:E(-t*70)),.3); put(g+.09,nz(.06,900,6000,lambda t:E(-t*60)),.2); flash(g)
def flash(g): put(g,nz(.5,2000,12000,lambda t:E(-t*9)),.07)
def hbeat(g,v=.55): put(g,thud(88,44,.2,18),v); put(g+.19,thud(74,40,.2,18),v*.65)
def drum(g,d,v=.10):
    for x in np.arange(0,d,.047): put(g+x,nz(.05,220,5200,lambda t:E(-t*50)),v*(.45+.55*x/d)*R.uniform(.8,1.1),R.uniform(-.2,.2))
FX=dict(drumroll=lambda g,a:(drum(g,a or 1.9),crash(g+(a or 1.9)+.02,.10),brass(g+(a or 1.9)+.02,(60,64,67,72),.35,.05)),cloth=lambda g,a:whoosh(g,.22,.2,0,700,6000),boing2=lambda g,a:boing(g,330,.09*(a or 1)),boing=lambda g,a:boing(g,240,.13),whoosh=lambda g,a:whoosh(g-.05,.3,.3*(a or .7)),
 glass=lambda g,a:ding(g,2100,.05,.6),squeak=lambda g,a:squeak(g,.055*(a or 1)),shake=lambda g,a:[(bag(g+i*.078,.13,(-1)**i*.3),clay(g+i*.078,.05)) for i in range(8)],flutter=lambda g,a:[flap(g+i*.06,.12) for i in range(8)],tink=lambda g,a:clay(g,.16*(a or 1)),cricket=lambda g,a:crickets(g,g+.7,.03),cricketS=lambda g,a:crickets(g,g+.4,.014),
 tick=lambda g,a:tickt(g,.16,1300),ding=lambda g,a:(ding(g,1047,.10),ding(g+.07,1568,.08)),dingsad=lambda g,a:dn(g),paper=lambda g,a:whoosh(g,.2,.2,0,1500,9000),pen=lambda g,a:scrib(g,g+.16,.10),stamp=lambda g,a:(stampfx(g,.55),slam(g,.2)),pop=lambda g,a:pop(g,520,.17),sparkle=lambda g,a:shim(g,.7,.05),
 pfft=lambda g,a:(put(g,nz(.28,900,7000,lambda t:E(-t*14)),.2),slide(g+.2,700,380,.35,.03)),step=lambda g,a:step(g,.2),stepS=lambda g,a:(step(g,.42),put(g,thud(70,38,.3,10),.35)),yoink=lambda g,a:(slide(g,420,1300,.12,.09),pop(g+.12,700,.1)),birds=lambda g,a:[slide(g+x,f,f*1.25,.07,.022) for x,f in((0,2600),(.12,3000),(.3,2500),(.42,3100),(.8,2700),(.92,2900))],
 kaching=lambda g,a:cashreg(g),scratch=lambda g,a:(put(g,nz(.10,500,5000,lambda t:sin(pi*t/.10)),.35),put(g+.11,nz(.24,300,3800,lambda t:sin(pi*t/.24)*(.6+.4*sin(t*300))),.4),slide(g+.1,900,150,.25,.08)),thunder=lambda g,a:thunder(g,.45),fall=lambda g,a:slide(g,1500,260,.36,.06),thud=lambda g,a:(boom(g,.6),slam(g,.25)),roar=lambda g,a:(roar(g,.95,.32),rumble(g,g+1,.2)),
 chomp=lambda g,a:(knock(g,.35),crunchf(g+.03,.22)),hero=lambda g,a:(boom(g,.4),swell(g+1.6,g+3.2,.14)),flash=lambda g,a:(flash(g),),burpS=lambda g,a:burp(g,.24,190,.28),burpL=lambda g,a:burp(g,.62,78,.5),plate=lambda g,a:clay(g,.22),pat=lambda g,a:put(g,thud(130,80,.1,30),.4),rimshot=lambda g,a:(slam(g-.0,.12),put(g+.30,thud(190,120,.12,24),.35),put(g+.42,thud(150,95,.12,24),.35),crash(g+.58,.13)),
 guitar=lambda g,a:guitar(g,.13),camera=lambda g,a:shut(g),dark=lambda g,a:(low(g,g+2.6,[33,39],.09),swell(g,g+1.2,.1)),crunch=lambda g,a:crunchf(g,.34),gasp=lambda g,a:put(g,nz(.3,900,4200,lambda t:(t/.3)**1.2),.16),stab=lambda g,a:([vio(g+i*.12,((93-i%2,.11),),.05) for i in range(4)],boom(g,.4)),heart=lambda g,a:hbeat(g),music_box=lambda g,a:None,gulp=lambda g,a:gulpf(g,.14),
 sadtrom=lambda g,a:trom(g),busdoor=lambda g,a:(steam(g,g+.35,.10),slam(g+.4,.12)),count=lambda g,k:pop(g,m(60+[0,2,4,5,7,9,11,12,14,16,17][int(k or 0)%11]),.16),horn=lambda g,a:(horn(g,.10),horn(g+.2,.10)),busgo=lambda g,a:motor(g,g+3.9,.05),shopbell=lambda g,a:(bell(g,1760,.07),bell(g+.16,1397,.05)),blinkS=lambda g,a:(tickt(g,.09,900),tickt(g+.18,.09,900)),
 clank=lambda g,a:(slam(g,.2),clay(g,.2)),beeps=lambda g,a:[tickt(g+i*.08,.10,1800+90*i) for i in range(6)],violin=lambda g,a:vio(g,((76,.32),(74,.32),(72,.3),(71,.55)),.045),knock=lambda g,a:knock(g,.4),tada=lambda g,a:(brass(g,(60,64,67),.14,.05),brass(g+.16,(65,69,72),.5,.05)),laughsad=lambda g,a:[pop(g+i*.11,700-90*i,.07) for i in range(3)],click=lambda g,a:(tickt(g,.3,1700),ding(g+.05,1568,.07)),
 rattle=lambda g,a:[clay(g+i*.055,.07) for i in range(19)],slide=lambda g,a:slide(g,1200,240,.34,.09))
def yawn(g,d=1.3,v=.14): t=T(d); f=np.interp(t/d,[0,.35,1],[250,390,150]); x=saw(1,np.cumsum(f*(1+.01*sin(2*pi*5*t)))/sr,14); put(g,(bp(x,350,950)+.35*bp(x,1000,2200)*np.interp(t/d,[0,.4,1],[.2,1,.1])+.12*nz(d,900,4000,lambda t:1+0*t))*sin(pi*np.minimum(1,t/d))**.7,v)
def laugh(g,n=7,f=300,v=.07):
    for i in range(n): d=.11; t=T(d); x=saw(1,np.cumsum(f*(1.15-.25*t/d)*(1-.02*i)+0*t)/sr,10); put(g+i*.15,bp(x,500,1900)*sin(pi*t/d),v*(1-.07*i),(-1)**i*.2)
def rainf(a,b,v=.05): put(a,nz(b-a,1500,9000,lambda t:np.minimum(1,t*3)*np.minimum(1,(b-a-t)*2)),v)
def applause(g,d=1.9,v=.16):
    for x in np.arange(0,d,.021): put(g+x+R.uniform(0,.02),nz(.05,700,4500,lambda t:E(-t*70)),v*R.uniform(.3,1)*np.interp(x,[0,.3,d],[.4,1,.3]),R.uniform(-.7,.7))
def beep(g,v=.10): t=T(.22); put(g,(sin(2*pi*1320*t)+.3*np.sign(sin(2*pi*1320*t)))*np.minimum(1,t*200)*np.minimum(1,(.22-t)*60),v)
def wingf(g,v=.3): put(g,nz(.38,120,1400,lambda t:sin(pi*t/.38)**2),v); put(g+.05,thud(120,55,.25,12),v*.7)
def bongf(g): put(g,ring([(196,.6),(392,.3),(588,.2),(823,.12)],2.4,1.8),.22); put(g,nz(.04,500,3000,lambda t:E(-t*80)),.12)
FX.update(corkS=lambda g,a:(slide(g,300,900,.07,.12),pop(g+.05,480,.24),put(g+.05,thud(240,120,.09,30),.25)),zip=lambda g,a:(slide(g,500,1500,.24,.03),put(g,nz(.26,1800,7000,lambda t:(np.sign(sin(2*pi*(60*t+120*t*t)))>0)*np.minimum(1,t*40)),.17)),march=lambda g,a:(step(g,.16,-.3),step(g+.03,.12,.3),step(g+.06,.10,0)),beepS=lambda g,a:beep(g),
 steamS=lambda g,a:steam(g,g+.5,.09),drip=lambda g,a:drip(g,.14),yawnS=lambda g,a:yawn(g),yawnL=lambda g,a:yawn(g,3.2,.17),scratchS=lambda g,a:[scrib(g+i*.12,g+i*.12+.09,.13) for i in range(4)],creakS=lambda g,a:put(g,bp(saw(1,np.cumsum(90+60*sin(T(.7)*5)+30*np.sign(sin(T(.7)*140)))/sr,16),300,1800)*sin(pi*T(.7)/.7),.06),musicbox=lambda g,a:[cel(g+i*.17,n,.06) for i,n in enumerate((76,81,85,88))],
 gaspS=lambda g,a:put(g,nz(.34,800,4200,lambda t:(t/.34)**1.2),.2),fireS=lambda g,a:(poof(g,.25),fire(g,g+1.6,.10)),wingS=lambda g,a:wingf(g,.2),wingL=lambda g,a:(wingf(g,.5),whoosh(g-.05,.4,.3,0,150,1500)),scrubS=lambda g,a:[scrib(g+i*.12,g+i*.12+.1,.12) for i in range(4)],croak=lambda g,a:burp(g,.4,70,.3),windS=lambda g,a:put(g,nz(1.8,250,1300,lambda t:sin(pi*t/1.8)*(.7+.3*sin(t*5))),.13),rainS=lambda g,a:rainf(g,g+1.6,.05),
 bong=lambda g,a:bongf(g),rustle=lambda g,a:[whoosh(g+i*.09,.12,.12,(-1)**i*.4,1200,7000) for i in range(4)],choirS=lambda g,a:choir(g,g+1.8,[60,64,67,72],.05),crowdS=lambda g,a:(crowd(g,g+1.4,.09),applause(g,1.2,.06)),laughC=lambda g,a:[laugh(g+x,7,f,.06) for x,f in((0,300),(.05,210),(.09,390),(.14,260))],bark=lambda g,a:(put(g,bp(saw(1,np.cumsum(np.linspace(420,230,int(.13*sr)))/sr,16),400,2200)*sin(pi*T(.13)/.13)**.5,.22)),poofS=lambda g,a:poof(g,.28),bonk=lambda g,a:(knock(g,.4),boing(g+.03,300,.08)),
 babyS=lambda g,a:(laugh(g,4,620,.05)),sadS=lambda g,a:vio(g,((74,.4),(72,.4),(69,.8)),.035),applause=lambda g,a:applause(g),drumB=lambda g,a:(boom(g,.6),slam(g,.25)),clapS=lambda g,a:clap(g,.45),rollS=lambda g,a:[put(g+i*.17,thud(130,80,.09,26),.22) for i in range(8)],screamS=lambda g,a:[scream(g+x,.8,f,.045,9) for x,f in((0,700),(.08,520),(.15,880))],thunderS=lambda g,a:thunder(g,.28),zap=lambda g,a:buzz(g,.3,.10),
 planeS=lambda g,a:(slide(g,900,420,1.0,.03),put(g,nz(1.1,200,1800,lambda t:sin(pi*t/1.1)),.16)),waveS=lambda g,a:put(g,nz(2.2,300,3500,lambda t:sin(pi*t/2.2)**2),.10),whistleS=lambda g,a:[slide(g+x,f,f*1.12,.2,.035) for x,f in((0,1200),(.25,1500),(.5,1340),(.8,1700))],rooster=lambda g,a:[put(g+x,bp(saw(1,np.cumsum(np.linspace(f,f2,int(d*sr)))/sr,14),700,3200)*sin(pi*T(d)[:int(d*sr)]/d)**.5,.06) for x,d,f,f2 in((0,.13,520,640),(.16,.13,640,700),(.32,.5,820,520))],
 motorS=lambda g,a:motor(g,g+1.3,.10),sniffS=lambda g,a:[put(g+i*.3,nz(.16,1200,5200,lambda t:sin(pi*t/.16)),.11) for i in range(2)],fallS=lambda g,a:slide(g,900,240,1.8,.03),drumrollS=lambda g,a:drum(g,2.2,.07))
# ---- this film: ships, aliens, a returns desk
def ufo(g,d=3,v=.07): t=T(d); w=np.minimum(1,t*3)*np.minimum(1,(d-t)*2); put(g,sum(sin(2*pi*np.cumsum(f*(1+.02*sin(2*pi*5*t+i)))/sr) for i,f in enumerate((220,277,330,440)))*w*(.7+.3*sin(2*pi*7*t)),v*.5)
def klaxon(g,v=.07): t=T(.55); f=np.where(t<.27,620,470); put(g,bp(saw(1,np.cumsum(f)/sr,10),350,2400)*np.minimum(1,t*60)*np.minimum(1,(.55-t)*30),v)
def powr(g,a,b,d,v=.13): t=T(d); f=a*(b/a)**(t/d); put(g,bp(saw(1,np.cumsum(f)/sr,12),60,1800)*np.minimum(1,t*20)*np.minimum(1,(d-t)*5),v)
def sqk(g,a,b,d,v=.05): t=T(d); f=a+(b-a)*sin(pi*t/d*.8)+30*np.sign(sin(t*260)); put(g,bp(saw(1,np.cumsum(f)/sr,8),500,4200)*sin(pi*t/d)**.6,v)
def spl(g,v=.3): put(g,nz(.22,250,3800,lambda t:np.minimum(1,t*120)*E(-t*17)),v); slide(g+.02,420,170,.13,.07)
def sniv(g,v=.06):
    for k in range(3): t=T(.16); put(g+k*.2,bp(saw(1,np.cumsum(420*(1+.25*sin(pi*t/.16)))/sr,10),400,1800)*sin(pi*t/.16),v)
def typ(g,n=9): [tickt(g+k*.06+R.uniform(0,.02),.07,1500+R.uniform(-300,400)) for k in range(n)]
def scr(g,n=2,v=.10): [scrib(g+k*.13,g+k*.13+.11,v) for k in range(n)]
def eng(g,d,f,v): t=T(d); put(g,bp(saw(1,np.cumsum(f*(1+.03*sin(t*6)))/sr,14),50,1200)*np.minimum(1,t*4)*np.minimum(1,(d-t)*3)*(.75+.25*sin(2*pi*13*t)),v)
def harpf(g,v=.05): [put(g+k*.07,ring([(m(n),.6),(m(n+12),.2)],1.3,4),v,(k-3)*.12) for k,n in enumerate((60,64,67,72,76,79,84))]
def growl(g,d=.6,v=.16,f=75): t=T(d); put(g,bp(saw(1,np.cumsum(f*(1+.1*sin(2*pi*11*t)))/sr,18),90,900)*sin(pi*t/d)**.5*(.6+.4*sin(2*pi*31*t)),v)
def howlf(g): t=T(1.5); f=np.interp(t/1.5,[0,.25,.7,1],[330,560,540,380]); put(g,bp(saw(1,np.cumsum(f*(1+.008*sin(2*pi*5*t)))/sr,6),300,1500)*sin(pi*t/1.5)**.5,.09)
def chimef(g,ns=(76,79,84),v=.07): [put(g+k*.13,ring([(m(n),.7),(m(n+12),.2)],1.1,4),v) for k,n in enumerate(ns)]
FX.update(beam=lambda g,a:ufo(g,3),alarm=lambda g,a:klaxon(g),creak=lambda g,a:put(g,bp(saw(1,np.cumsum(90+60*sin(T(.7)*5)+30*np.sign(sin(T(.7)*140)))/sr,16),300,1800)*sin(pi*T(.7)/.7),.06),creakL=lambda g,a:(FX['creak'](g,a),FX['creak'](g+.6,a)),cough=lambda g,a:[put(g+x,nz(.13,300,2200,lambda t:E(-t*26)),.3) for x in(0,.2,.5)],
 flame=lambda g,a:(poof(g,.25),fire(g,g+1.6,.10)),fireL=lambda g,a:(poof(g,.3),fire(g,g+3.2,.10)),scream=lambda g,a:[scream(g+x,.7,f,.035,9) for x,f in((0,700),(.08,540),(.15,860))],yell=lambda g,a:scream(g,.5,500,.05,7),ta=lambda g,a:brass(g,(60,64,67),.25,.05),plink=lambda g,a:ding(g,1760,.06,.5),servo=lambda g,a:powr(g,260,420,.32,.05),type=lambda g,a:typ(g),rewind=lambda g,a:rew(g,g+1,.10),
 rain=lambda g,a:rainf(g,g+4.2,.035),squelch=lambda g,a:(put(g,nz(.16,200,1500,lambda t:sin(pi*t/.16)),.25),slide(g+.04,260,520,.1,.07)),shimmer=lambda g,a:shim(g,1,.045),riseS=lambda g,a:slide(g,240,900,.7,.05),scrape=lambda g,a:put(g,nz(.7,700,3800,lambda t:sin(pi*t/.7)*(.6+.4*sin(t*120))),.14),slosh=lambda g,a:put(g,nz(.6,250,1600,lambda t:sin(pi*t/.6)*(.6+.4*sin(t*19))),.2),
 splash=lambda g,a:(put(g,nz(.9,500,7000,lambda t:np.minimum(1,t*50)*E(-t*5)),.4),[drip(g+.5+k*.13,.1) for k in range(5)]),slap=lambda g,a:clap(g,.45),beep=lambda g,a:beep(g,.09),swish=lambda g,a:whoosh(g,.2,.2,0,700,6000),page=lambda g,a:whoosh(g,.2,.2,0,1500,9000),run=lambda g,a:[step(g+k*.11,.2,(-1)**k*.2) for k in range(7)],pant=lambda g,a:[put(g+k*.26,nz(.18,900,3800,lambda t:sin(pi*t/.18)),.10) for k in range(3)],
 grr=lambda g,a:growl(g),splat=lambda g,a:spl(g),sip=lambda g,a:put(g,nz(.45,1500,6000,lambda t:(t/.45)**.7*(.6+.4*sin(t*150))),.10),howl=lambda g,a:howlf(g),twinkle=lambda g,a:shim(g,.6,.045),yip=lambda g,a:[slide(g+k*.17,500,900,.09,.09) for k in range(2)],gong=lambda g,a:bongf(g),slam=lambda g,a:slam(g,.4),coin=lambda g,a:put(g,ring([(2093,.5),(2637,.4),(4186,.2)],.6,7),.07),choir=lambda g,a:choir(g,g+1.7,[60,64,67,72],.05),
 trombone=lambda g,a:trom(g),tickM=lambda g,a:tickt(g,.13,1300),hum=lambda g,a:eng(g,1.5,110,.05),boomS=lambda g,a:(boom(g,.45),low(g,g+1.1,[33,39],.06)),squeakS=lambda g,a:sqk(g,700,1150,.5,.05),squeakL=lambda g,a:sqk(g,520,900,.85,.055),powerdown=lambda g,a:powr(g,420,48,.95),powerup=lambda g,a:powr(g,60,520,.7),clunk=lambda g,a:(slam(g,.35),tickt(g+.02,.2,900)),sob=lambda g,a:sniv(g),rumble=lambda g,a:(growl(g,.9,.16,52),rumble(g,g+1.1,.12)),rumbleL=lambda g,a:rumble(g,g+2.6,.3),
 meep=lambda g,a:slide(g,700,1100,.18,.06),chew=lambda g,a:put(g,nz(.12,300,2400,lambda t:sin(pi*t/.12)),.16),whistle=lambda g,a:[slide(g+x,f,f*1.12,.2,.035) for x,f in((0,1200),(.25,1500))],whistleD=lambda g,a:slide(g,1700,420,1.6,.05),jingle=lambda g,a:[ding(g+k*.09,2300+200*(k%2),.035,.3) for k in range(5)],wind=lambda g,a:put(g,nz(2.4,250,1100,lambda t:sin(pi*t/2.4)*(.7+.3*sin(t*5))),.10),dial=lambda g,a:[put(g+k*.11,sin(2*pi*697*T(.08))+sin(2*pi*1336*T(.08)),.03) for k in range(4)],
 clack=lambda g,a:(tickt(g,.25,1200),tickt(g+.05,.14,800)),pour=lambda g,a:put(g,nz(1,700,3200,lambda t:sin(pi*t)*(.6+.4*sin(t*57))),.12),shipfly=lambda g,a:(eng(g,2.2,82,.10),whoosh(g,.9,.16,-.2,200,1800)),shh=lambda g,a:put(g,nz(.9,2500,9000,lambda t:sin(pi*t/.9)**.5),.07),pip=lambda g,a:ding(g,1568,.06,.35),pipL=lambda g,a:put(g,sin(2*pi*1000*T(.8)),.05),bellS=lambda g,a:bell(g,1320,.08),
 glassS=lambda g,a:(put(g,nz(.5,2600,13000,lambda t:np.minimum(1,t*150)*E(-t*9)),.3),[ding(g+R.uniform(.02,.5),R.uniform(1900,4200),.035,.4) for k in range(9)]),harp=lambda g,a:harpf(g),bones=lambda g,a:[clay(g+x,.12) for x in(0,.09,.2,.27)],crowd=lambda g,a:(crowd(g,g+1.6,.10),applause(g,1.3,.05)),bongL=lambda g,a:bongf(g),shove=lambda g,a:(whoosh(g,.2,.25),thud and put(g+.1,thud(140,70,.2,16),.35)),
 twitch=lambda g,a:[tickt(g+k*.05,.10,2400) for k in range(4)],stampS=lambda g,a:(stampfx(g,.55),slam(g,.2)),thunk=lambda g,a:put(g,thud(180,80,.2,18),.45),scribble=lambda g,a:scr(g),bubbleS=lambda g,a:[drip(g+k*.1,.1) for k in range(5)],engineL=lambda g,a:eng(g,2,48,.16),engineS=lambda g,a:eng(g,1.9,150,.07),vac=lambda g,a:(eng(g,3.4,190,.05),put(g,nz(3.4,900,5000,lambda t:np.minimum(1,t*3)*np.minimum(1,(3.4-t)*6)),.035)),bump=lambda g,a:(knock(g,.35),slide(g+.05,900,600,.12,.05)),
 padOn=lambda g,a:chimef(g,(67,72,79)),patS=lambda g,a:put(g,thud(130,80,.1,30),.3),pat=lambda g,a:put(g,thud(130,80,.1,30),.4),charge=lambda g,a:powr(g,70,760,1.0,.16),pft=lambda g,a:put(g,nz(.3,700,5000,lambda t:E(-t*13)),.28),meow=lambda g,a:meow(g,.10,.5,640),chime=lambda g,a:chimef(g),inhale=lambda g,a:put(g,nz(1.1,900,4200,lambda t:sin(pi*t/1.1)**1.4),.13),hic=lambda g,a:(slide(g,420,980,.07,.13),pop(g+.05,700,.08)),
 flashS=lambda g,a:(flash(g),FX['beam'](g-.4,a)),doorbell=lambda g,a:dn(g,.15),tap=lambda g,a:knock(g,.25),clickE=lambda g,a:(tickt(g,.35,1100),tickt(g+.05,.2,700)),thud=lambda g,a:(put(g,thud(110,50,.3,13),.5),slam(g,.14)),heart=lambda g,a:hbeat(g))

# ---- this film: a school where every excuse comes true
def honk(g,v=.30,d=.34):                          # the goose: a nasal two-part honk, slightly cross
    t=T(d); f=np.interp(t/d,[0,.12,.5,1],[330,455,430,300])*(1+.02*sin(2*pi*38*t)); x=np.tanh(2.2*saw(1,np.cumsum(f)/sr,22)); put(g,(bp(x,600,1500)+.9*bp(x,1900,3300)+.25*nz(d,900,4000,lambda t:1+0*t))*np.minimum(1,t*70)*np.minimum(1,(d-t)*22),v)
def vwl(g,d,f0,f1,v=.06,a=650,b=1500): t=T(d); f=f0*(f1/f0)**(t/d)*(1+.012*sin(2*pi*6*t)); x=saw(1,np.cumsum(f)/sr,16); put(g,(bp(x,a*.7,a*1.4)+.6*bp(x,b*.8,b*1.3))*np.minimum(1,t*25)*np.minimum(1,(d-t)*12),v)
def moo(g,d=1.3,v=.14): vwl(g,d,165,120,v,420,900)
def neighf(g,v=.10): t=T(1.05); f=np.interp(t/1.05,[0,.15,1],[700,1150,420])*(1+.10*sin(2*pi*15*t)); x=saw(1,np.cumsum(f)/sr,12); put(g,(bp(x,700,3300)+.3*nz(1.05,1500,5000,lambda t:1+0*t))*np.minimum(1,t*20)*np.minimum(1,(1.05-t)*4),v)
def whale(g,v=.10): t=T(2.2); f=np.interp(t/2.2,[0,.3,.55,1],[140,330,210,420]); put(g,(sin(2*pi*np.cumsum(f)/sr)+.4*sin(4*pi*np.cumsum(f)/sr))*sin(pi*t/2.2)**.7,v)
def heli(g,d=2.4,v=.3): [put(g+k*.085,nz(.07,60,700,lambda t:sin(pi*t/.07)**2),v*min(1,(k+2)/8)*min(1,(d-k*.085)*2)) for k in range(int(d/.085))]
def sbell(g,d=1.1,v=.06): t=T(d); put(g,sum(sin(2*pi*f*t)*a for f,a in((1180,.5),(2350,.35),(3710,.2)))*(.55+.45*np.sign(sin(2*pi*23*t)))*np.minimum(1,(d-t)*12),v)
def skidf(g,d=.5,v=.08): t=T(d); f=np.interp(t/d,[0,1],[1250,820])*(1+.03*sin(2*pi*60*t)); put(g,bp(saw(1,np.cumsum(f)/sr,8),700,4200)*np.minimum(1,t*40)*np.minimum(1,(d-t)*9),v); put(g,nz(d,1500,6000,lambda t:sin(pi*t/d)),v*.9)
def prnt(g): [(put(g+k*.16,nz(.11,900,4200,lambda t:sin(pi*t/.11)*(.5+.5*np.sign(sin(t*900)))),.13),tickt(g+k*.16+.12,.06,700)) for k in range(5)]
def kiss(g,v=.16): put(g,nz(.09,1200,5200,lambda t:(t/.09)**2),v); slide(g+.07,700,1600,.07,.08)
def accord(g,v=.05): [put(g+x,bp(saw(m(n),T(d),14)+saw(m(n)*1.006,T(d),14),250,3600)*np.minimum(1,T(d)*25)*np.minimum(1,(d-T(d))*14),v,.15) for x,ns,d in((0,(64,),.16),(.17,(68,),.16),(.34,(71,),.16),(.52,(64,68,71,76),.55)) for n in ns]
def organ(g,v=.05): [put(g+x,sum(sin(2*pi*m(n)*h*T(d))/h for n in ns for h in(1,2,3,4))*np.minimum(1,T(d)*40)*np.minimum(1,(d-T(d))*6),v*.6) for x,ns,d in((0,(69,81),.13),(.14,(67,79),.13),(.28,(69,81),.8),(1.15,(57,60,63,66),1.1))]
def theremin(g,v=.07): t=T(2); f=np.interp(t/2,[0,.3,.6,1],[60,72,67,76]); p=2*pi*np.cumsum(m(f+.35*sin(2*pi*6*t)))/sr; put(g,(sin(p)+.15*sin(2*p))*sin(pi*t/2)**.5,v)
def quack(g,notes,v=.05): [vwl(g+k*.13,.10,f,f*.8,v) for k,f in enumerate(notes)]
def fb(g,v=.045): t=T(.7); put(g,sin(2*pi*(1900*t+260*t*t))*sin(pi*t/.7)**.6,v); knock(g,.18)
def ahemf(g): [vwl(g+x,d,210,170,.10,520,1100) or put(g+x,nz(d,400,2600,lambda t:sin(pi*t/d)),.10) for x,d in((0,.16),(.26,.34))]
def quake(g,d=1.3): rumble(g,g+d,.45); [clay(g+k*.07+R.uniform(0,.03),.05) for k in range(int(d/.07))]
def rummg(g): [(bag(g+k*.16,.2,(-1)**k*.3),clay(g+k*.16+.05,.07)) for k in range(5)]
def walkF(g): [step(g+k*.22,.24,(-1)**k*.2) for k in range(5)]
def hoofs(g): [put(g+x,ring([(880,.5),(1420,.35)],.10,42),.24) for x in(0,.14)]
FX.update(bell=lambda g,a:bell(g,880,.10),boom=lambda g,a:boom(g,.6),steps=lambda g,a:walkF(g),tipt=lambda g,a:pz_fx(g),popB=lambda g,a:(slide(g,300,900,.07,.13),pop(g+.05,480,.26),put(g+.05,thud(240,120,.09,30),.25)),plop=lambda g,a:pop(g,430,.19),print=lambda g,a:prnt(g),msg=lambda g,a:(pop(g,900,.14),pop(g+.1,1250,.12)),buzz=lambda g,a:[buzz(g+x,.22,.07) for x in(0,.3)],buzzer=lambda g,a:buzz(g,.6,.14),
 honk=lambda g,a:honk(g),honkd=lambda g,a:honk(g),crash=lambda g,a:(slam(g,.4),crash(g,.16),clay(g+.1,.2),clay(g+.24,.14)),squeakT=lambda g,a:squeak(g,.055),slideUp=lambda g,a:slide(g,260,1300,.45,.08),slideDn=lambda g,a:slide(g,1500,240,.6,.08),skid=lambda g,a:skidf(g),violinOff=lambda g,a:vio(g,((76,.22),(70,.18),(77,.2),(63,.55)),.07),snore=lambda g,a:(put(g,nz(.7,120,900,lambda t:sin(pi*t/.7)*(.5+.5*np.sign(sin(2*pi*26*t)))),.25),slide(g+.85,500,900,.45,.03)),
 car=lambda g,a:eng(g,2.0,92,.10),waves=FX['waveS'],sizzle=lambda g,a:put(g,nz(1.3,3500,12000,lambda t:np.minimum(1,t*60)*E(-t*2.2)*(.7+.3*sin(t*90))),.16),fwump=lambda g,a:(put(g,nz(.4,90,900,lambda t:np.minimum(1,t*60)*E(-t*9)),.7),put(g,thud(130,55,.3,12),.4)),
 whale=lambda g,a:whale(g),rec=lambda g,a:put(g,sin(2*pi*1000*T(.18)),.06),fork=lambda g,a:[put(g+x,ring([(2900,.5),(4700,.3),(6100,.2)],.5,9),.09*v) for x,v in((0,1),(.16,.6),(.27,.4),(.34,.25))],hoof=lambda g,a:hoofs(g),neigh=lambda g,a:neighf(g),flump=lambda g,a:(put(g,nz(.3,80,700,lambda t:np.minimum(1,t*80)*E(-t*13)),.55),put(g,thud(110,55,.2,16),.35)),scrib=lambda g,a:scr(g,5,.11),
 ring=lambda g,a:[sbell(g+x,.34,.03) for x in(0,.45)],heli=lambda g,a:heli(g),moo=lambda g,a:moo(g),glass=FX['glassS'],knee=lambda g,a:put(g,thud(140,70,.15,24),.4),gaspC=lambda g,a:[put(g+x,nz(.34,f,f*4,lambda t:(t/.34)**1.2),.13,p) for x,f,p in((0,800,-.3),(.04,1000,.3),(.07,650,0))],rummage=lambda g,a:rummg(g),gulp=FX['gulp'],kiss=lambda g,a:kiss(g),stomp=lambda g,a:(put(g,thud(95,38,.35,11),.6),put(g,nz(.2,100,1500,lambda t:E(-t*22)),.25)),
 schoolbell=lambda g,a:sbell(g),sadbell=lambda g,a:(bell(g,523,.10),bell(g+.45,392,.10)),heartbreak=lambda g,a:(put(g,nz(.12,1200,8000,lambda t:E(-t*40)),.3),vio(g+.15,((74,.35),(70,.7)),.045)),surf=lambda g,a:(FX['splash'](g,a),guitar(g+.05,.07)),sting=lambda g,a:(brass(g,(50,56,59,62),.5,.06),boom(g,.25)),inhale=lambda g,a:put(g,nz(.75,900,4200,lambda t:sin(pi*t/.75)**1.4),.17),
 babyscream=lambda g,a:(scream(g,1.0,980,.10,11),scream(g+.03,.95,760,.06,8)),growl=lambda g,a:growl(g,.6,.16,150),bikebell=lambda g,a:[ding(g+x,2300,.05,.5) for x in(0,.12)],fwoosh=lambda g,a:(whoosh(g,.9,.45,0,400,6000),put(g,nz(.9,2500,9000,lambda t:np.abs(sin(t*70))*sin(pi*t/.9)),.12)),whooshB=lambda g,a:(whoosh(g,.8,.5,0,200,5000),slide(g,200,1800,.7,.05)),pump=lambda g,a:(whoosh(g,.16,.12),drip(g+.15,.12),drip(g+.25,.10)),
 quake=lambda g,a:quake(g),snap=lambda g,a:put(g,nz(.05,900,8000,lambda t:E(-t*80)),.5),lick=lambda g,a:lick(g,.16),pour=lambda g,a:(put(g,nz(1.1,300,2200,lambda t:sin(pi*t/1.1)*(.6+.4*sin(t*47))),.15),[drip(g+k*.14,.07) for k in range(7)]),shutter=lambda g,a:shut(g),ahem=lambda g,a:ahemf(g),accord=lambda g,a:accord(g),snip=lambda g,a:[put(g+x,nz(.04,2500,11000,lambda t:E(-t*80)),.25) for x in(0,.1)],breath=lambda g,a:put(g,nz(.5,500,2600,lambda t:sin(pi*t/.5)**1.5),.12),
 theremin=lambda g,a:theremin(g),gasp=FX['gaspS'],birds=FX['birds'],leaf=lambda g,a:[whoosh(g+k*.33,.28,.045,(-1)**k*.3,1500,7000) for k in range(3)],organ=lambda g,a:organ(g),micfb=lambda g,a:fb(g),chatter=lambda g,a:quack(g,(420,520,390,610,450),.035),crackle=lambda g,a:put(g,nz(.9,600,5000,lambda t:(np.sin(t*311)*np.sin(t*87)>.35)*1.),.14),dogfar=lambda g,a:[put(g+x,bp(saw(1,np.cumsum(np.linspace(420,230,int(.13*sr)))/sr,16),400,1400)*sin(pi*T(.13)/.13)**.5,.05,.5) for x in(0,.28)],crickets=lambda g,a:crickets(g,g+1.1,.02),
 tick=lambda g,a:tickt(g,.16,1300),dial=FX['dial'],croak=FX['croak'],ta=FX['ta'],squeak=FX['squeak'],glue=FX['squelch'])
def pz_fx(g): t=T(.2); put(g,sin(2*pi*420*t)*E(-t*26),.13)
def piano(g,ns,v=.09,d=1.6): [put(g+.006*i,ring([(m(n),.6),(m(n)*2.001,.28),(m(n)*3.003,.12),(m(n)*4.01,.05)],d,3.2),v,(i-2)*.1) for i,n in enumerate(ns)]
def bleat(g,f=420,v=.10): d=.7; t=T(d); x=saw(1,np.cumsum(f*(1+.03*np.sign(sin(2*pi*11*t))-.12*t/d))/sr,14); put(g,(bp(x,500,2600)+.15*nz(d,900,4000,lambda t:1+0*t))*(.45+.55*(sin(2*pi*11*t)>0))*np.minimum(1,t*30)*np.minimum(1,(d-t)*7),v)
def coo(g,v=.10): [put(g+x,sin(2*pi*np.cumsum(f*(1+.05*sin(2*pi*24*T(d))))/sr)*sin(pi*T(d)/d),v) for x,f,d in((0,430,.2),(.22,520,.34),(.6,440,.2))]
FX.update(pianoS=lambda g,a:piano(g,(36,43,48,49,54,61),.10,2.2),pianoP=lambda g,a:piano(g,(72,),.12),bleat=lambda g,a:bleat(g),bleat2=lambda g,a:bleat(g,300,.12),coo=lambda g,a:coo(g))
# ---- this film: a school, a tin bucket, a tin of coins, a grandmother
fan=lambda g,q=1:(brass(g,(60,64,67),.13,.05*q),brass(g+.16,(60,64,67,72),.45,.055*q),kick(g,.2),kick(g+.16,.25))
def coin(g,v=.11,f=2350): put(g,ring([(f,.6),(f*1.52,.35),(f*2.41,.18)],.5,9),v); put(g+.11,ring([(f*1.03,.5),(f*1.55,.3)],.35,13),v*.6); put(g+.19,ring([(f*1.05,.4)],.25,18),v*.4)
def rattl(g,n=9,v=.07): [put(g+k*.055+R.uniform(0,.02),ring([(R.uniform(2100,3300),.5),(R.uniform(3600,5200),.3)],.16,26),v*R.uniform(.6,1.1),R.uniform(-.3,.3)) for k in range(n)]
def ha(g,n,f,v=.07,d=.11,gap=.16,br=(500,1900)):
    for i in range(n): t=T(d); x=saw(1,np.cumsum(f*(1.18-.3*t/d)*(1-.018*i))/sr,12); put(g+i*gap,(bp(x,*br)+.10*nz(d,1500,5000,lambda t:1+0*t))*sin(pi*t/d)**.8,v*(1-.06*i),(-1)**i*.12)
def crowdha(g,d=1.5,v=1): [ha(g+R.uniform(0,.25),int(d/.16),f,.030*v,.11,R.uniform(.14,.18)) for f in(170,210,240,300,340,390,430)]; crowd(g,g+d+.3,.05*v)
def water(g,d=1.4,v=.05): put(g,nz(d,700,6500,lambda t:np.minimum(1,t*5)*np.minimum(1,(d-t)*3)*(.75+.25*sin(t*31)*sin(t*17))),v); [drip(g+R.uniform(0,d-.2),.03) for _ in range(int(d*5))]
def tin(g,v=.2): put(g,ring([(410,.5),(905,.4),(1530,.3),(2470,.2)],.55,8),v); put(g,nz(.03,800,6000,lambda t:E(-t*90)),v*.8)
def tearf(g,d=.35,v=.14): put(g,nz(d,1200,8000,lambda t:sin(pi*t/d)**.6*(.55+.45*np.sign(sin(2*pi*38*t)))),v)
def phone(g,v=.06): [put(g+x,sum(sin(2*pi*f*T(.38)) for f in(400,450))*np.minimum(1,T(.38)*60)*np.minimum(1,(.38-T(.38))*60),v) for x in(0,.55)]
def mob1(g,v=.05): [put(g+k*.14,ring([(m(n),.6),(m(n)*2,.3),(m(n)*3,.1)],.3,9),v) for k,n in enumerate((76,74,72,71,69,0) ) if n]
def huh(g,f=190,v=.10): d=.22; t=T(d); x=saw(1,np.cumsum(f*(1+.35*t/d))/sr,12); put(g,bp(x,350,1400)*sin(pi*t/d)**.7,v)
def oww(g): d=.3; t=T(d); x=saw(1,np.cumsum(620*(1+.35*sin(pi*t/d)))/sr,10); put(g,bp(x,600,2800)*sin(pi*t/d)**.7,.045)
def warmf(g,v=.035): [put(g+k*.16,ring([(m(n),.6),(m(n)*2,.2)],1.5,2.6),v) for k,n in enumerate((60,64,67,72))]
FX.update(CLANG=lambda g,a:(tin(g,.75),put(g,ring([(233,.6),(587,.5),(1108,.4),(1864,.3),(2960,.2)],2.4,2.1),.5),boom(g,.35),tin(g+.42,.28),tin(g+.66,.16),tin(g+.80,.09)),
 bellL=lambda g,a:[bell(g+x,330,.13) for x in(0,.9)],bellS2=lambda g,a:sbell(g,.9,.05),bin=lambda g,a:(tin(g,.28),bag(g+.03,.3)),chairS=lambda g,a:(put(g,nz(.22,350,1900,lambda t:sin(pi*t/.22)*(.5+.5*np.sign(sin(2*pi*70*t)))),.13),knock(g+.24,.14)),
 clay=lambda g,a:clay(g,.15),clayT=lambda g,a:(tin(g,.12),clay(g+.05,.1)),clinkS=lambda g,a:(ding(g,2350,.06,.8),ding(g+.05,2800,.05,.8)),clockS=lambda g,a:tickt(g,.16,900),coinD=lambda g,a:coin(g,.15),coinS=lambda g,a:coin(g,.07,2600),coins=lambda g,a:rattl(g,12,.07),drop=lambda g,a:(coin(g,.13),rattl(g+.12,4,.035)),
 crowdlaugh=lambda g,a:crowdha(g,1.5,1),deflate=lambda g,a:(slide(g,520,130,1.1,.05),put(g,nz(1.1,700,4200,lambda t:(1-t/1.1)*.8),.07)),drawer=lambda g,a:(whoosh(g,.16,.12,0,300,2200),knock(g+.14,.25)),dripL=lambda g,a:(drip(g,.16),drip(g+.13,.05)),drumS=lambda g,a:drum(g,.9,.07),fanfare=lambda g,a:fan(g,.9),
 fly=lambda g,a:put(g,bp(saw(1,np.cumsum(205+35*sin(T(1.1)*9)+20*sin(T(1.1)*23))/sr,10),250,2600)*sin(pi*T(1.1)/1.1),.035),gavel=lambda g,a:(knock(g,.6),knock(g+.17,.4)),glassR=lambda g,a:[ding(g+k*.07,1900+140*(k%4),.03,.3) for k in range(7)],gloop=lambda g,a:(slide(g,180,420,.16,.12),drip(g+.12,.10),water(g,.5,.03)),harpS=lambda g,a:harpf(g,.045),hatS=lambda g,a:(whoosh(g,.16,.12,0,600,3500),pop(g+.12,420,.08)),
 huhS=lambda g,a:huh(g),humS=lambda g,a:put(g,(sin(2*pi*100*T(1.2))+.5*sin(2*pi*200*T(1.2))+.2*sin(2*pi*300*T(1.2)))*sin(pi*T(1.2)/1.2)**.5,.035),knees=lambda g,a:[put(g+k*.09,ring([(900-120*k,.6)],.08,40),.12) for k in range(3)],laugh3=lambda g,a:[ha(g+x,6,f,.045) for x,f in((0,330),(.07,250),(.12,410))],laughB=lambda g,a:ha(g,7,300,.085,.12,.155),laughF=lambda g,a:ha(g,3,250,.05,.14,.30),
 lidQ=lambda g,a:(put(g,ring([(905,.4),(1530,.2)],.25,18),.045),tickt(g+.02,.03,1400)),lidS=lambda g,a:(ding(g,1250,.05,.35),clay(g,.10)),lock=lambda g,a:(tickt(g,.3,800),knock(g+.07,.25),tickt(g+.13,.2,600)),mobile=lambda g,a:(mob1(g),mob1(g+.75,.035)),motorF=lambda g,a:motor(g,g+1.8,.03),munch=lambda g,a:[crunchf(g+k*.2,.13) for k in range(2)],night=lambda g,a:crickets(g,g+1.6,.012),ow=lambda g,a:oww(g),
 paperS=lambda g,a:whoosh(g,.14,.12,0,1800,9000),pinS=lambda g,a:(knock(g,.14),tickt(g,.10,1900)),popM=lambda g,a:(pop(g,420,.16),boing(g+.04,220,.05)),quack=lambda g,a:quack(g,(330,300),.05),rimshotS=lambda g,a:(put(g,thud(190,120,.12,24),.25),put(g+.12,thud(150,95,.12,24),.25),crash(g+.27,.08)),ringS=lambda g,a:phone(g),rip=lambda g,a:tearf(g),roarS=lambda g,a:roar(g,.7,.2,70),sadtromS=lambda g,a:trom(g,((58,.24),(57,.24),(56,.24),(55,.55)),.055),
 shakeS=lambda g,a:[(bag(g+k*.09,.09),clay(g+k*.09,.03)) for k in range(4)],shiver=lambda g,a:[tickt(g+k*.045,.07,1700+(k%2)*300) for k in range(10)],slice=lambda g,a:(slide(g,2600,3900,.09,.03),knock(g+.08,.3)),smash=lambda g,a:(put(g,nz(.3,1500,10000,lambda t:E(-t*18)),.22),[clay(g+k*.04,.12) for k in range(5)]),sonar=lambda g,a:put(g,sin(2*pi*1180*T(1.5))*E(-T(1.5)*3)*np.minimum(1,T(1.5)*200),.07),stabS=lambda g,a:vio(g,((93,.10),(92,.10),(93,.16)),.035),
 stepL=lambda g,a:step(g,.13),stir=lambda g,a:[ding(g+k*.13,2300+120*(k%2),.02,.2) for k in range(4)],tape=lambda g,a:(tearf(g,.26,.09),slide(g,700,1400,.22,.02)),thudS=lambda g,a:put(g,thud(105,48,.24,15),.4),tinkS=lambda g,a:ding(g,2640,.045,.5),tyre=lambda g,a:skidf(g,.6,.06),warm=lambda g,a:warmf(g),water=lambda g,a:water(g),zoomS=lambda g,a:whoosh(g,.3,.18,0,500,4200),kaching=lambda g,a:(cashreg(g),coin(g+.12,.08)))
miss=sorted({q[1] for q in cues}-set(FX)); print('unknown cues:',miss)
for q in cues: FX[q[1]](q[0],q[2] if len(q)>2 else None)
# ---- score: a deadpan little march. bass on the beat, plucks off it, a whistled tune that never quite resolves
def quirk(a,b,q=1,tr=0,bpm=116,mel=1,swag=0):
    s=60/bpm/2; CH=[(48,(60,64,67)),(48,(60,64,67)),(45,(60,64,69)),(43,(59,62,67)),(41,(60,65,69)),(48,(60,64,67)),(43,(59,62,65)),(48,(60,64,67))]
    ML=[[72,None,76,None,79,None,76,72],[74,None,71,None,67,None,None,None],[69,None,72,None,76,None,74,72],[71,None,74,None,79,None,None,None],[77,None,76,74,72,None,69,None],[67,None,72,None,76,None,None,None],[74,None,74,75,74,None,71,None],[72,None,67,None,72,None,None,None]]; k=0; g=a
    while g<b-.05:
        i,j=(k//8)%8,k%8; r,c=CH[i]
        if j==0: ba(g,r+tr-12*(r>46),.19*q); kick(g,.15*q)
        if j==4: ba(g,r+tr-5-12*(r>46)+(12 if r<44 else 0),.16*q); kick(g,.10*q)
        if j%2==0 and j%4==2: [pz(g,n+tr,.05*q,.25) for n in c]; snap(g,.06*q)
        if j%2: hat(g,.02*q)
        n=ML[i][j]
        if mel and n: pz(g,n+tr,.10*q,-.2); cel(g,n+tr+12,.018*q)
        if swag and j in(0,3): brass(g,[n+tr for n in c],s*1.3,.035*q)
        g+=s;k+=1
def fan(g,q=1): brass(g,(60,64,67),.13,.05*q); brass(g+.16,(60,64,67,72),.45,.055*q); kick(g,.2); kick(g+.16,.25)
# the hold music: one kazoo, one tune, no hope
def kaz(g,n,d,v=.05): t=T(d); f=m(n)*(1+.012*sin(2*pi*6.3*t)+.02*E(-t*14)); x=saw(1,np.cumsum(f)/sr,18); put(g,(bp(x,500,3200)+.5*bp(np.sign(sin(2*pi*np.cumsum(f)/sr)),1200,4200))*np.minimum(1,t*40)*np.minimum(1,(d-t)*22)*(.85+.15*sin(2*pi*31*t)),v,0,mu)
def hold(a,b,q=1):
    g=a; k=0; ML=[(67,1),(67,1),(67,.5),(67,.5),(67,1),(67,1),(67,.5),(67,.5),(66,1.4),(None,.6)]
    while g<b-.1:
        n,l=ML[k%len(ML)]; d=min(l*.42,b-g)
        if n: kaz(g,n,d*.9,.055*q)
        if k%2==0: ba(g,43 if k%4 else 48,.10*q)
        g+=l*.42; k+=1
def space(a,b,q=1,tr=0):                          # wide and quiet, for the tender bits
    g=a; CH=[(57,60,64),(53,57,60),(48,55,64),(55,59,62)]; k=0
    while g<b-.5: d=min(3.4,b-g); choir(g,g+d,[n+tr for n in CH[k%4]],.020*q); [cel(g+j*.42,CH[k%4][j%3]+12*(1+(j>2))+tr,.030*q) for j in range(int(d/.42)) if j%8 not in(5,7)]; g+=d; k+=1
def doom(a,b,q=1): low(a,b,[33,40],.05*q); every(a,b-.2,.62,lambda g:(kick(g,.20*q),ba(g,33,.15*q,.3))); every(a+1.24,b-.6,2.48,lambda g:brass(g,(45,52,57,58),.5,.035*q))
fan=lambda g,q=1:(brass(g,(60,64,67),.13,.05*q),brass(g+.16,(60,64,67,72),.45,.055*q),kick(g,.2),kick(g+.16,.25))
Sy=sly;Qu=quirk;Cr=creep;Te=tense;Lu=lull;Ch=chase;Sa=sad
# ---- this film
def oud(a,b,q=1):                                 # a little desert tune on plucked strings
    ML=[62,63,66,67,69,67,66,63,62,None,62,66,67,70,69,67]; g=a;k=0
    while g<b-.1:
        n=ML[k%16]
        if n: put(g,bp(saw(m(n),T(.5),12),200,4200)*E(-T(.5)*9),.085*q,-.15,mu)
        if k%4==0: put(g,bp(saw(m(38),T(.5),12),80,1500)*E(-T(.5)*6),.12*q,0,mu); tamb(g,.03*q)
        if k%4 in(2,3): snap(g,.05*q)
        g+=.19;k+=1
def storm(a,b,q=1):                               # the Examiner: a slow heavy march
    g=a;k=0;BL=[33,33,36,32]
    while g<b-.3: kick(g,.24*q); ba(g,BL[(k//4)%4],.17*q,.4); (k%4==2) and brass(g,[(45,52,57,60),(45,52,57,60),(48,55,60,63),(44,51,56,60)][(k//4)%4],.5,.034*q); (k%2==1) and snap(g,.05*q); g+=.5;k+=1
    low(a,b,[33,40],.035*q)
def mand(g,n,d,v):                                 # mandolin: fast repeated strokes on the long notes
    k=max(1,int(d/.085)); [put(g+i*.085,ks(n,.4),v*(1 if i==0 else .5),-.18,mu) for i in range(k)]
def mob(a,b,q=1,bpm=132,tr=0,mel=1):               # the family: a minor-key waltz, accordion off the beat, mandolin tune
    be=60/bpm; C=[(45,(57,60,64)),(45,(57,60,64)),(50,(57,62,65)),(45,(57,60,64)),(50,(57,62,65)),(45,(57,60,64)),(52,(56,59,64)),(45,(57,60,64))]
    M=[(76,2),(77,1),(76,1),(74,1),(72,1),(74,2),(77,1),(76,3),(69,1),(74,1),(77,1),(76,2),(72,1),(71,1),(72,1),(68,1),(69,3)]
    g=a;k=0
    while g<b-.25:
        r,ch=C[(k//3)%8]
        if k%3==0: ba(g,r+tr-(12 if r>47 else 0)+(0 if r<48 else 12),.14*q,be*1.1)
        else:
            t=T(min(.16,be*.6)); [put(g,bp(saw(m(n+tr),t,10)+saw(m(n+tr)*1.007,t,10),280,2600)*np.minimum(1,t*50)*np.minimum(1,(t[-1]-t)*30),.016*q,.15,mu) for n in ch]
        g+=be;k+=1
    if mel:
        g=a;k=0
        while g<b-.3: n,l=M[k%17]; d=min(l*be,b-g); mand(g,n+tr,d*.92 if l>1 else .1,.055*q); g+=l*be;k+=1
def gala(a,b,q=1,bpm=150):                         # string quartet waltz for rich people
    be=60/bpm; C=[(48,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(41,(60,65,69)),(48,(60,64,67)),(43,(59,62,65)),(48,(60,64,67)),(43,(59,62,67))]; M=[(79,2),(76,1),(74,3),(76,2),(72,1),(69,2),(72,1),(67,1),(72,1),(76,1),(74,2),(71,1),(72,3),(74,3)]
    bow=lambda g,n,d,v,p:(lambda t:put(g,bp(saw(m(n)*(1+.004*sin(2*pi*5.4*t)*np.minimum(1,t*4)),t,12),300,3600)*np.minimum(1,t*14)*np.minimum(1,(d-t)*12),v,p,mu))(T(d))
    g=a;k=0
    while g<b-.25:
        r,ch=C[(k//3)%8]
        if k%3==0: pz(g,r,.10*q,.1)
        else: [pz(g,n,.035*q,.25) for n in ch]
        g+=be;k+=1
    g=a;k=0
    while g<b-.3: n,l=M[k%14]; d=min(l*be*.96,b-g); bow(g,n,d,.030*q,-.2); bow(g,n-9 if k%2 else n-8,d,.014*q,.2); g+=l*be;k+=1
def nonna(a,b,q=1,tr=0):                           # her tune: the family waltz, slowed down on a music box
    be=.62; g=a;k=0; M=[(76,2),(77,1),(76,1),(74,1),(72,1),(74,2),(77,1),(76,3),(69,1),(74,1),(77,1),(76,2),(72,1),(71,1),(72,1),(68,1),(69,3)]; R0=[45,45,50,45,50,45,40,45]; j=0
    while g<b-.5: n,l=M[k%17]; cel(g,n+tr,.045*q); g+=l*be;k+=1
    g=a
    while g<b-.8: d=min(be*3,b-g); choir(g,g+d+.1,[R0[j%8]+12+tr,R0[j%8]+19+tr],.016*q); g+=be*3;j+=1
def room(a,b,v=.006): put(a,nz(b-a,70,420,lambda t:np.minimum(1,t*2)*np.minimum(1,(b-a-t)*2)),v)
def clocks(a,b,v=.035): every(a,b,1.0,lambda g:tickt(g,v,950))
P=[(Ch,.05,4.9,.9,150),(Sy,5.1,11.6,1,104),(mob,11.9,15.6,1.1),(Qu,18.8,26.5,1.1,2,126,1,1),(Cr,28.9,33.4,1),
(mob,34.8,52.3,1.05,126),(Sy,52.5,57.9,1,104,2),(Te,58.9,60.6,.8),(Qu,61.4,65.3,1,0,118),(Cr,69.3,72.4,.9),(Te,76.8,83.6,1,126),(nonna,84.6,98,1.1),(mob,104.7,111.8,1,120,-2),(Qu,112.3,115,1,0,116),
(gala,115.5,123.7,1,156),(Sa,123.9,129,.9),(Sy,129.3,143.2,1,104),(Cr,144.6,150,.9),(space,151.5,156.8,1.1,0),
(gala,158.2,167,.9,138),(Ch,168.8,172.7,.9),(Sy,172.9,180.3,1,108,2),(Qu,181.4,186.6,1.05,3,120),(Lu,187.7,198.8,.9,-3,80),
(Qu,199.3,215.2,1,0,112),(Sy,215.5,226.3,1,106,2),(Qu,226.5,239.6,1.05,5,126),(Lu,241.1,253.6,1,2,96),(Qu,254,274,1,3,118),(mob,274.8,279,1,140),(Lu,279.2,283.6,1,0,88),
(Qu,284.3,301.5,1.1,5,128,1,1),(Lu,301.9,313.5,1.05,0,90),(mob,313.8,318.6,1,132),(Sy,318.9,322.5,1,112),
(Lu,325.4,332.6,1,3,96),(Cr,332.9,338.2,1),(Sy,338.5,353,1,104),(space,353.4,361,1.25,0),(Sy,361.2,372.8,.9,100,-2),(Lu,377,386.6,1,0,88),(Te,386.9,396.2,.75,112),(Lu,396.6,407,1,2,86),(space,407.3,421.5,1.15,0),
(Lu,421.9,441,1.05,5,92),(gala,442.4,455.6,1,150),(mob,455.9,478,1.1,130),(Cr,478.2,486,1),(Te,486.4,493.6,.9),
(Cr,496.6,505,.9),(Sa,505.4,512.8,.9),(Cr,524.2,530.8,.9),(mob,531,534.2,1,130),(Qu,537.4,538.6,1.1,0,126),
(Ch,541,557.5,.85,156),(space,557.8,565.5,1.1,-2),(Lu,565.8,577.3,1.1,3,92),(Te,577.8,586.9,.75,112),(space,587.7,594.8,1.2,0),
(Sa,597.2,604.2,1),(Cr,604.4,612.4,.9),(space,612.6,626.5,1.1,-2),(nonna,626.9,636,1),(Lu,637.6,644.4,.9,0,80),(nonna,647.4,652.8,1.2),
(gala,654.3,674.9,1.25,156),(gala,676.4,680.5,.9,156),(Cr,682,691,1),(doom,691.2,698.8,.9),(storm,699.5,703,.8),(Te,703.2,713.4,.95,126),(doom,718.9,724.5,.7),
(Sy,740.3,748.9,1,112),(Qu,751.5,759.6,1.1,5,130,1,1),(space,760,771,1.1,-2),(Lu,778.9,790,1.05,0,82),(nonna,797,809.4,1.25),
(Cr,818,820.2,.9),(nonna,822.5,832.8,1),(mob,833.1,847,1.05,112),(Cr,847.1,863.8,1),(Sa,874.8,889.2,.95),(space,889.8,897.8,1.15,-2),(Te,898,910.5,1,120),(Cr,910.8,918.8,.9),(Te,919.2,926.8,.6,100),
(Lu,940.5,951.3,1,0,92),(mob,951.5,963.8,1.15,138),(gala,964.8,967.2,1.1,160),
(Lu,968.5,975,.9,-3,78),(nonna,975.5,986.8,1.05),(Sy,992.1,1005.8,1,104),(Lu,1006,1012,1,3,92),(Qu,1017.5,1020.6,1.1,5,126,1,1),(nonna,1020.9,1028,1.3),(Qu,1028.3,1033.5,1.1,3,124),
(Lu,1033.9,1045,1.2,5,108),(mob,1046.5,1060.8,1.05,132),(Sy,1061.3,1065.9,1,112)]
for f,*a in P: f(*a)
choir(809.9,814,[57,60,64,69],.035); choir(964.9,967.3,[60,64,67,72,76],.05); choir(1036.6,1038.6,[60,64,67,72],.045); fan(1036.6,.9); fan(538.9,.6); put(1067.3,0*T(.1))
# rooms
for a,b,v in((0,33.6,.012),(158.2,187.2,.008),(241,284,.010),(442.4,495,.012),(541,557.5,.014),(654.3,680.6,.018),(745.5,760,.014),(951.5,967.5,.010),(1034,1045.2,.008)): crowd(a,b,v)
for a,b in((34.8,115),(129.2,157),(324.3,361),(376.8,420),(421.9,441.5),(496.6,540),(577.8,595),(680.7,728.5),(731.6,790.3),(791.8,951)): room(a,b)
clocks(39.5,57.5,.02); clocks(360.2,361,.03)
for a,b,v in((187.4,199,.010),(361,376.6,.009),(558.2,577,.009),(967.6,1028.1,.010)): night(a,b,v)
rainf(215.4,219.5,.022); rainf(597.2,653.2,.026)
# ---- voice, room, ducking, master
raw=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-t',str(END),'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout; v=np.frombuffer(raw,np.float32).astype(float).copy(); v[-2400:]*=np.linspace(1,0,2400);
vo=np.zeros(N); i=int(OFF*sr); vo[i:i+len(v)]=v[:N-i]
k=np.zeros(int(.4*sr)); q=R.standard_normal(len(k))*E(-np.arange(len(k))/sr*12); wet=lambda b:np.stack([oaconvolve(b[:,c],np.roll(q,c*431))[:N] for c in(0,1)],1)
fx+=wet(fx)*.011; mu+=wet(mu)*.012
env=np.sqrt(np.maximum(0,uf(vo**2,2400))); a=uf(np.clip(env/(.25*np.percentile(env[env>1e-3],80)),0,1),4800)
vo*=.17/np.sqrt(np.mean(vo[np.abs(vo)>.01]**2)); F=fx*(1.55-.65*a)[:,None]; M=mu*(1.35-.75*a)[:,None]
mix=vo[:,None]+F+M; mix[-int(.12*sr):]*=np.linspace(1,0,int(.12*sr))[:,None]
sp=a>.8; rms=lambda x:20*np.log10(np.sqrt(np.mean(x[sp]**2))+1e-9); print('during speech, dB: voice %.1f effects %.1f music %.1f'%(rms(vo),rms(F),rms(M)))
wavfile.write(sys.argv[2]+'.raw.wav',sr,(np.tanh(mix)*32767*.9).astype(np.int16))
subprocess.run(['ffmpeg','-y','-v','error','-i',sys.argv[2]+'.raw.wav','-af','loudnorm=I=-14.6:TP=-1.8:LRA=11,aresample=48000','-c:a','pcm_s16le',sys.argv[2]],check=True); os.remove(sys.argv[2]+'.raw.wav')
