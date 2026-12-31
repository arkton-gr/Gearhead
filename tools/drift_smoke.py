import sys,json,math,numpy as np,cv2,os,glob
sys.path.insert(0,'/tmp/r')
from tm import load,tone
src,dst=sys.argv[1:3];only=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 and sys.argv[3]!='all' else None
os.makedirs(dst,exist_ok=True);meta=json.load(open(src+'/meta.json'));NC=len(meta);FPS=30;END=int(6.4*FPS)
D=math.radians;T=3.3;R_=3.3;L=R_*D(345);a1=D(-50)
ss=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def st(t):
    u=min(1,t/T);rem=L*(1-u)**1.55;al=a1+rem/R_;n=(math.sin(a1),-math.cos(a1));c=(n[0]*R_,n[1]*R_)
    p=np.array([c[0]-math.sin(al)*R_,c[1]+math.cos(al)*R_]);v=L*1.55/T*(1-u)**.55 if u<1 else 0;be=D(48)-D(8)*ss((u-.6)/.4)
    return p,v,al,al-be,u
def wheel(t,x,y):
    p,v,al,psi,u=st(t);a=psi+math.pi/2;ca,sa=math.cos(a),math.sin(a);return np.array([p[0]+x*ca-y*sa,p[1]+x*sa+y*ca]),psi,v,al,u
rng=np.random.default_rng(7)
# υφές καπνού
def fbm(n,seed):
    r=np.random.default_rng(seed);o=np.zeros((n,n),'f4');a=1
    for k in(4,8,16,32,64):o+=a*cv2.resize(r.random((k,k)).astype('f4'),(n,n),interpolation=cv2.INTER_CUBIC);a*=.55
    return (o-o.min())/(o.max()-o.min())
TX=[]
yy,xx=np.mgrid[-1:1:160j,-1:1:160j].astype('f4');rr=np.sqrt(xx**2+yy**2)
for i in range(28):
    f=fbm(160,i);a=np.clip(1.02-rr-.66*(1-f),0,1);a=np.clip(a*1.9,0,1);a=a*a*(3-2*a)*np.clip((1-rr)*4,0,1)
    g=cv2.GaussianBlur(f,(0,0),3);sh=np.clip(.72+.28*(-yy)+2.2*(g-np.roll(g,5,0)),.35,1.35);TX.append((a,sh.astype('f4')))
# σωματίδια
P=[]
for k in range(int(-1.3*FPS),int((T-.05)*FPS)):
    for sub in range(4):
        t=(k+sub/4)/FPS
        for x in(-.98,.98):
            w,psi,v,al,u=wheel(t,x,1.31);inten=(.6+.4*min(1,v/6))*(1-ss((u-.93)/.07))
            if rng.random()>inten:continue
            back=-np.array([math.cos(psi),math.sin(psi)]);mv=np.array([math.cos(al),math.sin(al)])*v
            vel=np.r_[back*rng.uniform(.8,2.4)+mv*.24+rng.normal(0,.35,2),rng.uniform(.25,.75)]
            P.append(dict(t=t+rng.random()/60,p=np.r_[w+rng.normal(0,.08,2),.08],v=vel,l=rng.uniform(1.4,3.0),r=rng.uniform(.75,1.35),a=rng.uniform(.13,.27)*(.6+.4*inten),x=rng.integers(28),rot=rng.uniform(0,360),w=rng.normal(0,28),ph=rng.random(3)*6.3))
print('puffs',len(P))
MK=[[(wheel(k/60,x-.13,1.31)[0],wheel(k/60,x+.13,1.31)[0],k/60) for k in range(int(-1.3*60),int(T*60)+1)] for x in(-.98,.98)]
def proj(M,lens,W,H,pts):
    Mi=np.linalg.inv(np.array(M));q=np.c_[pts,np.ones(len(pts))]@Mi.T;d=-q[:,2];f=lens/36*W
    dd=np.maximum(d,.05);return np.c_[W/2+f*q[:,0]/dd,H/2-f*q[:,1]/dd],d,f
