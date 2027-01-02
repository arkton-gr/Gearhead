# από τις λήψεις του render_garage.py στις εικόνες του γκαράζ: make_garage.py <φάκελος front> <φάκελος nose>
import sys,glob,os
import numpy as np
from PIL import Image,ImageFilter
F,N=sys.argv[1],sys.argv[2];G=os.path.dirname(os.path.abspath(__file__))+'/../img/g/';os.makedirs(G,exist_ok=True)
W,H=1200,560;y=np.arange(H)[:,None,None]
def crop(f): return Image.open(f).convert('RGB').resize((1200,640)).crop((0,24,1200,584))
fade=np.clip((535-y)/90,0,1);low=np.clip((487-y)/42,0,1)
for f in glob.glob(F+'/p-*.png'):
    a=np.asarray(crop(f)).astype(float)*low;a=np.maximum(a,[9,9,10]);Image.fromarray(a.astype('uint8')).save(G+os.path.basename(f)[:-4]+'.webp',quality=86,method=6)
for f in glob.glob(F+'/n-*.png'):
    b=crop(f);a=np.maximum(np.asarray(b.filter(ImageFilter.GaussianBlur(16))).astype(float),np.asarray(b.filter(ImageFilter.GaussianBlur(5))).astype(float)*.75)*1.15
    x=np.arange(W)[None,:,None];a*=fade*np.clip(x/110,0,1)*np.clip((W-x)/110,0,1);Image.fromarray(a.clip(0,255).astype('uint8')).save(G+os.path.basename(f)[:-4]+'.webp',quality=82,method=6)
if os.path.exists(F+'/mask.png'):
    m=crop(F+'/mask.png').convert('L').filter(ImageFilter.GaussianBlur(.8))
    for f in glob.glob(F+'/w-*.png'):
        b=crop(f);z=Image.composite(b,Image.new('RGB',b.size),m.point(lambda v:255 if v else 0)).convert('RGBA');z.putalpha(m);z.save(G+os.path.basename(f)[:-4]+'.webp',quality=88,method=6)
# το «?» ξεχωρίζει στη μπλε λήψη: λευκό παντού, μαύρο στα άσπρα αμάξια
q=np.asarray(Image.open(N+'/p-blue.png').convert('RGB')).astype(float);z=q.shape[0];box=np.zeros((z,z),bool);box[int(z*.54):int(z*.68),int(z*.45):int(z*.55)]=1
qm=np.clip((q.min(2)/np.maximum(q.max(2),1)-.55)/.3,0,1)*np.clip((q.min(2)-120)/50,0,1)*box;qm=qm[:,:,None]
# μπροστινή όψη για την αρχική, με την ίδια επεξεργασία του make_logo.py
for f in glob.glob(N+'/p-*.png'):
    a=np.asarray(Image.open(f).convert('RGB')).astype(float);n=a.shape[0];c=n//2;x=np.arange(n);far=abs(x-c)>n*.36
    a[:,far&(x<c)]=a[:,::-1][:,far&(x<c)];Y=np.arange(n)[:,None,None];a*=np.clip((n*.80-Y)/(n*.05),0,1)
    a=a*(1-qm)+(np.array([14,14,16]) if any(k in f for k in('white','stripes')) else np.array([250,250,250]))*qm;a=np.maximum(a,[9,9,10]);Image.fromarray(a.clip(0,255).astype('uint8')).resize((1024,1024)).crop((40,270,984,790)).save(G+'f-'+os.path.basename(f)[2:-4]+'.webp',quality=86,method=6)
