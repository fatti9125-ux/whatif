# bounce.py <low-res film> [seconds to skip between samples]: lists places where the picture shakes (fast moves that reverse direction)
import subprocess,sys,numpy as np,cv2
W,H=320,180; p=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[1],'-vf',f'scale={W}:{H}','-pix_fmt','gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
prev=None; v=[]; i=0
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H: break
    a=np.frombuffer(b,np.uint8).reshape(H,W)
    if prev is not None:
        d=np.abs(a.astype(int)-prev).mean()
        if d<1.5 or d>45: v.append(0)
        else:
            f=cv2.calcOpticalFlowFarneback(prev,a,None,.5,2,21,2,5,1.1,0)[30:150,60:260,1]; v.append(float(np.median(f)))
    prev=a; i+=1
v=np.array(v)/H*100; out=[]
for k in range(len(v)-12):
    w=v[k:k+12]; s=w[np.abs(w)>1.1]
    if len(s)>3:
        r=int((np.diff(np.sign(s))!=0).sum())
        if r>=2: out.append((k/30,r,round(float(np.abs(w).max()),1)))
last=-9
for t,r,m in out:
    if t-last>.6: print(f'{t:.1f}s reversals {r} peak {m}% of height per frame')
    last=t
print('frames',i,'shaky spots',len(out))