last=None
for f in (only or range(END)):
    out=f'{dst}/{f:03d}.png'
    i=min(f,NC-1)
    if last is None or last[0]!=i:last=(i,*load(f'{src}/{i:03d}.exr'))
    img,Z=last[1].copy(),last[2];H,W=Z.shape;m=meta[i];t=f/FPS;SC=2
    # ίχνη
    mk=np.zeros((H,W),'u1')
    for tr in MK:
        q=[z for z in tr if z[2]<=t]
        if len(q)<2:continue
        A,da,_=proj(m['cam'],m['lens'],W,H,np.array([[*z[0],.004] for z in q]));B,db,_=proj(m['cam'],m['lens'],W,H,np.array([[*z[1],.004] for z in q]))
        for j in range(len(q)-1):
            if min(da[j],db[j],da[j+1],db[j+1])<.4:continue
            cv2.fillConvexPoly(mk,(np.array([A[j],B[j],B[j+1],A[j+1]])*16).round().astype('i4'),int(255*min(1,max(0,(q[j][2]+1.3)/.9))),cv2.LINE_AA,4)
    if mk.any():
        # βάθος δαπέδου ανά εικονοστοιχείο
        M=np.array(m['cam']);fl=m['lens']/36*W;X,Y=np.meshgrid((np.arange(W)+.5-W/2)/fl,(H/2-np.arange(H)-.5)/fl)
        dz=M[2,0]*X+M[2,1]*Y-M[2,2];zf=np.where(dz<-1e-4,-M[2,3]/np.minimum(dz,-1e-4),1e9)
        on=np.clip(1-np.abs(Z-zf)/.12*1.0+.6,0,1);k=cv2.GaussianBlur(mk.astype('f4')/255,(0,0),.8)*on;img*=(1-.62*k)[...,None]
    M=np.array(m['cam']);fl=m['lens']/36*W;X,Y=np.meshgrid((np.arange(W)+.5-W/2)/fl,(H/2-np.arange(H)-.5)/fl)
    dz=M[2,0]*X+M[2,1]*Y-M[2,2];zf=np.where(dz<-1e-4,-M[2,3]/np.minimum(dz,-1e-4),1e9);Zs=np.where(Z>zf-.10-.02*zf*.3,1e9,Z).astype('f4');isfl=cv2.GaussianBlur((Zs>1e8).astype('f4')*(zf<60),(0,0),1.2)
    # καπνός
    al=[]
    for q in P:
        a=t-q['t']
        if a<=0 or a>=q['l']:continue
        dr=(1-math.exp(-1.9*a))/1.9;pos=q['p']+q['v']*np.array([dr,dr,(1-math.exp(-.7*a))/.7]);pos=pos+.12*a*np.sin(q['ph']+a*2.1)
        al.append((pos,a,q))
    if al:
        S,d,fl=proj(m['cam'],m['lens'],W,H,np.array([z[0] for z in al]));S0=proj(m['cam'],m['lens'],W,H,np.array([[z[0][0],z[0][1],0] for z in al]))[0]
        for j in np.argsort(-d):
            if d[j]<1.0:continue
            pos,a,q=al[j];u=a/q['l'];rad=(.2+.8*q['r']*a**.62)*fl/d[j]
            if rad<1.5:continue
            alpha=q['a']*min(1,a/.10)*(1-u)**1.5*(1+.8*max(0,.35-a)/.35)*min(1,(d[j]-1)/1.5)
            n=int(min(rad*2,W*1.4));cx,cy=S[j]
            x0,y0=int(cx-n/2),int(cy-n/2);xa,ya,xb,yb=max(0,x0),max(0,y0),min(W,x0+n),min(H,y0+n)
            if xa>=xb or ya>=yb:continue
            ta,ts=TX[q['x']];Mr=cv2.getRotationMatrix2D((80,80),q['rot']+q['w']*a,n/160);Mr[:,2]+=[cx-80-xa,cy-80-ya]
            sz=(xb-xa,yb-ya);A=cv2.warpAffine(ta,Mr,sz);s_=cv2.warpAffine(ts,Mr,sz,borderValue=.8)
            soft=.35+.3*q['r']*a;w=np.clip((Zs[ya:yb,xa:xb]-d[j])/soft+.5,0,1);w=cv2.GaussianBlur(w,(0,0),max(.6,W/960*1.6))
            gy=S0[j,1]  # γραμμή εδάφους κάτω από το σύννεφο
            up=np.clip((gy-np.arange(ya,yb))/(rad*.55)+.35,0,1)[:,None].astype('f4');w=w*up*up*(3-2*up)
            A=A*alpha*w
            # φως: δεσμίδα πάνω από τον χώρο
            r2=(pos[0]+1.6)**2/30+(pos[1]+1.5)**2/38;li=.5*math.exp(-r2)*(1.12-.18*min(1.5,pos[2]))
            col=np.array([1.0,.975,.96])*li
            # αντανάκλαση στη γυαλιστερή άσφαλτο
            if pos[2]<1.6:
                cy2=2*S0[j,1]-cy;y2=int(cy2-n/2);yc,yd=max(0,y2),min(H,y2+n)
                if yc<yd:
                    M2=cv2.getRotationMatrix2D((80,80),q['rot']+q['w']*a,n/160);M2[:,2]+=[cx-80-xa,cy2-80-yc];B=cv2.warpAffine(ta,M2,(xb-xa,yd-yc))*alpha*.30*isfl[yc:yd,xa:xb]
                    B=B*np.clip((np.arange(yc,yd)-S0[j,1])/(rad*.5)+.3,0,1)[:,None];g_=img[yc:yd,xa:xb];g_+=(col*.55-g_)*B[...,None]
            reg=img[ya:yb,xa:xb];reg+= (col*s_[...,None]-reg)*A[...,None]
    img*=min(1,(f+1)/9)
    o=tone(img)
    o=np.maximum(o,np.array([9,9,10])/255);cv2.imwrite(out,(o[...,::-1]*255+.5).astype('u1'))
