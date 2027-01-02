# script.txt -> audio/lines.json [[speaker,text],...]; speaker N = narrator, H = heading
import re,json
L=[x.strip() for x in open('audio/script.txt')]; a=next(i for i,x in enumerate(L) if x.startswith('Part 1:')); b=L.index('Production notes'); o=[]
SP={'BARNABY':'B','NONNA':'O','YOU':'T','CARLO':'C','RECEPTIONIST':'R','WAITER':'W','ENZO':'E','TESS':'S','CLEANER':'O','MR. STERLING':'G','HEADMASTER':'H'}
for x in L[a:b]:
    if not x: continue
    x=x.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('…','...')
    m=re.match(r'^([A-Z][A-Z. ]+?)(?: \(\w+\))?: (.+)$',x)
    if m and m[1] in SP: o.append([SP[m[1]],m[2]])
    elif not re.search(r'[.?!:]"?$',x): o.append(['#',x])
    elif x.startswith('Part '): o.append(['#',x])
    else:
        for s in re.split(r'(?<=[.?!])\s+(?=[A-Z"])',x): o.append(['N',s])
json.dump(o,open('audio/lines.json','w')); print(len(o))
