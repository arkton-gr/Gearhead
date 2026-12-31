# από τη λήψη του render_logo.py: συμμετρία, σβήσιμο αντανάκλασης, στρογγυλές γωνίες
from PIL import Image,ImageDraw
import numpy as np,sys
src,d=sys.argv[1],sys.argv[2]
a=np.asarray(Image.open(src).convert('RGB')).astype(float);n=a.shape[0];c=n//2
x=np.arange(n);far=abs(x-c)>n*.36
a[:,far&(x<c)]=a[:,::-1][:,far&(x<c)]          # τα δύο άκρα ίδια
y=np.arange(n)[:,None,None];a*=np.clip((n*.80-y)/(n*.05),0,1)
b=a[int(n*.54):int(n*.68),int(n*.45):int(n*.55)];k=np.clip((b.min(2)/np.maximum(b.max(2),1)-.45)/.35,0,1)[:,:,None];b[:]=b*(1-k)+np.minimum(255,b*1.32)*k   # λευκό «?»
g=np.exp(-(((x-c)/(n*.5))**2+((y[:,:,0]-n*.47)/(n*.42))**2)*1.6)[:,:,None]
a0=a.copy();a=np.maximum(a,8+g*np.array([22,10,11]))
im=Image.fromarray(a.clip(0,255).astype('uint8'));im=im.resize((1024,1024))
w=np.maximum(a0,[9,9,10]);Image.fromarray(w.clip(0,255).astype('uint8')).resize((1024,1024)).crop((40,270,984,790)).save(d+'/img/logo.webp',quality=92)
m=Image.new('L',(4096,4096));ImageDraw.Draw(m).rounded_rectangle((0,0,4095,4095),900,fill=255);m=m.resize((1024,1024),Image.LANCZOS)
im.putalpha(m);im.save(d+'/logo.png');im.crop((40,56,984,1000)).resize((96,96),Image.LANCZOS).save(d+'/img/favicon.png')
