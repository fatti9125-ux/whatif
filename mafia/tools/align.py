# forced alignment -> src/align.json [{i,s,t,a,b,w:[[word,a,b]],ph:[[phone,a,b]]}]
import json,re,difflib,wave,numpy as np
from multiprocessing import Pool
from pocketsphinx import Decoder
L=json.load(open('audio/lines.json')); R=json.load(open('audio/asr.json')); S=json.load(open('audio/sil.json'))
SAID={'The chair','Lunch','The jar','Day twenty-six','The worst waiter in the world','The auction','Your name','Goldcrest'}-{'Goldcrest'}
L=[(i,s,t) for i,(s,t) in enumerate(L) if not(s=='#' and t not in SAID) and t!='Cut to black.']
ADD={'maths':'M AE TH S','goldcrest':'G OW L D K R EH S T','ketchup':'K EH CH AH P','barnaby':'B AA R N AH B IY','barnaby\'s':'B AA R N AH B IY Z','enzo':'EH N Z OW','nonna':'N OW N AH','carlo\'s':'K AA R L OW Z','academy\'s':'AH K AE D AH M IY Z','tess\'s':'T EH S IH Z','clang':'K L AE NG','gala':'G AA L AH','it\'d':'IH T AH D','there\'ve':'DH EH R AH V','what\'ll':'W AH T AH L','founders\'':'F AW N D ER Z','subscribing\'s':'S AH B S K R AY B IH NG Z','recovered':'R IY K AH V ER D','library\'s':'L AY B R EH R IY Z','sterling\'s':'S T ER L IH NG Z','friends':'F R EH N D Z','lockers':'L AA K ER Z','cufflinks':'K AH F L IH NG K S','doormen':'D AO R M EH N','school\'s':'S K UW L Z','cleaner\'s':'K L IY N ER Z','envelope\'s':'EH N V AH L OW P S','bell':'B EH L','menu\'s':'M EH N Y UW Z'}
tok=lambda t:re.findall(r"[a-z0-9'][a-z0-9'-]*",t.lower().replace('mr.','mister').replace('é','e').replace('re-c','rec').replace('-',' '))
W=[(w,k) for k,(i,s,t) in enumerate(L) for w in tok(t)]
hit={}
for x,y,n in difflib.SequenceMatcher(None,[w for w,_ in W],[r[0] for r in R],autojunk=False).get_matching_blocks():
    if n>1 or (n==1 and len(W[x][0])>4):
        for k in range(n): hit[x+k]=y+k
first={};last={}
for j,(w,k) in enumerate(W): first.setdefault(k,j); last[k]=j
cuts=[(0,0.)]
for k in range(1,len(L)):
    a=hit.get(last[k-1]); b=hit.get(first[k])
    if a is not None and b==a+1:
        z=[q for q in S if q[0]>R[a][2]-.15 and q[1]<R[b][1]+.25 and q[1]-q[0]>.2]
        if z and (z[0][0]+z[0][1])/2-cuts[-1][1]>6: cuts.append((k,(z[0][0]+z[0][1])/2))
w=wave.open('audio/v16.wav'); A=np.frombuffer(w.readframes(w.getnframes()),np.int16); cuts.append((len(L),len(A)/16000))
def dec():
    d=Decoder(samprate=16000,loglevel='FATAL',lm=None)
    for a,b in ADD.items():
        if not d.lookup_word(a): d.add_word(a,b,False)
    return d
def go(q):
    (k0,t0),(k1,t1)=q; d=dec(); out=[]; X=A[int(t0*16000):int(t1*16000)].tobytes(); T=[(k,w) for k in range(k0,k1) for w in tok(L[k][2])]; ws=[w for _,w in T]; miss=[w for w in ws if not d.lookup_word(w)]
    if miss: return ('miss',miss)
    d.set_align_text(' '.join(ws)); d.start_utt(); d.process_raw(X,full_utt=True); d.end_utt(); g=[]
    for s in d.seg():   # words of the first pass, sounds spread evenly: used only when the exact pass fails
        if s.word[0] in '<[(': continue
        P=[p for p in d.lookup_word(s.word).split()]; u=(s.end_frame-s.start_frame+1)/len(P); g.append((s.start_frame,s.end_frame-s.start_frame+1,[(p,s.start_frame+n*u,u) for n,p in enumerate(P)]))
    try:
        d.set_alignment(); d.start_utt(); d.process_raw(X,full_utt=True); d.end_utt(); al=d.get_alignment(); q=[]
        for x in al:
            if x.name[0] in '<[(': continue
            q.append((x.start,x.duration,[(p.name,p.start,p.duration) for p in x]))
        if len(q)==len(T): g=q
    except Exception as e: pass
    if len(g)!=len(T): return ('fail',t0,t1,len(g),len(T),' '.join(ws)[:90])
    o={}
    for (k,w),x in zip(T,g):
        e=o.setdefault(k,dict(i=L[k][0],s=L[k][1],t=L[k][2],w=[],ph=[])); a=t0+x[0]/100; e['w'].append([w,round(a,2),round(a+x[1]/100,2)])
        for n,s,u in x[2]:
            if n!='SIL': e['ph'].append([n,round(t0+s/100,2),round(t0+(s+u)/100,2)])
    return ('ok',list(o.values()))
if __name__=='__main__':
    import sys,subprocess,os
    Z=list(zip(cuts,cuts[1:]))
    if len(sys.argv)>1:
        for k in map(int,sys.argv[1].split(',')): print(json.dumps([k,go(Z[k])]),flush=True)
        os._exit(0)
    d=dec(); ms=sorted({w for l in L for w in tok(l[2]) if not d.lookup_word(w)})
    if ms: print('unknown words',ms); raise SystemExit
    def run(ks):   # a crash or hang loses one segment only
        out={}
        while ks:
            p=subprocess.Popen([sys.executable,__file__,','.join(map(str,ks))],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
            import threading; last=[0]
            tm=threading.Timer(60,p.kill); tm.start()
            for ln in p.stdout: k,r=json.loads(ln); out[k]=r
            p.wait(); tm.cancel(); left=[k for k in ks if k not in out]
            if left: out[left[0]]=['crash',Z[left[0]][0][1],Z[left[0]][1][1],' '.join(L[q][2] for q in range(Z[left[0]][0][0],Z[left[0]][1][0]))[:150]]
            ks=[k for k in ks if k not in out]
        return out
    from multiprocessing.pool import ThreadPool
    with ThreadPool(4) as p: RR=p.map(run,[list(range(i,len(Z),8)) for i in range(8)],chunksize=1)
    M={}; [M.update(r) for r in RR]; O=[]
    for k in range(len(Z)):
        if M[k][0]=='ok': O+=M[k][1]
        else: print(k,M[k])
    for l in O: l['a']=l['w'][0][1]; l['b']=l['w'][-1][2]
    json.dump(O,open('src/align.json','w')); print(len(L),len(O),len(cuts),max(b[1]-a[1] for a,b in Z))
    for l in O:
        r=len(l['ph'])/max(.01,l['b']-l['a'])
        if r>21 or r<5.5: print('odd rate %.1f'%r,l['a'],l['b'],l['t'][:60])
