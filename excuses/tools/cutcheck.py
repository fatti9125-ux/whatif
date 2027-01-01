# which cut-outs slice through paint: python3 tools/cutcheck.py SRC OUT [names]   prints the sheet points where a cut line crosses a drawing
import sys,runpy,numpy as np,cv2,os
g=runpy.run_path('tools/cut.py',run_name='x'); P=g['P'];Z=g['Z'];sheet=g['sheet']
for n in sys.argv[3:] or g['FLOWF']+['queen','gent','lady','profX','fHood','box','bin1','bin2','eng1','mop','susan','pad','cwar']:
    k,poly,_=P[n]; im,paper=sheet(k); m=np.zeros(im.shape[:2],np.uint8); cv2.polylines(m,[np.round(np.array(poly,float)*Z).astype(np.int32)],True,1,3); m[:12]=0;m[-12:]=0;m[:,:12]=0;m[:,-12:]=0
    b=(m>0)&(paper==0)&(im.max(2)<250); N,L,s,c=cv2.connectedComponentsWithStats(b.astype(np.uint8)); print(n,k,[(int(c[i][0]/Z),int(c[i][1]/Z),int(max(s[i,2],s[i,3])/Z)) for i in range(1,N) if max(s[i,2],s[i,3])>6*Z])
