# still.py <low-res film> <offset s> : stretches longer than 1 s where the picture hardly changes, and one-frame flashes
import subprocess,sys,numpy as np
W,H=320,180; o=float(sys.argv[2]); p=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[1],'-vf',f'scale={W}:{H}','-pix_fmt','gray','-f','rawvideo','-'],stdout=subprocess.PIPE); F=[]; D=[]; D2=[]
while len(b:=p.stdout.read(W*H))==W*H:
    a=np.frombuffer(b,np.uint8).astype(np.int16); F.append(a); F=F[-3:]; D.append(np.abs(a-F[-2]).mean() if len(F)>1 else 9); D2.append(np.abs(a-F[0]).mean() if len(F)>2 else 9)
s=None
for i,d in enumerate(D+[9]):
    if d<.06: s=i if s is None else s
    else:
        if s is not None and i-s>30: print('still %.1f-%.1f'%(o+s/30,o+i/30))
        s=None
for i in range(2,len(D)):
    if D[i]>12 and D[i-1]>12 and D2[i]<4: print('flash %.2f'%(o+i/30))
