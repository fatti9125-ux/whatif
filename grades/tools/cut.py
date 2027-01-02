# cut the puppet parts out of the upscaled character sheets, repair what the arms covered, and trace them to vectors.
# usage: cut.py <dir with NN.png upscaled x4> <art out dir> [part ...]      coordinates below are sheet pixels
import sys,os,cv2,numpy as np,vtracer,tempfile
from multiprocessing import Pool
SRC,OUT=sys.argv[1],sys.argv[2]; Z=4; INK=(18,3,14)
def hexc(h):
    if h[0]=='@':
        x,y=map(int,h[1:].split(',')); q=I[CUR[0]][0][(y-3)*Z:(y+4)*Z,(x-3)*Z:(x+4)*Z].reshape(-1,3); return tuple(int(v) for v in np.median(q,0))
    return tuple(int(h[i:i+2],16) for i in (5,3,1))
CUR=['']
def smooth(p,closed,n=8):
    p=np.array(p,float); N=len(p); o=[]
    for i in range(N if closed else N-1):
        a,b,c,d=[p[(i+k)%N] if closed else p[min(max(i+k,0),N-1)] for k in(-1,0,1,2)]
        for u in np.arange(n)/n: o.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    if not closed:o.append(p[-1])
    return np.array(o)
I={}
def sheet(k):
    if k not in I:
        im=cv2.imread(f'{SRC}/{k}.png'); im=cv2.copyMakeBorder(im,0,0,0,0,cv2.BORDER_REPLICATE); w=(im.min(2)>238).astype(np.uint8); m=np.zeros((w.shape[0]+2,w.shape[1]+2),np.uint8); f=w.copy()
        for x in range(0,w.shape[1],40):
            for y in (2,w.shape[0]-3):
                if f[y,x]==1: cv2.floodFill(f,m,(x,y),2)
        I[k]=(im,f==2)
    return I[k]
# name: (sheet, mask polygon | [polygons], operations)
#  ('e',poly) erase to nothing  ('f',colour,poly) fill  ('F',colour,poly) fill with straight corners  ('l',pts[,w[,colour]]) line  ('m',xc,x0,y0,x1,y1) mirror the box about xc

