import cv2,numpy as np,sys
A='a/ch1/Approved_Art_References/';B='a/ch2/Approved_Art_References/'
S={'c1':A+'Supporting_Cast_Polished_Reference_1.png','c2':A+'Supporting_Cast_Polished_Reference_2.png','c3':B+'Supporting_Cast_Polished_Reference_3.png','c4':B+'Supporting_Cast_Polished_Reference_4.png','fa':A+'Fatti_Polished_Pose_Reference.png','ba':A+'Barq_Polished_Pose_Reference.png'}
def cut(k,i,scale=6):
    im=cv2.imread(S[k]); x,y=(i%3)*512,(i//3)*512; c=im[y:y+512,x:x+512]
    # upscale with edge-preserving smoothing: crisp ink lines, no jpeg mush
    u=c
    for _ in range(1): u=cv2.bilateralFilter(u,5,18,3)
    u=cv2.resize(u,None,fx=scale,fy=scale,interpolation=cv2.INTER_CUBIC); u=cv2.GaussianBlur(u,(0,0),scale*.42)
    b=cv2.GaussianBlur(u,(0,0),scale*.9); u=np.clip(u.astype(float)+2.2*(u.astype(float)-b),0,255).astype(np.uint8)
    # alpha = everything not reachable paper from the border
    d=np.abs(u.astype(int)-u[4,4].astype(int)).max(2); m=((d<22)*255).astype(np.uint8); h,w=m.shape; ff=np.zeros((h+2,w+2),np.uint8); m2=m.copy()
    for p in [(0,0),(w-1,0),(0,h-1),(w-1,h-1),(w//2,0),(w//2,h-1),(0,h//2),(w-1,h//2)]:
        if m2[p[1],p[0]]==255: cv2.floodFill(m2,ff,p,128)
    a=np.where(m2==128,0,255).astype(np.uint8)
    return u,a
if __name__=='__main__':
    for n,k,i in [('noor','c1',0),('ala','c1',3),('barq','ba',0),('barqt','ba',1),('fat','fa',0),('fatt','fa',1)]:
        u,a=cut(k,i); cv2.imwrite(f'cut/{n}.png',np.dstack([u,a])); g=u.copy(); g[a==0]=(120,190,120); cv2.imwrite(f'cut/{n}_v.jpg',cv2.resize(g,(1536,1536),interpolation=cv2.INTER_AREA))
