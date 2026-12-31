"""Cut heads out of the upscaled sheets and paint the faces out (the rig draws every face live). usage: heads.py <work dir> [names]
Coordinates are read off a contact sheet: tile origin (ox,oy), each tile scaled to fit 480x620."""
import cv2,numpy as np,sys,os,json
from multiprocessing import Pool
R=sys.argv[1]; INK=(46,10,29); S={}
O=dict(dad=(0,0),doc=(490,0),drv=(980,0),four=(1470,0),ice=(0,640),inf=(490,640),mom=(980,640),nine=(1470,640),nurse=(0,0),one=(490,0),s72=(980,0),seven=(1470,0),six=(0,640),three=(490,640),two=(980,640),zb=(1470,640),zf=(0,0),zh=(490,0),zq=(980,0),zs=(1470,0))
def L(n,src,keep,paint=(),line=(),cut=(),seed=(),bg=20): S[n]=(src,keep,paint,line,cut,seed,bg)
E=lambda x,y,rx,ry,a=0:('e',x,y,rx,ry,a)
# hair, hats, bows and balloon: polygon, then skin-coloured pixels are dropped. H(name, sheet, polygon, skin sample points)
H=lambda n,src,keep,skin=():L(n,src,keep,skin)
H('g_dad','dad',[(130,0),(365,0),(365,62),(280,72),(188,78),(150,110),(130,60)],[(330,180)])
H('g_mom','mom',[(1000,640),(1255,640),(1255,712),(1200,690),(1165,725),(1100,755),(1080,800),(1080,890),(1025,895),(1000,800)],[(1255,860)])
H('g_nine','nine',[(1600,640),(1840,640),(1832,740),(1808,775),(1790,750),(1765,705),(1750,672),(1700,668),(1640,690),(1600,685)],[(1770,860)])
H('g_nurse','nurse',[(50,0),(322,0),(318,125),(300,120),(290,92),(240,66),(215,90),(178,130),(165,185),(140,180),(118,190),(122,215),(152,232),(110,246),(60,238),(55,100)],[(225,105),(200,180)])
H('balloon','nurse',[(320,0),(472,0),(472,192),(320,192)])
H('g_ice','ice',[(50,640),(225,640),(225,722),(180,718),(98,798),(50,760)],[(290,800)])
H('g_three','three',[(690,640),(820,640),(815,760),(770,752),(745,725),(690,708)],[(600,730)])
H('g_six','six',[(0,640),(250,640),(245,705),(178,760),(130,810),(60,862),(0,800)],[])
H('g_zf','zf',[(60,0),(235,0),(235,112),(205,112),(170,80),(98,44),(80,60)],[(75,140)])
H('g_zq','zq',[(1010,0),(1200,0),(1200,112),(1165,112),(1135,80),(1060,45),(1030,75),(1012,115)],[(1040,142)])
H('g_zs','zs',[(1475,0),(1645,0),(1645,110),(1622,110),(1600,80),(1540,45),(1492,150),(1470,130)],[(1550,142)])
H('g_zb','zb',[(1485,640),(1650,640),(1640,700),(1525,752),(1485,740)],[(1600,780)])
L('drv','drv',[(1020,0),(1310,0),(1310,330),(1296,336),(1036,334),(1020,330)],[(E(1152,203,42,52),(1100,190)),(E(1222,205,38,52),(1100,190)),(E(1145,141,30,22),(1100,190)),(E(1235,138,28,22),(1100,190)),(E(1180,280,44,38),(1100,190)),([(1045,326),(1290,326),(1290,340),(1045,340)],(1100,190))],[[(1034,331),(1297,331)]])
L('inf','inf',None,[(E(728,690,52,34),(660,690)),(E(705,660,32,18),(660,690)),(E(748,660,32,18),(660,690)),([(662,700),(690,708),(725,702),(760,708),(794,700),(790,735),(770,740),(768,765),(745,785),(705,785),(682,765),(680,740),(662,735)],(660,690))],seed=[(635,725),(817,725)])
def do(n):
    src,keep,paint,line,cut,seed,bg=S[n]; c=cv2.imread(f'{R}/up/{src}.png'); H,W=c.shape[:2]; s=min(480/W,620/H); ox,oy=O[src]
    P=lambda p:np.round((np.array(p,float)-(ox,oy))/s).astype(np.int32)
    def M(sh):
        m=np.zeros((H,W),np.uint8)
        if sh[0]=='e': q=P([(sh[1],sh[2])])[0]; cv2.ellipse(m,(int(q[0]),int(q[1])),(int(sh[3]/s),int(sh[4]/s)),sh[5],0,360,255,-1)
        else: cv2.fillPoly(m,[P(sh)],255)
        return m
    b=np.median(np.vstack([c[:12,:].reshape(-1,3),c[:,-12:].reshape(-1,3)]),0); near=(np.abs(c.astype(int)-b).max(2)<bg).astype(np.uint8)*255
    f=np.zeros((H+2,W+2),np.uint8); q=near.copy(); pts=[(x,y) for x in range(0,W,40) for y in (0,H-1)]+[(x,y) for y in range(0,H,40) for x in (0,W-1)]+[tuple(int(v) for v in P([p])[0]) for p in seed]
    for p in pts:
        if q[p[1],p[0]]==255: cv2.floodFill(q,f,p,128)
    a=np.where(q==128,0,255).astype(np.uint8); a=cv2.erode(a,np.ones((5,5),np.uint8))
    if n[:2]=='g_' and paint:   # drop skin
        lab=cv2.cvtColor(c,cv2.COLOR_BGR2LAB).astype(np.float32); m=np.zeros((H,W),bool)
        for p in paint: x,y=P([p])[0]; q=np.median(lab[y-6:y+7,x-6:x+7].reshape(-1,3),0); d=lab-q; m|=(np.hypot(d[:,:,1],d[:,:,2])<16)&(np.abs(d[:,:,0])<34)
        m=cv2.dilate(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)),np.ones((5,5),np.uint8)); a[m>0]=0; paint=()
    for sh,p in paint: p=P([p])[0]; col=np.median(c[p[1]-6:p[1]+7,p[0]-6:p[0]+7].reshape(-1,3),0); m=M(sh)>0; c[m]=col; a[m]=255
    if keep: a=cv2.min(a,M(keep))
    for sh in cut: a[M(sh)>0]=0
    for l in line: cv2.polylines(c,[P(l)],False,INK,20,cv2.LINE_AA); cv2.polylines(a,[P(l)],False,255,20)
    a=(a>127).astype(np.uint8)*255; k,lb,st,_=cv2.connectedComponentsWithStats(a); big=st[1:,4].max()
    for i in range(1,k):
        if st[i,4]<big*(.05 if n[:2]!='g_' else .02): a[lb==i]=0
    cv2.imwrite(f'{R}/lay/{n}.png',np.dstack([c,a])); return n
if __name__=='__main__':
    N=sys.argv[2:] or list(S)
    with Pool(4) as p: print(p.map(do,N))
