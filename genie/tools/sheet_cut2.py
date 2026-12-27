import sys
import cv2,numpy as np,json
from up import cut as _c
import os
def cut(k,i):
    f=f'cut/hr_{k}_{i}.npy'; src=f'hr/{k}_{i}.png'
    if not os.path.exists(f) or os.path.getmtime(f)<os.path.getmtime(src):
        u=cv2.resize(cv2.imread(src),(3072,3072),interpolation=cv2.INTER_LANCZOS4); d=np.abs(u.astype(int)-u[4,4].astype(int)).max(2); m=((d<22)*255).astype(np.uint8); h,w=m.shape; ff=np.zeros((h+2,w+2),np.uint8)
        for p in [(0,0),(w-1,0),(0,h-1),(w-1,h-1),(w//2,0),(w//2,h-1),(0,h//2),(w-1,h//2)]:
            if m[p[1],p[0]]==255: cv2.floodFill(m,ff,p,128)
        np.save(f,np.dstack([u,np.where(m==128,0,255).astype(np.uint8)]))
    z=np.load(f)
    p=f'cut/z_{k}_{i}.npz.npy'
    if not os.path.exists(p): return z[:,:,:3].copy(),z[:,:,3].copy()
    old=np.load(p)[:,:,3]; return z[:,:,:3].copy(),np.maximum(z[:,:,3],cv2.erode(old,np.ones((15,15),np.uint8)))
O='png/'; os.makedirs(O,exist_ok=True); M={}
INK=(42,4,20)  # BGR
def pts(p): return (np.array(p,float)*2).round().astype(np.int32)
def pm(p,shape=(3072,3072)): m=np.zeros(shape,np.uint8); cv2.fillPoly(m,[pts(p)],255,cv2.LINE_AA); return m
def load(k,i):
    u,a=cut(k,i)
    if k=='c4':
        br=((u.min(2)>205)*255).astype(np.uint8); ff=np.zeros((3074,3074),np.uint8)
        for q in [(0,0),(3071,0),(0,3071),(3071,3071)]:
            if br[q[1],q[0]]==255: cv2.floodFill(br,ff,q,128)
        a=np.where(br==128,0,255).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats((a>0).astype(np.uint8)); big=1+np.argmax(s[1:,4]); a=np.where(l==big,255,0).astype(np.uint8)
    a=cv2.GaussianBlur(cv2.erode(a,np.ones((5,5),np.uint8)),(0,0),1.6); return u,a
def poly(u,a,p,c,lw=0,edge=None,closed=True):
    cv2.fillPoly(u,[pts(p)],c,cv2.LINE_AA); cv2.fillPoly(a,[pts(p)],255,cv2.LINE_AA)
def ln(u,a,p,w,c=INK):
    # smooth polyline through points
    P=np.array(p,float); q=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for t in np.linspace(0,1,14,endpoint=False): q.append(.5*(2*p1+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    q.append(P[-1]); q=pts(q); cv2.polylines(u,[q],False,c,int(w*2),cv2.LINE_AA); cv2.polylines(a,[q],False,255,int(w*2),cv2.LINE_AA)
def big(a):
    n,l,st,_=cv2.connectedComponentsWithStats((a>20).astype(np.uint8)); return np.where(l==1+np.argmax(st[1:,4]),a,0).astype(np.uint8)
def save(n,u,a,scale=1.,extra=None):
    a=big(a)
    ys,xs=np.where(a>0); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; im=np.dstack([u,a])[y0:y1,x0:x1]
    if scale!=1: im=cv2.resize(im,None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA)
    cv2.imwrite(O+n+'.png',im,[cv2.IMWRITE_PNG_COMPRESSION,4]); M[n]=dict(x=round(x0/2,1),y=round(y0/2,1),w=round((x1-x0)/2,1),h=round((y1-y0)/2,1),**(extra or {}))
W=(255,252,254)
def soft(u,a,p,n):
    """feature layer (eye, brow): keep the drawing, drop the plain skin around it"""
    m=pm(p); e=(m>127)&(cv2.erode(m,np.ones((9,9),np.uint8))<128); bg=np.median(u[e].reshape(-1,3),0); near=((np.abs(u.astype(int)-bg).max(2)<34)&(m>127)).astype(np.uint8)
    n_,l,_,_=cv2.connectedComponentsWithStats(near); t=np.unique(l[e&(near>0)]); out=np.isin(l,t[t>0]).astype(np.uint8)*255; k=mul(a,m); k[cv2.erode(out,np.ones((3,3),np.uint8))>0]=0
    q,l2,st,_=cv2.connectedComponentsWithStats((k>127).astype(np.uint8)); k[(l2>0)&(st[l2,4]<1500)]=0; save(n,u,cv2.GaussianBlur(k,(0,0),1.2))
mul=lambda a,m:(a.astype(int)*m//255).astype(np.uint8)
def dark(u): return cv2.GaussianBlur(((u.max(2)<118)*255).astype(np.uint8),(0,0),1.2)
SK=(255,226,247)

O='png2/'; os.makedirs(O,exist_ok=True)
def whole(n,k,i,sc=1.,holes=()):
    u,a=load(k,i)
    for x,y in holes: punch(u,a,x,y)
    save(n,u,a,sc)
def punch(u,a,x,y):
    m=((np.abs(u.astype(int)-u[4,4].astype(int)).max(2)<26)*255).astype(np.uint8); assert m[int(y*2),int(x*2)]==255,(x,y); ff=np.zeros((3074,3074),np.uint8); cv2.floodFill(m,ff,(int(x*2),int(y*2)),128); a[cv2.dilate((m==128).astype(np.uint8),np.ones((5,5),np.uint8))>0]=0
STEP=sys.argv[1]
def op_(m): return mul(m,cv2.GaussianBlur(cv2.dilate(cv2.morphologyEx((m>127).astype(np.uint8)*255,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(41,41))),np.ones((5,5),np.uint8)),(0,0),1.5))
def drop(u,m,h0,h1,y0):
    v=cv2.cvtColor(u,cv2.COLOR_BGR2HSV); k=((v[:,:,0]>=h0)&(v[:,:,0]<=h1)&(v[:,:,1]>110)&(v[:,:,2]>90)&(np.arange(3072)[:,None]>y0*2)).astype(np.uint8); m=m.copy(); m[cv2.dilate(k,np.ones((7,7),np.uint8))>0]=0; return m
if STEP=='a':
    # Barq's face exactly as drawn: only the mouth is taken out (it talks) and the moustache/left brow float on top
    u,a=load('ba',1); SK=tuple(int(v) for v in np.median(u[1040:1080,1250:1400].reshape(-1,3),0)); h=u.copy(); A2=a.copy()
    hp=[(415,30),(1010,30),(1010,455),(925,455),(915,495),(896,518),(868,541),(850,552),(838,575),(812,604),(799,597),(790,577),(700,580),(640,566),(580,540),(545,516),(528,497),(512,470),(505,436),(418,430),(418,356),(280,356),(280,30)]; bL=[(588,332),(582,285),(640,268),(688,232),(722,250),(712,288),(660,308),(606,336)]
    poly(h,A2,bL,SK); poly(h,A2,[(690,452),(712,425),(735,408),(780,400),(822,386),(838,396),(836,452),(812,488),(775,506),(735,496),(706,474)],SK)
    save('barq_head',h,mul(a,pm(hp)))
    cap=[(280,20),(840,20),(812,150),(806,205),(796,216),(778,186),(756,178),(730,188),(716,207),(640,236),(580,286),(537,345),(510,404),(478,378),(470,332),(430,305),(385,345),(352,368),(325,368),(280,360)]
    q=mul(a,pm(cap)); q[cv2.dilate(((np.abs(u.astype(int)-np.array(SK)).max(2)<40)|((u[:,:,0]>190)&(u[:,:,2]>190))).astype(np.uint8),np.ones((9,9),np.uint8))>0]=0; save('barq_cap',u,op_(q))
    u,a=load('ba',3); punch(u,a,1135,230)
    save('b_pinch',u,drop(u,mul(a,pm([(1010,140),(1062,140),(1070,80),(1180,80),(1275,135),(1335,200),(1375,300),(1362,365),(1332,405),(1270,428),(1200,417),(1150,392),(1100,352),(1020,345),(1010,290)])),10,30,380),1,dict(wx=1268,wy=416,ang=-105))
    u,a=load('ba',4)
    save('b_fry',u,drop(u,mul(a,pm([(970,95),(1030,90),(1098,212),(1180,220),(1295,330),(1306,440),(1268,478),(1205,502),(1150,485),(1118,440),(1080,400),(1022,320),(1020,270),(980,150)])),10,30,430),1,dict(wx=1207,wy=488,ang=-100))
    whole('barq_front','ba',0)
if STEP=='b':
    whole('barq_scream','ba',2); whole('barq_cry','ba',5)
    whole('khw','c4',1); whole('cat','c4',5); whole('f_sit','fa',4); whole('f_phone','fa',3)
if STEP=='c':
    def talk(n,k,i,head,mouth,st,neck):
        u,a=load(k,i); sk=tuple(int(v) for v in np.median(u[neck[1]*2-20:neck[1]*2+20,neck[0]*2-40:neck[0]*2+40].reshape(-1,3),0)); h=u.copy(); A2=a.copy()
        if st: save(n+'_st',u,mul(mul(a,pm(st)),dark(u)))
        poly(h,A2,mouth,sk); H=pm(head); save(n+'_head',h,op_(drop(h,drop(h,mul(a,H),85,110,560),165,179,575)))
        b=u.copy(); ba=a.copy(); inner=cv2.erode(H,np.ones((3,3),np.uint8),iterations=34); ba[(inner>127)]=0; rim=(H>127)&(inner<=127); ys=np.arange(3072)[:,None]/2; ba[rim&(ys<neck[2])]=0; b[rim&(ys>=neck[2])]=INK
        save(n+'_body',b,ba)
    talk('dad','c2',0,[(400,0),(1110,0),(1110,420),(1092,475),(1058,545),(1012,594),(962,624),(900,637),(840,635),(760,624),(700,609),(645,584),(606,548),(585,551),(500,522),(400,440)],[(815,480),(850,455),(905,436),(980,436),(988,500),(966,552),(915,574),(860,558),(828,522)],[(700,504),(746,512),(805,492),(856,458),(902,432),(940,448),(999,454),(1043,437),(1060,404),(1050,383),(999,391),(948,379),(902,387),(864,390),(805,404),(755,440),(721,458),(700,432),(675,445),(675,480)],(680,555,540))
    talk('shop','c2',2,[(100,0),(850,0),(850,420),(840,472),(778,532),(720,562),(694,588),(660,590),(620,592),(520,594),(430,572),(370,532),(320,497),(100,497)],[(536,436),(560,410),(600,390),(712,384),(714,460),(672,518),(608,522),(556,476)],[(378,420),(393,370),(442,362),(440,395),(480,400),(540,375),(590,355),(640,370),(660,380),(680,350),(750,335),(755,298),(797,310),(802,350),(772,394),(700,406),(655,397),(628,394),(584,422),(527,448),(470,482),(408,472)],(440,500,500))
    u,a=load('c2',1); h=u.copy(); A2=a.copy(); sk=tuple(int(v) for v in np.median(u[900:940,1500:1560].reshape(-1,3),0)); poly(h,A2,[(778,408),(840,418),(898,394),(904,445),(870,504),(832,512),(792,480)],sk)
    save('cous_head',h,mul(a,pm([(150,0),(1090,0),(1090,335),(1010,340),(985,470),(955,500),(940,560),(940,760),(150,760)])))
json.dump(M,open(f't/art2_{STEP}.json','w'))
R=[]
for n in M:
    im=cv2.imread(O+n+'.png',-1); f=420/max(im.shape[:2]); im=cv2.resize(im,None,fx=f,fy=f,interpolation=cv2.INTER_AREA); t=np.full((420,420,3),(150,200,150),np.uint8); al=im[:,:,3:]/255.; t[:im.shape[0],:im.shape[1]]=(im[:,:,:3]*al+t[:im.shape[0],:im.shape[1]]*(1-al)); cv2.putText(t,n,(3,414),0,.6,(0,0,200),2); R.append(t)
while len(R)%4: R.append(np.zeros((420,420,3),np.uint8))
cv2.imwrite(f't/l2_{STEP}.jpg',np.vstack([np.hstack(R[j:j+4]) for j in range(0,len(R),4)]))
