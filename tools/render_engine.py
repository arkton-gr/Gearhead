import bpy,sys,math,mathutils,bmesh
from mathutils import Vector as V
kind,W,H,S,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(n,c,m,r,coat=0,tr=0):
    x=bpy.data.materials.new(n);x.use_nodes=True;b=x.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Metallic'].default_value=m;b.inputs['Roughness'].default_value=r;b.inputs['Coat Weight'].default_value=coat
    if tr:b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=1.12
    return x
AL=mat('al',(.78,.79,.81),1,.24);ST=mat('st',(.3,.305,.32),1,.27);RED=mat('red',(.6,.004,.008),.45,.25,1);DK=mat('dk',(.012,.012,.014),.3,.4);GL=mat('gl',(.9,.95,1),0,.03,0,1)
def fin(o,m,bev=.02):
    o.data.materials.append(m)
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3;q.limit_method='ANGLE'
    for p in o.data.polygons:p.use_smooth=True
    w=o.modifiers.new('w','WEIGHTED_NORMAL');return o
def cyl(p,q,r,m,bev=.02,vs=72):
    p,q=V(p),V(q);bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=(q-p).length,vertices=vs,location=(p+q)/2);o=bpy.context.object
    o.rotation_mode='QUATERNION';o.rotation_quaternion=(q-p).to_track_quat('Z','Y');return fin(o,m,bev)
def poly(loops,x0,x1,m,bev=.02):
    # εξώθηση κατά X. loops: [εξωτερικό, (εσωτερικό)]
    me=bpy.data.meshes.new('p');bm=bmesh.new();n=len(loops[0]);v=[[[bm.verts.new((x,*pt)) for pt in L] for L in loops] for x in(x0,x1)]
    for i in range(n):
        j=(i+1)%n
        for li in range(len(loops)): bm.faces.new((v[0][li][i],v[0][li][j],v[1][li][j],v[1][li][i]))
        if len(loops)==2:
            for s in(0,1): bm.faces.new((v[s][0][i],v[s][0][j],v[s][1][j],v[s][1][i]))
    if len(loops)==1:
        for s in(0,1): bm.faces.new(v[s][0])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);o=bpy.data.objects.new('p',me);sc.collection.objects.link(o);return fin(o,m,bev)
if kind!='R':
    k=kind[0];n=int(kind[1:]);banks={'I':[0],'V':[-45,45],'B':[-90,90],'W':[-62,-26,26,62]}[k]
    m=n//len(banks);R=.42 if k!='W' else .36;cr=.34;L=1.35 if k!='W' else 1.75;sp=1.02
    seq={3:[0,240,120],4:[0,180,180,0],5:[0,144,216,288,72],6:[0,240,120,120,240,0],2:[0,180],8:[0]*8}[m]
    if k=='V' and m==4:seq=[0,90,270,180]
    if k=='V' and m==3:seq=[0,120,240]
    x0=-(m-1)*sp/2
    lim=[]
    for i in range(m):
        th=math.radians(seq[i]+20);cx=x0+i*sp
        for bi,a in enumerate(banks):
            a=math.radians(a);d=V((0,math.sin(a),math.cos(a)));pe=V((0,math.cos(a),-math.sin(a)))
            t2=th+(math.pi if k=='B' and bi else 0)
            pin=V((0,math.sin(t2),math.cos(t2)))*cr
            off={'I':0,'V':(-.1,.1)[bi] if k=='V' else 0,'B':(-.25,.25)[bi%2] if k=='B' else 0,'W':(-.24,.24,-.24,.24)[bi%4]}[k]
            x=V((cx+off,0,0));s=pin.dot(pe);t=pin.dot(d)+math.sqrt(L*L-s*s);c=x+d*t;h=.27
            for q0,q1,rr,mm in((-h,h+.06,R*.985,AL),):cyl(c+d*q0,c+d*q1,rr,mm,.018)
            for z in(.08,.17,.26): cyl(c+d*(z-.018),c+d*(z+.018),R*1.0,RED if z==.17 else DK,0)
            cyl(c-V((R*.9,0,0)),c+V((R*.9,0,0)),.085,ST,.01)
            u=(c-(x+pin)).normalized();sd=V((1,0,0)).cross(u)
            me=x+pin;ro=cyl(me+u*.14,c-u*.05,.085,ST,.02);ro.scale=(1.0,1.0,1);cyl(me-V((.055,0,0)),me+V((.055,0,0)),.215,ST,.02)
            cyl(x+d*(L-cr-.36),x+d*(L+cr+.42),R*1.06,GL,0);
            for z in(L-cr-.36,L+cr+.42):
                bpy.ops.mesh.primitive_torus_add(major_radius=R*1.09,minor_radius=.03,major_segments=96,location=x+d*z);o=bpy.context.object;o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y');fin(o,ST,0)
        # στρόφαλος
        for th2,ox in(([th,-.25],[th+math.pi,.25]) if k=='B' else ([th,0],)):
            pn=V((0,math.sin(th2),math.cos(th2)));ww=.13 if k=='B' else(.36 if k=='W' else .2)
            cyl(V((cx+ox-ww,0,0))+pn*cr,V((cx+ox+ww,0,0))+pn*cr,.13,AL,.01)
            for sgn in(-1,1):
                xx=cx+ox+sgn*(ww+.035);a0=math.atan2(-pn.y,-pn.z);pts=[]
                for q in range(17):
                    an=a0-1.05+q*2.1/16;pts.append((math.sin(an)*.5,math.cos(an)*.5))
                for q in range(9):
                    an=a0+math.pi-.9+q*1.8/8;c0=pn*cr;pts.append((c0.y+math.sin(an)*.18,c0.z+math.cos(an)*.18))
                if not(k=='B' and sgn*ox<0): poly([pts],xx-.04,xx+.04,ST,.012)
    e=m*sp/2+.12;cyl((-e-.25,0,0),(e+.3,0,0),.12,AL,.01)
    cyl((e+.28,0,0),(e+.4,0,0),.62 if k!='B' else .5,DK,.03);cyl((-e-.38,0,0),(-e-.2,0,0),.3,DK,.03)
    span=m*sp+1.2;az=-128 if k not in 'BW' else -118;el={'I':22,'V':34,'B':50,'W':74}[k]
    tgt=V((0,0,{'I':.75,'V':.55,'B':0,'W':.8}[k]))
