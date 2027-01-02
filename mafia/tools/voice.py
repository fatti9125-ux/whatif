"""Takes one word out of the narration without moving anything after the phrase: python3 tools/voice.py   (audio/voice.mp3 -> audio/voice_ed.wav, src/align.json)"""
import json,os,subprocess,numpy as np
from scipy.io import wavfile
sr=48000; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','audio/voice.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
if not os.path.exists('audio/align_orig.json'): open('audio/align_orig.json','w').write(open('src/align.json').read())
A=json.load(open('audio/align_orig.json'))
def quiet(t,w=.02):                                 # nearest rising zero crossing close to the quietest spot
    a,b=int((t-w)*sr),int((t+w)*sr); e=np.convolve(x[a:b]**2,np.ones(240)/240,'same'); i=a+int(np.argmin(e))
    while not(x[i]<=0<x[i+1]): i+=1
    return i
for line,w0,w1,end in((46,124.45,124.885,129.08),(310,735.33,735.79,736.66)):   # the word, and the silence after its phrase
    i,j,k=quiet(w0),quiet(w1),int(end*sr); f=int(.014*sr); d=j-i; tail=x[j:k].copy(); print(line,'cut',round(d/sr,3),'s; level at the end',round(float(np.abs(x[k-480:k+480]).max()),4))
    r=np.linspace(0,1,f); tail[:f]=tail[:f]*np.sqrt(r)+x[i:i+f]*np.sqrt(1-r); x[i:i+len(tail)]=tail; x[i+len(tail):k]=0; x[i+len(tail)-240:i+len(tail)]*=np.linspace(1,0,240)
    l=next(l for l in A if l['i']==line); s=d/sr; n=next(q for q,w in enumerate(l['w']) if w[0]=='green'); a0,b0=l['w'][n][1:]; l['w'].pop(n)
    for w in l['w'][n:]: w[1]-=s; w[2]-=s
    l['ph']=[p for p in l['ph'] if not(a0-.005<=p[1] and p[2]<=b0+.005)]
    for p in l['ph']:
        if p[1]>=b0-.02: p[1]-=s; p[2]-=s
    l['b']-=s; l['t']=l['t'].replace('green ','')
for a,b in((791.36,791.80),(939.66,940.16)):          # "Hold." read aloud: a silent beat
    i,j=int(a*sr),int(b*sr); g=int(.01*sr); x[i:j]=0; x[i-g:i]*=np.linspace(1,0,g)
for l in A:
    if l['i'] in(333,399): l['w']=[];l['ph']=[]
wavfile.write('audio/voice_ed.wav',sr,(np.clip(x,-1,1)*32767).astype(np.int16)); json.dump(A,open('src/align.json','w'))
