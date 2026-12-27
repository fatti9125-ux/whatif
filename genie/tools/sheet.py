from PIL import Image,ImageDraw;import glob,sys
S=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 3
f=sorted(glob.glob(S+'/[0-9]*.jpg')); w=1920//n; h=w*9//16
for p in range(0,len(f),n*4):
    im=Image.new('RGB',(1920,h*4))
    for i,q in enumerate(f[p:p+n*4]): im.paste(Image.open(q).resize((w,h)),(i%n*w,i//n*h)); ImageDraw.Draw(im).text((i%n*w+5,i//n*h+5),str(p+i),fill='red')
    im.save(S+f'/sheet{p//(n*4)}.jpg',quality=90)
