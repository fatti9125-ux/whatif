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

O='png3/'; os.makedirs(O,exist_ok=True)
def whole(n,k,i,sc=1.,holes=()):
    u,a=load(k,i)
    for x,y in holes: punch(u,a,x,y)
    save(n,u,a,sc)
def punch(u,a,x,y):
    m=((np.abs(u.astype(int)-u[4,4].astype(int)).max(2)<26)*255).astype(np.uint8); assert m[int(y*2),int(x*2)]==255,(x,y); ff=np.zeros((3074,3074),np.uint8); cv2.floodFill(m,ff,(int(x*2),int(y*2)),128); a[cv2.dilate((m==128).astype(np.uint8),np.ones((5,5),np.uint8))>0]=0


def op_(m): return mul(m,cv2.GaussianBlur(cv2.dilate(cv2.morphologyEx((m>127).astype(np.uint8)*255,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(41,41))),np.ones((5,5),np.uint8)),(0,0),1.5))

SKC={}
def tidy(u,a,polys,s):
    # leftover flecks of ink next to a painted-out feature
    g=np.zeros(a.shape,np.uint8)
    for p in polys: cv2.fillPoly(g,[pts(p)],255)
    g=cv2.dilate(g,np.ones((49,49),np.uint8)); far=((np.abs(u.astype(int)-np.array(s)).max(2)>30)&(a>0)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(far,connectivity=4)
    for i in range(1,n):
        x,y,w,h,q=st[i]
        if q>9000 or w>260 or h>260: continue
        m=l[y:y+h,x:x+w]==i
        if g[y:y+h,x:x+w][m].all() and np.median(u[y:y+h,x:x+w][m].max(1))<150:
            y0,y1,x0,x1=max(0,y-6),y+h+6,max(0,x-6),x+w+6; k=cv2.dilate((l[y0:y1,x0:x1]==i).astype(np.uint8),np.ones((11,11),np.uint8))>0; u[y0:y1,x0:x1][k]=s
def blank(n,k,i,sk,polys,lines=(),erase=(),pre=None,sc=1.):
    """whole figure (or a layer) with eyes, brows and mouth painted out: the animated face is drawn on top"""
    u,a=load(k,i); s=tuple(int(v) for v in np.median(u[sk[1]*2-12:sk[1]*2+12,sk[0]*2-12:sk[0]*2+12].reshape(-1,3),0)); SKC[n]='#%02x%02x%02x'%s[::-1]
    for p in erase: a[pm(p)>127]=0
    d=np.zeros(a.shape,np.uint8); poly(u,d,polys[0],s)
    for p in polys[1:]: cv2.fillPoly(u,[pts(p)],s,cv2.LINE_AA)
    tidy(u,a,polys,s)
    for p,w in lines: ln(u,a,p,w)
    if pre: return u,a
    save(n,u,a,sc)

import multiprocessing as mp
def student(): blank('x_student','c2',3,(860,500) and (700,520),[[(688,300),(700,262),(740,262),(830,310),(838,345),(815,440),(770,452),(710,430),(680,385),(668,370)],[(836,292),(842,250),(862,228),(905,232),(935,262),(962,305),(972,360),(958,395),(915,412),(870,402),(850,350),(850,300)],[(798,448),(812,440),(930,412),(945,420),(945,440),(925,500),(880,552),(850,548),(810,505)]],[([(836,226),(870,212),(905,220),(940,258)],12)])
def woman(): blank('x_woman','c3',0,(860,520),[[(768,330),(790,290),(850,262),(905,285),(915,330),(958,350),(965,400),(935,455),(860,465),(800,435),(742,405),(750,360)],[(958,285),(980,245),(1020,240),(1045,265),(1060,300),(1078,330),(1080,370),(1070,410),(1050,425),(1010,430),(985,420),(960,350)],[(885,485),(905,460),(1030,450),(1042,475),(1015,550),(980,592),(930,578),(900,520)]])
def bro(): blank('x_bro','c3',1,(680,430),[[(595,280),(600,220),(660,180),(785,190),(800,235),(800,350),(790,390),(720,405),(640,390),(608,345)],[(800,230),(800,180),(850,140),(895,150),(918,200),(940,240),(955,270),(950,320),(925,350),(870,360),(838,345),(822,300),(815,240)],[(718,425),(745,395),(880,380),(895,390),(888,440),(860,500),(810,522),(770,505),(740,455)]])
def girl(): blank('x_girl','c3',2,(700,590),[[(566,450),(575,425),(590,380),(640,342),(700,350),(735,395),(745,450),(730,500),(690,515),(640,508),(595,475)],[(742,305),(752,255),(800,236),(840,258),(865,308),(893,325),(895,410),(875,445),(830,452),(790,434),(768,395),(765,350)],[(700,540),(712,505),(845,476),(858,495),(840,560),(800,618),(760,605),(715,555)]])
def police(): blank('x_police','c2',4,(600,570),[[(502,330),(518,268),(560,252),(650,275),(690,283),(696,330),(700,385),(660,400),(610,425),(560,402),(525,355),(505,365)],[(698,290),(700,275),(740,262),(790,242),(812,250),(826,290),(836,330),(832,370),(815,392),(780,390),(748,383),(715,350),(704,330)]])
def host(): blank('x_host','c4',3,(760,520),[[(697,285),(720,258),(790,268),(838,300),(860,340),(866,420),(845,458),(780,472),(720,460),(700,420),(662,392),(660,372),(692,350)],[(898,305),(903,260),(940,232),(985,248),(1000,285),(1020,330),(1012,385),(1000,420),(960,446),(915,440),(898,400)],[(793,505),(805,475),(965,468),(972,490),(945,545),(900,594),(850,588),(820,545)]])
def barq():
    u,a=blank('barq_hx','ba',1,(850,485),[[(586,335),(576,300),(640,264),(688,228),(724,248),(728,285),(730,330),(700,362),(668,374),(620,367),(590,348)],[(735,250),(712,250),(708,212),(722,200),(792,212),(800,240),(812,262),(814,300),(800,322),(770,330),(742,318),(728,290)],[(690,452),(712,425),(735,408),(780,400),(822,386),(838,396),(836,452),(812,488),(775,506),(735,496),(706,474)]],pre=1)
    band=tuple(int(v) for v in np.median(u[2*178:2*190,2*772:2*782].reshape(-1,3),0)); print('band',band); band=(40,165,250)
    cv2.fillPoly(u,[pts([(700,186),(722,168),(760,158),(784,170),(786,198),(700,204)])],band,cv2.LINE_AA); ln(u,a,[(690,208),(716,200),(745,196),(775,200),(796,218)],15)
    hp=[(415,30),(1010,30),(1010,455),(925,455),(915,495),(896,518),(868,541),(850,552),(838,575),(812,604),(799,597),(790,577),(700,580),(640,566),(580,540),(545,516),(528,497),(512,470),(505,436),(418,430),(418,356),(280,356),(280,30)]
    save('barq_hx',u,mul(a,pm(hp)))
def ala():
    u,a=blank('ala_hx','c1',3,(700,470) and (900,540),[[(696,322),(698,262),(738,226),(795,230),(805,285),(848,320),(850,385),(800,412),(735,412),(712,380),(712,335)],[(860,262),(864,218),(880,210),(912,222),(930,242),(952,290),(960,350),(945,358),(922,352),(895,357),(880,352),(866,320)],[(752,432),(765,422),(800,415),(850,440),(930,412),(945,385),(972,390),(975,400),(960,440),(930,492),(880,518),(830,512),(780,475),(758,460)]],pre=1)
    b=load('c1',3); m=M_old('ala_head'); save('ala_hx',u,m)
def M_old(n):
    j=json.load(open('/home/user/whatif/genie/src/art.json'))[n]; im=cv2.imread(f'png/{n}.png',-1); m=np.zeros((3072,3072),np.uint8); w,h=int(round(j['w']*2)),int(round(j['h']*2)); x,y=int(round(j['x']*2)),int(round(j['y']*2)); m[y:y+h,x:x+w]=cv2.resize(im[:,:,3],(w,h)); return m
def noor():
    n='noor_head'; j=json.load(open('/home/user/whatif/genie/src/art.json'))[n]; im=cv2.imread(f'png/{n}.png',-1); u=np.zeros((3072,3072,4),np.uint8); w,h=int(round(j['w']*2)),int(round(j['h']*2)); x,y=int(round(j['x']*2)),int(round(j['y']*2)); u[y:y+h,x:x+w]=cv2.resize(im,(w,h)); a=u[:,:,3].copy(); u=u[:,:,:3].copy(); s=(255,247,251)
    s=tuple(int(v) for v in np.median(u[2*640:2*660,2*840:2*870].reshape(-1,3),0)); SKC['noor_hx']='#%02x%02x%02x'%s[::-1]
    t=np.linspace(0,6.283,40); cv2.fillPoly(u,[pts([(845+81*np.cos(q),513+83*np.sin(q)) for q in t])],s,cv2.LINE_AA)
    cv2.fillPoly(u,[pts([(990,440),(998,405),(1025,383),(1062,376),(1082,410),(1092,455),(1082,495),(1050,512),(1022,502),(1003,485),(990,470)])],s,cv2.LINE_AA); save('noor_hx',u,a)
def crane():
    u,a=blank('crane','c1',1,(780,370),[[(662,196),(666,155),(700,136),(780,148),(792,165),(794,200),(787,228),(750,250),(720,247),(670,218)],[(792,140),(830,132),(842,160),(850,190),(830,214),(806,207),(792,180)],[(700,302),(702,258),(725,246),(775,262),(800,274),(868,284),(868,302),(855,314),(810,328),(760,320),(715,296)]],[([(812,108),(832,136),(846,165),(852,198)],13)],erase=[[(842,90),(905,90),(905,170),(862,190),(850,160),(838,130)]],pre=1)
    s=np.array([int(SKC['crane'][k:k+2],16) for k in (5,3,1)])
    o,oa=load('c1',1); m=mul(oa,pm([(700,296),(702,260),(722,247),(770,265),(806,263),(868,279),(862,291),(835,297),(790,295),(745,284),(722,274),(714,298)])); m[np.abs(o.astype(int)-s).max(2)<60]=0; save('crane_st',o,cv2.GaussianBlur(m,(0,0),1.2))
    H=pm([(480,-5),(980,-5),(980,250),(965,450),(900,470),(800,452),(792,470),(770,458),(735,446),(706,432),(690,380),(650,375),(480,300)]); save('crane_head',u,op_(mul(a,H)))
    b=u.copy(); ba=a.copy(); ba[pm([(480,-5),(980,-5),(980,250),(965,452),(900,474),(806,456),(792,452),(706,418),(690,380),(650,375),(480,300)])>127]=0; poly(b,ba,[(704,390),(800,400),(796,462),(708,428)],(246,226,236)); ln(b,ba,[(703,388),(708,430)],13); arm=[(956,320),(1230,320),(1230,830),(975,830),(972,640),(974,600),(966,560),(956,500)]; ba[pm(arm)>127]=0; ln(b,ba,[(940,486),(958,520),(969,600),(968,680)],14); save('crane_body',b,ba)
    t=ba.copy(); t[pm([(300,965),(1200,965),(1200,1536),(300,1536)])>127]=0; t2=np.maximum(t,mul(ba,pm([(560,900),(660,900),(655,1040),(560,1040)]))); t2=np.maximum(t2,mul(ba,pm([(870,900),(1000,900),(1000,1045),(880,1045)]))); save('crane_top',b,t2); save('crane_shoe',u,mul(a,pm([(735,1402),(800,1404),(880,1396),(1060,1400),(1060,1510),(735,1510)])))
def khat():
    u,a=blank('khat','c1',2,(860,720),[[(468,628),(476,605),(478,545),(508,498),(560,483),(655,493),(668,540),(692,590),(690,640),(665,688),(610,703),(555,693),(512,655)],[(708,500),(710,440),(745,403),(800,403),(832,440),(850,462),(866,480),(878,492),(878,560),(845,618),(800,638),(750,628),(726,592),(722,540)],[(620,712),(632,698),(720,710),(780,680),(802,652),(820,668),(807,730),(787,785),(740,803),(690,788),(652,752)]],pre=1)
    save('khat_head',u,op_(mul(a,pm([(380,100),(880,100),(965,500),(990,560),(985,640),(956,660),(948,720),(926,768),(890,806),(850,830),(800,850),(690,864),(590,850),(520,818),(478,792),(462,762),(380,752),(340,600),(350,400)]))))
    ba=a.copy(); ba[pm([(0,0),(1536,0),(1536,1536),(1000,1536),(912,1000),(908,800),(880,806),(720,850),(600,840),(560,870),(592,900),(592,955),(480,1010),(300,1100),(300,1536),(0,1536)])>127]=0; save('khat_body',u,ba)
def king(): blank('x_king','c3',3,(650,330),[[(662,285),(666,235),(698,198),(775,194),(806,198),(808,265),(820,280),(812,325),(770,330),(735,324),(700,320),(688,308)],[(820,222),(822,182),(850,163),(885,160),(905,175),(925,205),(930,225),(944,262),(940,290),(900,302),(868,303),(852,290),(840,262)]],[([(897,150),(918,167),(934,192),(941,218)],13)])
def general(): blank('x_general','c3',4,(690,470),[[(706,268),(713,225),(748,206),(850,208),(870,235),(870,262),(857,310),(815,320),(780,314),(750,297),(742,280)],[(870,222),(893,213),(923,172),(945,170),(958,185),(966,210),(964,225),(966,262),(945,298),(915,302),(893,287),(878,260)]],[([(938,160),(960,180),(977,207)],13)])
def soldier(): blank('x_soldier','c3',5,(560,520),[[(530,365),(533,300),(548,288),(612,284),(632,320),(627,345),(622,395),(590,412),(558,397)],[(658,335),(688,298),(740,284),(787,312),(784,335),(777,380),(750,417),(715,422),(693,412),(668,370)],[(568,458),(576,437),(690,430),(720,440),(714,470),(692,522),(640,554),(598,537),(583,490)]])
def melon(): blank('x_melon','c4',0,(700,480),[[(716,352),(728,298),(770,278),(850,298),(874,325),(874,385),(880,420),(862,457),(820,468),(772,452),(728,417),(733,398)],[(896,322),(902,285),(945,253),(985,268),(1000,300),(1012,365),(988,385),(983,420),(960,437),(930,422),(910,388)]])
def oldal():
    u,a=blank('old','c1',5,(620,260),[[(528,294),(531,250),(558,203),(605,173),(642,188),(642,215),(692,268),(692,302),(677,327),(600,344),(550,334),(546,316)],[(671,184),(677,161),(712,165),(762,200),(776,222),(787,242),(781,262),(760,271),(728,271),(702,262),(692,232)]],pre=1)
    g=tuple(int(v) for v in np.median(u[2*500:2*520,2*700:2*760].reshape(-1,3),0)); m=[(650,392),(690,391),(800,360),(815,350),(820,400),(806,460),(772,492),(730,492),(678,456)]; poly(u,a,m,g)
    H=pm([(300,0),(900,0),(980,560),(900,640),(780,655),(715,628),(640,616),(590,590),(545,520),(500,510),(420,505),(330,540),(250,430)]); save('old_head',u,op_(mul(a,H)))
    b=u.copy(); ba=a.copy(); ba[pm([(200,0),(900,0),(980,560),(900,652),(790,646),(700,606),(640,600),(590,572),(545,500),(500,500),(420,498),(200,540)])>127]=0; poly(b,ba,[(545,490),(840,600),(840,660),(600,640),(520,540)],(60,150,225)); save('old_body',b,ba)
F=[student,woman,bro,girl,police,host,barq,ala,noor,crane,khat,king,general,soldier,melon,oldal]
def run(i): M.clear();SKC.clear();F[i]();return dict(M),dict(SKC)
if __name__=='__main__':
    w=[f for f in F if len(sys.argv)<2 or f.__name__ in sys.argv[1:]]; J='t/art3.json'; o=json.load(open(J)) if os.path.exists(J) else {'M':{},'S':{}}
    with mp.Pool(3) as p:
        for m,s in p.imap(run,[F.index(f) for f in w]): o['M'].update(m);o['S'].update(s)
    json.dump(o,open(J,'w')); print(o['S'])