else:
    e,r=.16,1.05
    def ep(q,sc_=1): return [(((r+q)*math.cos(t)+e*math.cos(3*t)),((r+q)*math.sin(t)+e*math.sin(3*t))) for t in [i*2*math.pi/180 for i in range(180)]]
    poly([ep(.32),ep(.03)],-.38,.38,AL,.02);poly([ep(.30)],.4,.44,DK,.01)
    t=math.radians(24);cc=(e*math.cos(3*t),e*math.sin(3*t));ap=[(cc[0]+r*math.cos(t+i*2*math.pi/3),cc[1]+r*math.sin(t+i*2*math.pi/3)) for i in range(3)]
    pts=[]
    RR=r*2.35
    for i in range(3):
        A,B=V(ap[i]),V(ap[(i+1)%3]);M=(A+B)/2;nn=(M-V(cc)).normalized();hh=(B-A).length/2;o=M-nn*math.sqrt(RR*RR-hh*hh);a1=math.atan2(A.y-o.y,A.x-o.x);a2=math.atan2(B.y-o.y,B.x-o.x)
        while a2<a1:a2+=2*math.pi
        if a2-a1>math.pi:a2-=2*math.pi
        for q in range(30):
            an=a1+(a2-a1)*q/30;pts.append((o.x+RR*math.cos(an),o.y+RR*math.sin(an)))
    poly([pts],-.3,.3,RED,.03)
    cyl((-.36,*cc),(-.28,*cc),.52,ST,.02);cyl((-.4,*cc),(-.34,*cc),.4,AL,.02);cyl((-.75,0,0),(.6,0,0),.2,ST,.03)
    for i in range(10):
        an=i*2*math.pi/10+.3;cyl((-.42,(r+.19)*math.cos(an)+e*math.cos(3*an),(r+.19)*math.sin(an)+e*math.sin(3*an)),(-.36,(r+.19)*math.cos(an)+e*math.cos(3*an),(r+.19)*math.sin(an)+e*math.sin(3*an)),.055,ST,.01)
    span=3.6;az=-160;el=16;tgt=V((0,0,0))
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(.012,.012,.014,1)
def area(loc,sx,sy,p,to=(0,0,.3),col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=p;l.color=col;o=bpy.data.objects.new('a',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False
q=(span/5)**2+.35
area((0,-.5,6),6,1.6,520*q);area((-6,-3,2.5),.8,5,330*q);area((3,-6.5,1.5),4,.7,240*q);area((4,5,3),5,1,420*q);area((-2,6,1),5,.6,160*q,col=(1,.25,.2))
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.lens=80
A,E=math.radians(az),math.radians(el);dr=V((math.cos(A)*math.cos(E),math.sin(A)*math.cos(E),math.sin(E)))
co.rotation_euler=(-dr).to_track_quat('-Z','Y').to_euler();co.location=tgt+dr*20
r_=sc.render;r_.resolution_x=W;r_.resolution_y=H;r_.resolution_percentage=100
bpy.context.view_layer.update()
for o in sc.objects:o.select_set(o.type=='MESH')
bpy.ops.view3d.camera_to_view_selected() if False else None
dg=bpy.context.evaluated_depsgraph_get();co_=[c for o in sc.objects if o.type=='MESH' for v in o.bound_box for c in (o.matrix_world@V(v))[:]]
loc,_=co.camera_fit_coords(dg,co_);co.location=loc+dr*(.07*(loc-tgt).length)
r_.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.max_bounces=10;sc.cycles.transmission_bounces=8
r_.film_transparent=True;r_.image_settings.file_format='PNG';r_.image_settings.color_mode='RGBA';r_.filepath=out
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.45
bpy.ops.render.render(write_still=True)
