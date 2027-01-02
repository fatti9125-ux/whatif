import sys
from PIL import Image
o,*L=sys.argv[1:]; I=[Image.open(f) for f in L]; i=Image.new('RGB',(max(x.width for x in I),sum(x.height for x in I))); y=0
for x in I: i.paste(x,(0,y)); y+=x.height
i.save(o,quality=88)
