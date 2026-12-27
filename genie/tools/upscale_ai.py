import ncnn,numpy as np,cv2,sys,time
def net(m,th):
    n=ncnn.Net(); n.opt.num_threads=th; n.opt.use_vulkan_compute=False; n.load_param(f'esr/x/models/{m}.param'); n.load_model(f'esr/x/models/{m}.bin'); return n
def up4(n,im,tile=192,pad=12):
    h,w=im.shape[:2]; o=np.zeros((h*4,w*4,3),np.uint8); q=cv2.copyMakeBorder(im,pad,pad,pad,pad,cv2.BORDER_REPLICATE)
    for y in range(0,h,tile):
        for x in range(0,w,tile):
            hh,ww=min(tile,h-y),min(tile,w-x); t=q[y:y+hh+2*pad,x:x+ww+2*pad][:,:,::-1].astype(np.float32)/255
            buf=np.ascontiguousarray(t.transpose(2,0,1)); mat=ncnn.Mat(buf).clone(); e=n.create_extractor(); e.input('data',mat); _,r=e.extract('output'); r=np.array(r,copy=True).transpose(1,2,0)[:,:,::-1]
            o[y*4:(y+hh)*4,x*4:(x+ww)*4]=np.clip(r[pad*4:(pad+hh)*4,pad*4:(pad+ww)*4]*255+.5,0,255).astype(np.uint8)
    return o
if __name__=='__main__':
    m,th=sys.argv[1],int(sys.argv[2]); n=net(m,th)
    for a in sys.argv[3:]:
        i,o=a.split('='); t=time.time(); im=cv2.imread(i) if '@' not in i else None
        if im is None: f,k=i.split('@'); im=cv2.imread(f); k=int(k); im=im[k//3*512:k//3*512+512,k%3*512:k%3*512+512]
        cv2.imwrite(o,up4(n,im)); print(o,round(time.time()-t,1),flush=True)
