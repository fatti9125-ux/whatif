"""Soundtrack: voice-over + synthesised effects (cued by src/film.mjs) + original score. usage: python3 tools/mix.py <voiceover> <out.wav>"""
import json,os,sys
D=os.path.dirname(os.path.abspath(__file__)); exec(open(D+'/synth.py').read())
from scipy.ndimage import uniform_filter1d as uf
cues=json.loads(subprocess.run(['node',D+'/sfx.mjs'],capture_output=True,check=True).stdout)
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
P=[(Qu,.15,5.8,1.15,0,128,1,1),(hold,6.0,12.3,.8),(Te,12.5,24.5,1),(Cr,24.7,35.8,1.2),(Lu,37.1,45.8,1.2),(space,45.9,51.2,1.1),(Sy,51.5,56.1,1),(Cr,56.2,62.4,1.3),(Sy,64,77,1,104,0),(Qu,79,86.5,1,0,116),(Cr,86.6,95.9,1.2),(Te,96.1,101.8,.8),(Qu,102,105.8,.8,-3,104),(Sy,106,122.4,1,110,2),(Qu,122.6,127.1,.9,2,112),(Cr,127.3,137.9,1.4),(doom,139.9,148.9,1),(Qu,149.1,153.9,.9,0,116),(Cr,154,158.7,1.2),(Sa,163,166.5,1.1),
(Qu,166.7,178.6,1,5,124),(Cr,179.9,188.9,1.1),(Lu,189.1,196.6,1.2),(Te,196.8,203.7,1),(space,207.9,213.3,1.3),(Sy,213.5,224.3,1.05),(Qu,234.2,250,.85,0,112),(Cr,250.2,257.6,1.2),(hold,258.2,267.6,1.25),(Qu,267.9,279.1,1,2,118),(Cr,279.3,287.9,1.1),(Qu,288,293.5,1.1,5,126,1,1),(Lu,293.8,307,.9,3,84),(space,307.2,314,1),
(Qu,329.3,337.4,1,5,112),(Lu,337.5,346.8,1,0,100),(Te,348.9,351,.8),(Lu,351.2,356,1.1,4,100),(Ch,356.2,364.9,.75),(doom,365.1,370.1,.8),(Qu,370.2,383.6,1,2,116),(Ch,383.7,386,.7),(Sy,386.2,393,1,104),(Sy,394,404.4,1.1,116,3),(Te,404.5,411,.9),(Cr,411.2,417,1.1),(Lu,417.2,424.3,1,-3,84),(Qu,424.5,433.6,1,0,118),(Sy,433.8,440.6,1,104,2),(Cr,440.8,445.6,1.1),(Sa,448.3,450.4,1),(Lu,450.6,458.1,1.3,3,104),(Ch,459.4,463.3,.8),(Lu,463.5,472,1.25,0,104),(Lu,472.2,484,1.2,-5,80),
(space,484.3,496.3,.9,-2),(Sa,496.6,506.5,.75),(space,510.6,526,.8,-4),(Lu,526.2,539.4,.8,-3,80),(Lu,539.6,547.4,1.1,2,100),(space,547.6,558.7,1,0),(Te,562.1,565.4,.8),(Qu,565.6,570.3,1.1,5,128,1,1),(Cr,573.4,578,1),(Lu,578.1,581.8,1.3,0,84),(space,582,588.4,1,-4),(doom,590.2,597.9,1.3),(space,598.2,605.9,.8,-4),(Sa,608,618,.7),(Cr,618.1,627,1),(space,627.2,630.6,1,0),(Qu,630.8,638,.8,-3,104),(doom,638.3,642.8,1.1),
(Sy,643.8,657.3,1,104),(Sy,659.4,664,1,108,2),(Cr,665.2,670.1,1.3),(doom,672,674.1,1.2),(Cr,675.7,683.4,1.2),(Qu,683.6,692.5,1,2,120),(Qu,694.4,711.5,.85,0,112),(Te,711.7,714,.9),(space,714.2,716.1,1.5,3),(Te,716.3,721,.8),(Cr,722,728.3,1),(Qu,733.5,738.7,.8,-3,100),(Lu,738.9,747,1,-3,84),(Cr,747.1,751,1.2),(Qu,755.95,760.1,1.2,5,136,1,1),(Te,760.3,762.4,.8),(Ch,766,768.6,.7),(Lu,770.2,781.2,1.2,5,112),(Sy,782.3,787.7,1),
(space,787.9,792,1,-2),(Qu,792.1,799,.65,0,104),(space,799.1,802.8,.9,-4),(Lu,803,805.5,1.5,2,108),(Lu,807.6,817,.85,-3,80),(space,817.2,822.1,.9,-2),(space,824.8,836.4,1,-2),(space,843.4,844.7,1.3,0),(Qu,847.8,854.9,.9,0,108),(Lu,856.6,862.4,1.2,0,92),(Qu,862.6,872.4,1.1,5,128,1,1),(Lu,872.7,883.7,1.15,2,96),(Cr,883.8,888.9,1),(Lu,889,895.1,1.4,5,104),(hold,898.5,904,1.1),(Qu,904.1,906.4,.9,0,128)]
for f,*a in P: f(*a)
fan(138.4,.6); fan(450.6); fan(569,1.1); fan(765,1.1); fan(895.2); night(.2,2.6); night(37.3,44); night(844.9,847.6); night(855,862.4)
# ---- voice, room, ducking, master
raw=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-t',str(CUT),'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout; v=np.frombuffer(raw,np.float32).astype(float).copy(); v[-2400:]*=np.linspace(1,0,2400); vo=np.zeros(N); i=int(OFF*sr); vo[i:i+len(v)]=v[:N-i]
k=np.zeros(int(.4*sr)); q=R.standard_normal(len(k))*E(-np.arange(len(k))/sr*12); wet=lambda b:np.stack([oaconvolve(b[:,c],np.roll(q,c*431))[:N] for c in(0,1)],1)
fx+=wet(fx)*.011; mu+=wet(mu)*.012
env=np.sqrt(np.maximum(0,uf(vo**2,2400))); a=uf(np.clip(env/(.25*np.percentile(env[env>1e-3],80)),0,1),4800)
vo*=.17/np.sqrt(np.mean(vo[np.abs(vo)>.01]**2)); F=fx*(1.0-.5*a)[:,None]; M=mu*(1.35-.75*a)[:,None]
mix=vo[:,None]+F+M; mix[-int(.3*sr):]*=np.linspace(1,0,int(.3*sr))[:,None]
sp=a>.8; rms=lambda x:20*np.log10(np.sqrt(np.mean(x[sp]**2))+1e-9); print('during speech, dB: voice %.1f effects %.1f music %.1f'%(rms(vo),rms(F),rms(M)))
wavfile.write(sys.argv[2]+'.raw.wav',sr,(np.tanh(mix)*32767*.9).astype(np.int16))
subprocess.run(['ffmpeg','-y','-v','error','-i',sys.argv[2]+'.raw.wav','-af','loudnorm=I=-14.6:TP=-1.8:LRA=11,aresample=48000','-c:a','pcm_s16le',sys.argv[2]],check=True); os.remove(sys.argv[2]+'.raw.wav')
