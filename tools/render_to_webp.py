from PIL import Image
import numpy as np,os
d='/home/claude/gearhead/img/';os.makedirs(d,exist_ok=True)
for s,n,(y0,y1,f) in (('front','car',(110,740,560)),('rear','rear',(130,790,620))):
    a=np.asarray(Image.open(f'/tmp/r/F_{s}.png').convert('RGB')).astype(float)[y0:y1]
    y=np.arange(y0,y1)[:,None,None];a*=np.clip((y1-y)/(y1-f),0,1)**1.3
    if n=='car':
        xx=np.arange(1400)[None,:,None];k=np.clip((600-y)/50,0,1);m=np.clip((xx-380)/90,0,1);a*=np.maximum(k,m)
    x=np.arange(1400)[None,:,None];a*=np.clip(np.minimum(x,1399-x)/70,0,1)
    a=np.maximum(a,[9,9,10]);im=Image.fromarray(a.astype('uint8'));im.save(d+n+'.webp',quality=88,method=6);print(n,im.size)
for k in 'I3 I4 I5 I6 V6 V8 V10 V12 B4 B6 W16 R'.split():
    p=f'/tmp/r/F_{k}.png'
    if not os.path.exists(p):print('λείπει',k);continue
    im=Image.open(p).convert('RGBA');al=im.split()[3].point(lambda v:255*(v>12));b=al.getbbox()
    im=im.crop((max(0,b[0]-12),max(0,b[1]-12),min(960,b[2]+12),min(640,b[3]+12)));im.save(d+k+'.webp',quality=86,method=6);print(k,im.size)
