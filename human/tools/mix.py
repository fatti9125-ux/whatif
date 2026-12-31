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
 sadtrom=lambda g,a:trom(g),busdoor=lambda g,a:(steam(g,g+.35,.10),slam(g+.4,.12)),count=lambda g,k:pop(g,m(60+[0,2,4,5,7,9,11,12,14,16,17][int(k)]),.16),horn=lambda g,a:(horn(g,.10),horn(g+.2,.10)),busgo=lambda g,a:motor(g,g+3.9,.05),shopbell=lambda g,a:(bell(g,1760,.07),bell(g+.16,1397,.05)),blinkS=lambda g,a:(tickt(g,.09,900),tickt(g+.18,.09,900)),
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
P=[(sly,.2,8.95,1.1),(quirk,9.1,18.8,.9),(quirk,19.0,25.5,.95,5,116,1,1),(creep,25.85,30.2,1.4),(tense,30.45,37.3,.95),(quirk,38.3,43,.9,2),(island,43.1,52.8,.62),(quirk,53,58.3,.9,5),(quirk,58.5,71.7,.95,7,122),(island,71.9,79.7,.8,126),(quirk,79.8,82.1,1,0,124),(creep,82.4,88.3,1.3),(sad,90.95,94.6,1.1),(sly,94.8,102.2,1),(creep,102.5,106.2,1.3,3),(quirk,106.4,114.4,.95,0,112),(quirk,114.6,122.9,.8,-3,104),(tense,123.1,132.8,.95),
(creep,139.3,146.6,1.2),(sly,146.8,152.8,1.05,112,3),(sly,154.3,162,1),(creep,162.1,172.9,1.5),(quirk,173.1,194,.8,-3,104),(quirk,194.1,206.2,.9,2,112),(quirk,206.4,218,1.05,5,124,1,1),(quirk,218.1,229.5,.95,0,116),(sad,230.9,236.3,1.1),(creep,236.45,240.1,1.6),(chase,240.25,255.8,.85),(sad,256.0,264.2,1),(sly,265.5,271.1,1.05),(lull,271.3,283.9,1.25),(quirk,284,300.1,.9,3),(lull,300.3,313.3,1.1,3),(quirk,313.5,322.9,.9,-2,110),(lull,323.1,330.2,1.35),
(sad,332.7,345.8,1),(lull,345.9,353.9,1.6,5),(tense,354.2,364.8,.95),(quirk,367.2,375.2,.95,0,122),(quirk,379.6,392.6,.95,5,122),(island,392.9,401,.7),(sly,401.1,413.2,1),(quirk,413.4,421.6,.9,2,120),(quirk,421.9,439.5,.85,-2,108),(sly,443,456.4,1,112,2),(creep,456.5,459.9,1.3),(quirk,460,474.4,1.0,5,130,1,1),(lull,474.7,481.2,1.3),(tense,481.4,487.4,1),(sly,487.6,503.1,.95),(chase,503.3,508.2,.7),(lull,508.4,511.9,1.4,5),(island,516.8,535.7,.8),(quirk,535.8,547.1,.95,2,122),
(creep,549.5,560.7,1.25),(sly,562.9,581,1),(sly,581,592.4,1,112,3),(creep,592.6,605,1.2),(tense,605.2,611.8,.8),(sad,611.9,623.2,.95),(lull,623.4,630,1.3,-3),(sly,630.7,641,1,108,2),(creep,641.1,656.8,1.5),(sly,659.2,663.2,1),(tense,663.3,671.8,1),(sad,672,681.5,1.05),(quirk,681.8,705,1.25,5,140,1,1),(sly,705.2,710.4,1),(lull,715,722.8,1.2),(tense,722.9,732.7,1.1),(creep,735.5,743.4,1.3),(quirk,746,757,.95,-3,112),(sad,757.2,759.5,1),(creep,759.7,772.2,1.2),(lull,772.3,779.4,1.1),(quirk,782.4,791.5,1,2,124),
(island,791.8,802,1.05,128),(lull,802.2,810.9,1.1),(low,811,816,[38,44],.07),(lull,816.1,827,1.15,-3)]
for f,*a in P: f(*a)
for g in (99.0,): pass
fan(18.95); fan(681.75,1.1); fan(801.6,1.1); choir(681.8,705,[57,60,64,69],.018); choir(701.8,705,[60,64,67,72],.05); choir(791.8,796,[57,61,64,69],.03); [brass(g,n,.5,.055) for g,n in((682.6,(57,60,64)),(687.7,(60,64,67)),(692.4,(62,65,69)),(694.2,(64,67,71)),(698,(65,69,72)),(700.6,(67,71,74)),(701.8,(69,72,76)))]
low(828.2,831,[33,39],.09)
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
