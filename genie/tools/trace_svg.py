"""Trace every cut-out layer PNG into a real vector SVG (sharp at any zoom).
Flatten to a small palette, smooth each colour region's border, then fit splines.
usage: trace_svg.py <png dir> <svg dir> <jobs> [name ...]"""
import sys,os,glob,time,cv2,numpy as np,vtracer
from multiprocessing import Pool
K=30
def flat(im,k=K,sig=2.0,ink=46):
    al=im[:,:,3]; m=al>127; solid=(al>250).astype(np.uint8); c=im[:,:,:3].copy()
    for _ in range(8):   # bleed solid colour outwards so no pale rim is traced
        d=cv2.dilate(solid,np.ones((3,3),np.uint8)); new=(d>0)&(solid==0); s=cv2.blur((c*solid[...,None]).astype(np.float32),(3,3)); w=cv2.blur(solid.astype(np.float32),(3,3)); c[new]=(s[new]/w[new][:,None]).astype(np.uint8); solid=d
    c=cv2.bilateralFilter(c,9,22,5); lab=cv2.cvtColor(c,cv2.COLOR_BGR2LAB).astype(np.float32)
    # palette from flat areas only, so the soft pixels between two colours never become a colour
    g=cv2.morphologyEx(lab,cv2.MORPH_GRADIENT,np.ones((5,5),np.uint8)).max(2); src=lab[m&(g<9)]; src=src if len(src)>4000 else lab[m]
    rng=np.random.default_rng(1); sm=src[rng.choice(len(src),min(60000,len(src)),replace=False)]; cv2.setRNGSeed(3)
    k=min(k,max(2,len(np.unique((sm/6).astype(int),axis=0)))); _,_,C=cv2.kmeans(sm,k,None,(3,40,.3),3,cv2.KMEANS_PP_CENTERS)
    keep=[]; dk=C[C[:,0]<ink]                      # all near-black shades become one ink; near-identical colours merge
    if len(dk): keep.append(np.float32(dk[np.abs(dk[:,0]-np.median(dk[:,0])).argmin()]))
    for q in C[C[:,0]>=ink]:
        if all(np.linalg.norm(q-r)>8 for r in keep): keep.append(q)
    C=np.array(keep,np.float32); best=np.full(m.shape,-1,np.float32); L=np.zeros(m.shape,np.uint8); D=np.stack([((lab-q)**2).sum(2) for q in C]); N=D.argmin(0)
    for i in range(len(C)):                       # smoothed vote = clean, round region borders
        v=cv2.GaussianBlur((N==i).astype(np.float32),(0,0),sig); u=v>best; best[u]=v[u]; L[u]=i
    pal=cv2.cvtColor(np.clip(C,0,255).astype(np.uint8)[None],cv2.COLOR_LAB2BGR)[0]
    a=(cv2.GaussianBlur(al.astype(np.float32),(0,0),2.6)>127).astype(np.uint8)*255; return np.dstack([pal[L],a])
def one(a):
    p,o,px=a; im=cv2.imread(p,-1); n=os.path.basename(p)[:-4]; t=time.time(); H,W=im.shape[:2]
    f=flat(im,ink=62 if n=='noor_body' else 46); q=o+'/'+n+f'.tmp{os.getpid()}.png'; cv2.imwrite(q,f); s=o+'/'+n+'.svg'
    vtracer.convert_image_to_svg_py(q,s,colormode='color',hierarchical='stacked',mode='spline',filter_speckle=8,color_precision=8,layer_difference=0,corner_threshold=80,length_threshold=6.0,splice_threshold=50,path_precision=1)
    os.remove(q); x=open(s).read(); i=x.index('<svg'); x=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" preserveAspectRatio="none">'+x[x.index('>',i)+1:]; open(s,'w').write(x)
    return n,x.count('<path'),f'{len(x)//1024}K',round(time.time()-t,1)
if __name__=='__main__':
    d,o,j=sys.argv[1],sys.argv[2],int(sys.argv[3]); os.makedirs(o,exist_ok=True); L=[f'{d}/{n}.png' for n in sys.argv[4:]] or sorted(glob.glob(d+'/*.png'))
    with Pool(j) as P:
        for r in P.imap_unordered(one,[(p,o,0) for p in L]): print(*r,flush=True)
