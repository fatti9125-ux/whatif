# free recognition of the voiceover, cut at silences, 4 processes -> audio/asr.json [[word,start,end],...]
import wave,numpy as np,json
from multiprocessing import Pool
from pocketsphinx import Decoder
w=wave.open('audio/v16.wav'); A=np.frombuffer(w.readframes(w.getnframes()),np.int16)
n=160; E=np.sqrt((A[:len(A)//n*n].reshape(-1,n).astype(float)**2).mean(1)); th=max(60,np.percentile(E,90)*.03); q=E<th
S=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if j-i>=22: S.append((i,j))
        i=j
    else: i+=1
seg=[];a=0
for s,e in S:
    m=(s+e)//2
    if m-a>300: seg.append((a,m)); a=m
seg.append((a,len(q)))
def go(Z):
    d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-60,wbeam=1e-40); o=[]
    for a,b in Z:
        d.start_utt(); d.process_raw(A[a*n:b*n].tobytes(),full_utt=True); d.end_utt()
        for s in d.seg():
            if s.word[0] not in '<[': o.append([s.word.split('(')[0],a/100+s.start_frame/100,a/100+s.end_frame/100])
    return o
if __name__=='__main__':
    k=12; P=[seg[i*len(seg)//k:(i+1)*len(seg)//k] for i in range(k)]
    with Pool(4) as p: R=p.map(go,P,chunksize=1)
    json.dump(sum(R,[]),open('audio/asr.json','w')); json.dump([[s/100,e/100] for s,e in S],open('audio/sil.json','w')); print(len(seg),len(S),th)
