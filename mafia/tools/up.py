# sheets -> x4, clean edges.  usage: up.py <sheet dir> <out dir>
import sys,glob,os,cv2,numpy as np
from multiprocessing import Pool
def f(p):
    a=cv2.imread(p); a=cv2.bilateralFilter(a,5,18,2); b=cv2.resize(a,None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4); g=cv2.GaussianBlur(b,(0,0),3.2); b=cv2.addWeighted(b,1.9,g,-.9,0); b=cv2.GaussianBlur(b,(0,0),1.2); cv2.imwrite(f'{sys.argv[2]}/{os.path.basename(p)[:2]}.png',b)
if __name__=='__main__':
    with Pool(4) as q: q.map(f,sorted(glob.glob(sys.argv[1]+'/*.png')))
