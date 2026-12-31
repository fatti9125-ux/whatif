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
sly(2.9,7.25,1.1); quirk(8.62,14.1,.9); quirk(14.2,17.72,.75,5,mel=0); sad(18.45,20.2,1.1,3); quirk(20.38,25.2,1.15,5); sad(25.35,28.0,1.2)
tense(28.6,33.95,1.1); low(28.6,33.95,[38,45],.07); chase(30.7,33.95,.8)
choir(34.14,37.38,[57,60,64,69],.05); brass(34.14,(45,57,64),1.0,.06); brass(35.2,(48,60,67),1.0,.065); brass(36.25,(50,62,69,74),1.1,.075); [kick(g,.3) for g in np.arange(34.14,37.3,.53)]; [bell(g,m(n),.05) for g,n in((34.2,69),(35.25,72),(36.3,74))]
quirk(39.8,45.95,1,0); quirk(47.0,54.0,1.0,7,126,1,1); quirk(54.15,56.45,.9,7,126); creep(56.65,59.45,1.6); creep(59.7,60.7,1.2,5); tense(60.85,62.5,1.5,150,6); lull(62.65,64.5,1.3); tense(64.7,66.9,1.1,140,3); creep(68.85,70.2,1.6)
sad(71.4,73.6,1.1); quirk(73.8,80.85,1,2,120); quirk(82.9,86.9,1.1,5,124); sly(88.75,90.5,1.1); quirk(93.3,94.45,1,5); sly(95.45,98.5,1.1,120,3); quirk(98.7,105.1,.95,-3,108); lull(105.45,106.9,.9,-3); quirk(110.45,118.85,1.05,2,122); sad(119.0,122.2,1.3,2)
brass(122.95,(60,64,67),.12,.05); brass(123.1,(60,64,67,72),.4,.05)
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
