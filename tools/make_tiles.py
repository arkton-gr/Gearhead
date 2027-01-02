# εικόνες για τα κουμπιά των κατηγοριών: python3 make_tiles.py <φάκελος με T_*.png>
import sys
from PIL import Image,ImageOps,ImageDraw,ImageFilter,ImageEnhance,ImageChops
R=sys.argv[1]+'/T_';G='../img/';S=(480,352)
fit=lambda im,c=(.5,.5):ImageOps.fit(im.convert('RGB'),S,Image.LANCZOS,centering=c)
def part(f,w,xy):
    bg=Image.new('RGB',S,(13,13,15));g=Image.new('L',S,0);ImageDraw.Draw(g).ellipse((60,-60,520,330),fill=120);bg=Image.composite(Image.new('RGB',S,(74,16,20)),bg,g.filter(ImageFilter.GaussianBlur(70)))
    im=Image.open(G+f+'.webp').convert('RGBA');im=im.resize((w,im.height*w//im.width),Image.LANCZOS);bg.paste(im,xy,im);return bg
T={'eng':part('R',400,(70,-20)),'pic':part('V12',560,(-10,-45)),'tech':fit(Image.open(R+'wheel.png')),'model':fit(Image.open(R+'light.png')),'num':ImageChops.offset(fit(Image.open(R+'side.png')),0,-58)}
T['hist']=ImageEnhance.Brightness(ImageOps.colorize(ImageOps.autocontrast(fit(Image.open(R+'toy.png')).convert('L'),cutoff=(0,.4)),(9,9,10),(238,234,226),(112,109,105))).enhance(1.15)
im=Image.open(R+'race.png').convert('RGB');T['race']=fit(im.crop((40,318,568,705)))
im=Image.open(G+'rear.webp').convert('RGB');T['all']=fit(im.crop((380,20,1280,660)))
# ο φαρδύς «film» μένει εκτός T: render_tiles.py 980 480 110 T_film.png film
Image.open(R+'film.png').convert('RGB').save(G+'c-film.webp',quality=84,method=6)
for k,v in T.items():v.save(f'{G}c-{k}.webp',quality=82,method=6)
W=Image.new('RGB',(1000,1480))
for i,k in enumerate(T):W.paste(T[k],(i%2*490,i//2*362))
W.save('/tmp/as.png')
