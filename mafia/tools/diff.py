import json,re,difflib
L=json.load(open('audio/lines.json')); R=json.load(open('audio/asr.json'))
W=[];
for i,(s,t) in enumerate(L):
    for w in re.findall(r"[a-z0-9']+",t.lower()): W.append((w,i))
a=[w for w,_ in W]; b=[r[0] for r in R]
m=difflib.SequenceMatcher(None,a,b,autojunk=False); hit={}
for x,y,n in m.get_matching_blocks():
    for k in range(n): hit[x+k]=y+k
# lines with no match at all, and inserted runs
for i,(s,t) in enumerate(L):
    k=[j for j,(w,q) in enumerate(W) if q==i]; h=[hit[j] for j in k if j in hit]
    if len(h)/max(1,len(k))<.45: 
        p=max([hit[j] for j in hit if j<k[0]],default=0); n=min([hit[j] for j in hit if j>k[-1]],default=len(R)-1)
        print(i,s,t[:60],'|| %.1f-%.1f'%(R[p][2],R[n][1]),' '.join(r[0] for r in R[p+1:n]))
