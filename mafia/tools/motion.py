# motion.py <low-res film> <offset s> <shots.json> <out.json> : share of the picture that moves, frame by frame, summed per shot
import subprocess,sys,json,numpy as np
W,H=320,180; o=float(sys.argv[2]); S=json.load(open(sys.argv[3])); p=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[1],'-vf',f'scale={W}:{H}','-pix_fmt','gray','-f','rawvideo','-'],stdout=subprocess.PIPE); pr=None; R={}; i=0
while len(b:=p.stdout.read(W*H))==W*H:
    a=np.frombuffer(b,np.uint8).astype(np.int16); T=o+i/30-.15; k=int(np.searchsorted(S,T+.01,'right')-1)
    if pr is not None:
        m=float((np.abs(a-pr)>8).mean())*100
        if m<60: R.setdefault(k,[]).append(round(m,3))
    pr=a; i+=1
json.dump(R,open(sys.argv[4],'w'))