mir=lambda p,x2:[(x2-x,y) for x,y in p]
def el(x,y,a,b,n=14,r=0): return [(x+a*np.cos(t)*np.cos(r)-b*np.sin(t)*np.sin(r),y+a*np.cos(t)*np.sin(r)+b*np.sin(t)*np.cos(r)) for t in np.arange(n)/n*2*np.pi]
bx=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
W='#ffffff'
P={
# heads: painted eyes, brows and mouths are cleared so that live ones can act
'mom_head':('05',[(552,500),(600,488),(690,488),(704,560),(704,600),(680,612),(644,605),(630,607),(618,613),(600,616),(552,600)],[('f','@640,590',[(653,521),(663,520),(672,529),(677,541),(679,552),(681,566),(681,580),(675,591),(660,598),(642,597),(628,591),(623,582),(622,568),(621,556),(627,547),(638,538),(646,529)]),('f','@640,590',[(662, 516), (672, 524), (679, 538), (682.5, 553), (684, 568), (681, 583), (673, 594), (660, 601), (646, 602), (640, 596), (640, 560), (655, 521)]),('l',[(662, 516), (672, 524), (679, 538), (682.5, 553), (684, 568), (681, 583), (673, 594), (660, 601), (646, 602)],5.2)]),
'bell_head':('05',[(584,8),(716,8),(716,110),(690,126),(664,126),(640,119),(634,112),(584,112)],[('f','@650,100',[(645,46),(655,39),(668,38),(680,41),(688,48),(692,60),(694,75),(694,92),(690,103),(682,110),(665,111),(655,107),(648,97),(643,92),(638,78),(638,62),(642,54)]),('e',[(697,57),(718,57),(718,93),(697,93)]),('l',[(689,42),(694,55),(697,72),(698.5,88),(697,101)],5),('f','@650,100',[(640, 27), (658, 24), (676, 28), (688, 39), (694, 54), (697.5, 72), (698.5, 90), (695, 106), (686, 118), (671, 124.5), (655, 123), (642, 115), (634, 103), (640, 90), (632, 80), (630, 60), (630, 40)]),('l',[(640, 27), (658, 24), (676, 28), (688, 39), (694, 54), (697.5, 72), (698.5, 90), (695, 106), (686, 118), (671, 124.5), (655, 123), (642, 115), (634, 103)],5.2)]),
'dl2_head':('06',[(98,20),(200,20),(222,36),(252,58),(274,100),(274,130),(262,158),(246,152),(222,158),(190,154),(164,148),(98,148)],[('f','@190,140',[(173,74),(184,61),(205,58),(230,59),(244,68),(252,84),(257,97),(259,115),(253,130),(238,138),(222,142),(205,140),(190,128),(178,110),(171,95)]),('f','@190,140',[(166,140),(200,135),(246,130),(258,130),(244,150),(222,157),(196,154),(166,147)]),('l',[(162,146),(178,152),(200,157.5),(222,159),(242,153),(257,139),(264,122)],5),('f','@190,140',[(205, 52), (226, 54), (245, 62), (257, 77), (263, 96), (266, 114), (262, 135), (240, 135), (190, 90), (190, 62)]),('l',[(205,52),(226,54),(245,62),(257,77),(264,96),(266.5,114),(263,130),(253,144),(238,154),(222,159)],5.2)]),
'bk_head':('06',[(700,462),(850,462),(884,540),(884,610),(870,612),(858,628),(820,634),(794,630),(770,612),(700,600)],[('f','@795,590',[(788,556),(798,546),(814,542),(828,540),(838,534),(852,535),(862,545),(866,562),(863,588),(855,602),(838,607),(815,603),(800,588),(790,570)]),('f','@795,590',[(856, 532), (868, 548), (877, 565), (881, 585), (877, 606), (863, 623), (842, 632), (818, 633), (796, 626), (778, 612), (785, 590), (800, 560)]),('l',[(856, 532), (868, 548), (877, 565), (881, 585), (877, 606), (863, 623), (842, 632), (818, 633), (796, 626), (778, 612)],5.2)]),
'pi_head':('06',[(72,464),(220,464),(222,600),(206,610),(190,614),(160,614),(142,604),(72,604)],[('f','@150,595',[(145,560),(149,549),(165,546),(180,550),(186,543),(200,537),(210,544),(209,565),(207,585),(196,600),(178,602),(163,593),(157,576),(148,567)]),('f','@150,595',[(203, 528), (210, 541), (217, 552), (220, 566), (219, 583), (211, 599), (196, 609), (175, 613), (155, 608), (137, 594), (150, 575), (170, 548)]),('l',[(203, 528), (210, 541), (217, 552), (220, 566), (219, 583), (211, 599), (196, 609), (175, 613), (155, 608), (137, 594)],5.2)]),
'girl_head':('07',[(76,502),(255,502),(262,530),(296,590),(296,645),(272,645),(262,630),(240,635),(222,633),(206,631),(198,640),(172,642),(164,670),(76,670)],[('f','@215,605',[(222,532),(234,541),(252,541),(260,548),(266,562),(270,580),(268,600),(261,614),(245,622),(225,622),(212,612),(206,598),(200,580),(198,567),(205,553),(214,545)]),('f','@215,605',[(252, 532), (262, 544), (269, 560), (272, 580), (269, 600), (259, 617), (241, 629), (222, 631), (206, 626), (208, 600), (215, 550)]),('l',[(252, 532), (262, 544), (269, 560), (272, 580), (269, 600), (259, 617), (241, 629), (222, 631), (206, 626)],5.2)]),
'boy_head':('07',[(408,482),(576,482),(576,560),(560,600),(530,620),(500,619),(486,613),(472,606),(408,610)],[('f','@485,595',[(479,545),(484,532),(503,529),(518,533),(530,534),(543,540),(549,553),(551,573),(546,590),(530,603),(510,606),(495,597),(487,580),(479,562)]),('f','@485,595',[(545, 538), (552, 553), (555, 572), (551, 592), (537, 609), (514, 617), (491, 611), (473, 596), (484, 570), (500, 540)]),('l',[(545, 538), (552, 553), (555, 572), (551, 592), (537, 609), (514, 617), (491, 611), (473, 596)],5.2)]),
# whole figures that bend
'bride':('06',[(355,472),(562,472),(562,520),(572,545),(578,600),(584,640),(600,650),(612,680),(612,720),(648,842),(640,870),(592,890),(420,890),(355,850)],[('f','#fde0da',[(494,530),(508,522),(530,530),(540,518),(556,525),(566,545),(566,568),(552,578),(549,600),(538,612),(526,608),(524,588),(528,576),(510,581),(495,572),(488,556),(489,540)]),('l',[(558,518),(566,535),(570.5,555),(571,575),(566,595),(556,608)],4.4),('e',[(355,886.5),(648,886.5),(648,892),(355,892)])]),
'pen':('08',[(18,92),(112,92),(124,126),(172,124),(200,200),(190,240),(218,320),(218,370),(200,412),(18,412)],[('f',W,[(86,160),(92,148),(104,143),(118,146),(130,162),(137,176),(131,192),(118,203),(104,203),(90,195),(83,180)]),('f',W,[(134,160),(137,150),(148,143),(160,148),(168,160),(169,172),(162,183),(154,181),(142,180),(135,172)]),('e',[(125,104),(170,104),(170,126),(150,131),(140,128.5),(125,128.5)]),('l',[(116,131),(128,131),(140,132),(152,137),(160,143)],5),('e',[(18,409.5),(218,409.5),(218,413),(18,413)])]),
'penW':('08',[(248,112),(390,112),(400,150),(488,230),(488,290),(440,300),(462,320),(460,400),(330,410),(290,408),(298,370),(284,330),(300,304),(248,304)],[('f',W,[(328,192),(334,180),(350,172),(368,178),(374,190),(362,192),(350,186),(340,190),(333,200)]),('e',[(359,394),(470,394),(470,412),(359,412)]),('e',[(240,406),(470,406),(470,412),(240,412)]),('f',W,[(380,184),(384,170),(396,164),(410,170),(412,180),(400,178),(390,180),(384,188)])]),
'cam':('08',[(485,340),(485,410),(805,410),(805,120),(774,120),(768,150),(752,130),(735,120),(725,92),(640,92),(615,145),(615,190),(660,200),(560,200)],[('f','@700,203',[(683,160),(686,148),(698,142),(716,145),(726,155),(732,168),(734,180),(727,193),(712,196),(697,192),(687,178)]),('f',W,[(733,160),(734,150),(742,145),(752,149),(756,160),(748,163),(740,168),(735,172)]),('e',[(727,118),(757,118),(757,138),(743,139),(734,143),(730,149),(723,145),(722,133)]),('l',[(719,131),(723,140),(729,152)],5)]),
'cam_mz':('08',[(733,174),(742,169.5),(752,165),(760,162),(768,160),(800,160),(802,236),(770,236),(740,214),(733,196)],[]),
'camT':('08',[(810,411),(810,250),(835,190),(880,150),(890,110),(905,96),(930,96),(980,150),(940,110),(938,58),(962,30),(985,10),(1055,12),(1062,40),(1070,60),(1108,90),(1108,142),(1070,160),(1070,250),(1056,412)],[('f','@1015,112',[(998,68),(1002,55),(1016,52),(1030,57),(1040,66),(1046,80),(1046,92),(1038,103),(1024,106),(1010,102),(1001,88)]),('f',W,[(1045,72),(1047,62),(1054,58),(1063,62),(1067,71),(1058,75),(1050,80),(1046,84)]),('e',[(1040,32),(1068,32),(1068,50),(1054,52),(1046,56),(1042,62),(1036,58),(1035,45)]),('l',[(1032,44),(1036,54),(1041,64)],5)]),
'camT_mz':('08',[(1045,88),(1054,82),(1064,77),(1078,74),(1106,74),(1108,148),(1078,146),(1052,126),(1045,110)],[]),
'go1':('08',[(1112,412),(1112,210),(1165,205),(1165,70),(1330,70),(1376,170),(1376,200),(1344,200),(1344,300),(1312,300),(1312,412)],[('f','#fdf6ea',[(1254,158),(1266,146),(1282,148),(1296,160),(1302,176),(1298,190),(1284,200),(1266,196),(1257,182)]),('f','#fdf6ea',[(1303,162),(1308,150),(1318,146),(1328,154),(1332,168),(1331,181),(1322,183),(1310,186),(1304,176)])]),
'go1_mz':('08',[(1303,192),(1309,188.5),(1318,184),(1330,183),(1339,186),(1344,193),(1342,240),(1300,240),(1278,206),(1294,200)],[]),
'go2':('08',[(1378,412),(1378,270),(1395,220),(1440,215),(1430,150),(1436,75),(1600,70),(1662,150),(1650,190),(1630,205),(1624,310),(1580,310),(1580,412)],[('f',W,[(1530,180),(1532,166),(1546,163),(1558,170),(1570,182),(1578,193),(1572,203),(1556,206),(1540,203),(1532,193)]),('f',W,[(1582,182),(1582,166),(1590,154),(1602,156),(1608,168),(1608,184),(1598,187),(1590,191),(1584,190)])]),
'go2_mz':('08',[(1582,196),(1590,193),(1602,189),(1615,189),(1632,196),(1624,268),(1590,268),(1548,204),(1566,207)],[]),
'pig':('08',[(8,528),(108,528),(140,560),(200,555),(240,590),(308,575),(308,690),(250,735),(200,730),(165,785),(110,785),(104,812),(8,812)],[('f',W,[(163,600),(168,590),(180,585),(192,592),(197,605),(192,612),(180,610),(168,614)]),('f',W,[(203,602),(206,592),(216,588),(226,594),(228,604),(218,604),(210,605)])]),
# the chattering teeth: two jaws
'te_top':('08',[(1394,640),(1460,600),(1560,585),(1626,600),(1630,655),(1618,668),(1606,676),(1590,674),(1570,675),(1554,676),(1540,680),(1520,684),(1507,688),(1492,691),(1478,692),(1470,697),(1452,702),(1446,710),(1434,715),(1420,710),(1412,690),(1394,690)],[('f','#ff5c84',[(1464,618),(1480,610),(1500,606),(1540,600),(1580,600),(1584,612),(1572,622),(1548,626),(1530,628),(1508,636),(1484,632)]),('e',[(1455,530),(1586,530),(1586,594),(1560,594),(1540,595),(1500,602),(1468,611),(1455,614)]),('l',[(1462,617),(1480,609),(1510,602),(1545,597.5),(1580,597)],6)]),
'te_bot':('08',[(1410,812),(1410,730),(1424,716),(1446,716),(1452,732),(1480,736),(1510,735),(1560,735),(1566,728),(1596,722),(1600,712),(1626,712),(1636,750),(1636,812)],[('F','#ff5c84',[(1421.5,757),(1429,757),(1429,776),(1423,776)])]),
}
FLOWF='bride pen penW cam camT go1 go2 pig'.split()
MG={'go1':9,'go2':14,'dl2_head':14}; SG={'bride':2.0,'dl2_head':2.2}
HOLE={'camT':[(873,350),(925,340),(975,350)],'pen':[(125,393)],'go1':[(1212,370),(1157,380),(1262,112)],'go2':[(1430,370),(1477,366),(1480,140)],'penW':[],'pig':[]}
SHD={n:(228,152,184) for n in ('pen','penW','cam','camT','go1','go2','bride')}
P={k:v for k,v in P.items() if v}
def go(n):
    k,poly,ops=P[n]; CUR[0]=k; im,paper=sheet(k); p=np.array(poly,float); x0,y0=np.floor(p.min(0)-6).astype(int); x1,y1=np.ceil(p.max(0)+6).astype(int); x0=max(x0,0);y0=max(y0,0)
    a=im[y0*Z:y1*Z,x0*Z:x1*Z].copy(); bg=paper[y0*Z:y1*Z,x0*Z:x1*Z].copy(); h,w=a.shape[:2]; S=lambda q:np.round((np.array(q,float)-[x0,y0])*Z*16).astype(np.int32)
    for o in ops:
        if o[0]=='y':
            w3=(a.min(2)>200); w3[:int(h*.45)]=False; N,LL,st,_=cv2.connectedComponentsWithStats(w3.astype(np.uint8))
            for i in range(1,N):
                if st[i,4]<2600: a[cv2.dilate((LL==i).astype(np.uint8),np.ones((5,5)))>0]=(40,214,255)
            continue
        if o[0]=='m':
            xc,ax,ay,bx,by=o[1:]; ax,bx=(ax-x0)*Z,(min(bx,x1)-x0)*Z; ay,by=(max(ay,y0)-y0)*Z,(min(by,y1)-y0)*Z; c=(xc-x0)*Z*2; q=a[ay:by,ax:bx][:,::-1]; qb=bg[ay:by,ax:bx][:,::-1]; l=c-bx; cut=max(0,-l); a[ay:by,l+cut:l+q.shape[1]]=q[:,cut:]; bg[ay:by,l+cut:l+q.shape[1]]=qb[:,cut:]
        elif o[0] in 'fF' and len(o[2]): q=S(smooth(o[2],True) if o[0]=='f' else o[2]); cv2.fillPoly(a,[q],hexc(o[1]),cv2.LINE_AA,4); m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[q],1,8,4); bg[m>0]=False
        elif o[0]=='e': q=np.zeros((h,w),np.uint8); cv2.fillPoly(q,[S(o[1])],1,8,4); bg[q>0]=True
        elif o[0]=='l': q=S(smooth(o[1],False)); t=round((o[2] if len(o)>2 else 5)*Z); cv2.polylines(a,[q],False,hexc(o[3]) if len(o)>3 else INK,t,cv2.LINE_AA,4); m=np.zeros((h,w),np.uint8); cv2.polylines(m,[q],False,1,t,8,4); bg[m>0]=False
    if n in FLOWF:  # crumbs of the painted brows and lids that the patches missed
        pz=np.zeros((h,w),np.uint8)
        for o in ops:
            if o[0]=='f': cv2.fillPoly(pz,[S(smooth(o[2],True))],1,8,4)
        near=cv2.dilate(pz,cv2.getStructuringElement(2,(57,57))); dk=((a.astype(int).sum(2)<400)).astype(np.uint8); N,LL,st,_=cv2.connectedComponentsWithStats(dk)
        for i in range(1,N):
            if st[i,4]<1500 and (near[LL==i]>0).mean()>.6: a[cv2.dilate((LL==i).astype(np.uint8),np.ones((13,13)))>0]=hexc(next(o[1] for o in ops if o[0]=='f'))
    m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[S(poly)],255,cv2.LINE_AA,4)
    if ops:  # keep repaired outlines whole
        for o in ops:
            if o[0]=='l': cv2.polylines(m,[S(smooth(o[1],False))],False,255,round((o[2] if len(o)>2 else 5)*Z),cv2.LINE_AA,4)
    b=cv2.dilate(bg.astype(np.uint8),np.ones((3,3),np.uint8)); m[b>0]=0
    if n[:2]=='h_':  # a hand: the biggest skin-coloured piece plus the ink around it
        q=a.astype(int); cp=cv2.fillPoly(np.zeros((h,w),np.uint8),[S(poly)],1,8,4); sk=((q[...,2]>185)&(q[...,2]-q[...,1]>6)&(q[...,1]>140)&(q[...,0]>(125 if k!='02' else 150))&(cp>0)).astype(np.uint8); sk=cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((5,5))); J=cv2.morphologyEx(sk,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(27,27))) if n[2:] in('fist','grip','thumb','up','point','palm','yawn') else sk; N,L,s,_=cv2.connectedComponentsWithStats(J); L=((L==1+s[1:,4].argmax())&((sk>0)|(q.sum(2)<330))).astype(np.uint8); el=lambda r:cv2.getStructuringElement(2,(2*r+1,2*r+1))
        core=cv2.morphologyEx(cv2.copyMakeBorder(L,40,40,40,40,0),cv2.MORPH_CLOSE,el(11))[40:-40,40:-40]; core=((cv2.GaussianBlur(core*255,(0,0),3)>127)).astype(np.uint8); m=cv2.dilate(core,el(20))*255; ink=(q.sum(2)<330)|(core==0); a[ink]=INK; mid=~ink&(L==0); base=np.median(a[L>0],0).astype(np.uint8); a[mid]=base; bg[:]=False
    if n=='y_bow': m[cv2.dilate((a.min(2)>120).astype(np.uint8),np.ones((5,5)))>0]=0
    if n in('f_hair','s_hair','b_hair'): m[cv2.dilate((a.min(2)>205).astype(np.uint8),np.ones((9,9)))>0]=0
    if n in HOLE:
        w3=((a.min(2)>238)&(a.max(2).astype(int)-a.min(2)<9)).astype(np.uint8); w3=cv2.morphologyEx(w3,cv2.MORPH_OPEN,np.ones((9,9))); N,LL,st,_=cv2.connectedComponentsWithStats(w3)
        for X,Y in HOLE[n]:
            cy,cx=int((Y-y0)*Z),int((X-x0)*Z); i=LL[cy,cx]
            if not i:
                ys,xs=np.nonzero(LL[max(0,cy-64):cy+64,max(0,cx-64):cx+64])
                if len(ys): j=((ys-min(cy,64))**2+(xs-min(cx,64))**2).argmin(); i=LL[max(0,cy-64)+ys[j],max(0,cx-64)+xs[j]]
            if i: m[cv2.dilate((LL==i).astype(np.uint8),np.ones((11,11)))>0]=0
            else: print('no hole',n,X,Y)
    if n in SHD:
        q=a.astype(int); sd=((abs(q-np.array(SHD[n]))).max(2)<42).astype(np.uint8); sd[:int(h*(.94 if n not in('camT','go1','go2') else .9))]=0; sd=cv2.morphologyEx(sd,cv2.MORPH_OPEN,np.ones((9,9))); m[cv2.dilate(sd,np.ones((13,13)))>0]=0
    if n in('n_dent',):  # drop the soft floor shadow and the paper between the legs
        q=a.astype(int); lo=q.min(2); fl=(lo>205)&(q.max(2)-lo<26); fl[:int(h*(.62 if n!='kevin' else .8))]=False; N,L,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(fl.astype(np.uint8),2,np.ones((5,5)))); bad=np.zeros((h,w),np.uint8)
        for i in range(1,N):
            c=np.median(q[L==i],0); b0=(m[L==i]>0).any(); y1_=st[i,1]+st[i,3]
            if (c[2]-c[0]>3 and y1_>h-60 and not(n=='n_dent' and c.min()>244)) or (c.min()>248 and n!='n_dent'): bad[L==i]=1
        m[cv2.dilate(bad,np.ones((7,7)))>0]=0
    if n in FLOWF or n.endswith('_head'):  # loose crumbs (sparks, splashes) round the figure go
        N,LL,st,_=cv2.connectedComponentsWithStats((m>127).astype(np.uint8)); big=st[1:,4].max()
        for i in range(1,N):
            if st[i,4]<big*.02: m[cv2.dilate((LL==i).astype(np.uint8),np.ones((9,9)))>0]=0
    # flat colours, clean edges
    a=cv2.bilateralFilter(a,9,28,7); px=a[m>128].astype(np.float32); rng=np.random.default_rng(1); s=px[rng.choice(len(px),min(9000,len(px)),False)]; K=7 if n[:2]=='h_' else 16
    cv2.setRNGSeed(3); _,_,C=cv2.kmeans(s,K,None,(3,40,.5),3,cv2.KMEANS_PP_CENTERS); lab=np.zeros((h,w),np.uint8); D=np.stack([((a.astype(np.float32)-c)**2).sum(2) for c in C],2); lab=D.argmin(2).astype(np.uint8); par=list(range(K)); cnt=np.bincount(lab[m>128].ravel(),minlength=K)
    lum=C.sum(1); dk=[i for i in range(K) if C[i].max()<48]
    def root(i):
        while par[i]!=i: i=par[i]
        return i
    for i in range(K):
        for j in range(i):
            if (i in dk and j in dk) or (np.abs(C[i]-C[j]).max()<(MG.get(n,20)) and not(i in dk) and not(j in dk)):
                x,y=root(i),root(j)
                if x!=y: x,y=(x,y) if cnt[x]>=cnt[y] else (y,x); par[y]=x
    for i in dk: C[root(i)]=INK
    lab=np.array([root(i) for i in range(K)],np.uint8)[lab]; lab=cv2.medianBlur(lab,9) if 0 else lab
    v=np.stack([cv2.GaussianBlur((lab==i).astype(np.float32),(0,0),SG.get(n,3.0)) for i in range(K)],2).argmax(2); f=C[v].astype(np.uint8); f[m<128]=(255,0,255) if 0 else f[m<128]
    q=np.dstack([f,np.where(cv2.GaussianBlur(m,(0,0),3.4)>127,255,0).astype(np.uint8)]); t=tempfile.mktemp('.png'); cv2.imwrite(t,q); vtracer.convert_image_to_svg_py(t,f'{OUT}/{n}.svg',colormode='color',hierarchical='stacked',mode='spline',filter_speckle=6,color_precision=8,layer_difference=0,corner_threshold=75,length_threshold=8,splice_threshold=60,path_precision=1); os.remove(t)
    return n,int(x0),int(y0),w,h
if __name__=='__main__':
    import json; cv2.setNumThreads(1); N=sys.argv[3:] or list(P); av=[n for n in N if os.path.exists(f'{SRC}/{P[n][0]}.png')]; av.sort(key=lambda n:P[n][0])
    with Pool(3) as p: R=p.map(go,av,chunksize=4)
    f=f'{OUT}/parts.json'; J=json.load(open(f)) if os.path.exists(f) else {}; J.update({r[0]:list(r[1:3]) for r in R}); json.dump(J,open(f,'w')); print(len(R),'parts; missing sheets:',sorted({P[n][0] for n in N}-{P[n][0] for n in av}))
