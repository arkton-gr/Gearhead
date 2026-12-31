import bpy,sys,math,mathutils
QS,QZ=.46,.47
CZ=1.35
W,H,S,out,view=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],'front'
F0,F1,ST=map(int,sys.argv[5:8])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath='/tmp/r/g/Models/CarConcept/glTF/CarConcept.gltf')
sc=bpy.context.scene
ms=[o for o in sc.objects if o.type=='MESH' and 'License' not in o.name and 'Emblem' not in o.name]
bb=[o.matrix_world@mathutils.Vector(c) for o in ms for c in o.bound_box]
mn=[min(v[i] for v in bb) for i in range(3)];mx=[max(v[i] for v in bb) for i in range(3)]
if view=='info':
    print('BB',mn,mx)
    for o in sorted(ms,key=lambda o:o.name):print(o.name,[s.material and s.material.name for s in o.material_slots],[round(x,2) for x in o.location])
    sys.exit()
def mat(name,col,metal=0,rough=.4,coat=0,emi=None,es=0):
    for m in bpy.data.materials:
        if m.name.startswith(name) and m.use_nodes:
            b=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
            if not b: continue
            for k in('Base Color','Metallic','Roughness','Coat Weight','Coat Roughness','Emission Color','Emission Strength','Thin Film Thickness','Specular IOR Level'):
                if k in b.inputs:
                    for l in list(b.inputs[k].links): m.node_tree.links.remove(l)
            b.inputs['Base Color'].default_value=(*col,1);b.inputs['Metallic'].default_value=metal;b.inputs['Roughness'].default_value=rough
            b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.02
            if 'Thin Film Thickness' in b.inputs:b.inputs['Thin Film Thickness'].default_value=0
            if emi: b.inputs['Emission Color'].default_value=(*emi,1)
            b.inputs['Emission Strength'].default_value=es if emi else 0
mat('Paint 1',(.55,.003,.006),.55,.28,1)
mat('Paint 2',(.004,.004,.005),.2,.25,1)
mat('Interior 3',(.05,.004,.005),0,.5)
mat('Headlight',(1,1,1),0,.2,0,(1,.97,.93),14)
mat('Brakelight',(.6,0,0),0,.2,0,(1,.01,.01),16)
for o in list(sc.objects):
    if o.type=='MESH' and any(k in o.name for k in('License','Emblem')): bpy.data.objects.remove(o)
    elif o.type=='MESH' and any(s.material and any(k in s.material.name for k in('Emblem','Logo','License','Plate')) for s in o.material_slots): bpy.data.objects.remove(o)
for n in('WheelFrontL','WheelFrontR'):
    o=bpy.data.objects[n];o.rotation_mode='XYZ';M=o.matrix_world.copy();l,q,sc3=M.decompose();o.matrix_world=mathutils.Matrix.LocRotScale(l,mathutils.Euler((q.to_euler().x,0,0),'XYZ'),sc3)
mat('Tireside',(.012,.012,.013),0,.6)
bpy.context.view_layer.update()
for o in []:
    if 'WheelFront' in o.name: print('WH',o.name,o.type,o.parent and o.parent.name,o.rotation_mode,[round(math.degrees(x),1) for x in o.matrix_world.to_euler()])
for m in bpy.data.materials:
    if 'ire' in m.name: print('TIRE',m.name)
FZ=min((o.matrix_world@mathutils.Vector(v.co)).z for n_ in('WheelFrontL','WheelRearR') for o in bpy.data.objects[n_].children if o.name.startswith('Mesh') for v in o.data.vertices)+.006;print('FLOOR',FZ)
# δάπεδο
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,0,FZ))
f=bpy.data.materials.new('floor');f.use_nodes=True;b=f.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.0035,.0035,.004,1);b.inputs['Roughness'].default_value=.2;b.inputs['Specular IOR Level'].default_value=.1
bpy.context.object.data.materials.append(f)
nt=f.node_tree;nn=nt.nodes;tc=nn.new('ShaderNodeTexCoord');n1=nn.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=70;n1.inputs['Detail'].default_value=6
n2=nn.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=.9;n2.inputs['Detail'].default_value=5
mx=nn.new('ShaderNodeMapRange');mx.inputs['From Min'].default_value=.35;mx.inputs['From Max'].default_value=.65;mx.inputs['To Min'].default_value=.22;mx.inputs['To Max'].default_value=.5
bp=nn.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.25;bp.inputs['Distance'].default_value=.004
cr=nn.new('ShaderNodeMapRange');cr.inputs['From Min'].default_value=.3;cr.inputs['From Max'].default_value=.7;cr.inputs['To Min'].default_value=.012;cr.inputs['To Max'].default_value=.032
nt.links.new(tc.outputs['Object'],n1.inputs['Vector']);nt.links.new(tc.outputs['Object'],n2.inputs['Vector'])
nt.links.new(n2.outputs[0],mx.inputs['Value']);nt.links.new(mx.outputs[0],b.inputs['Roughness']);nt.links.new(n1.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],b.inputs['Normal'])
nt.links.new(n1.outputs[0],cr.inputs['Value']);nt.links.new(cr.outputs[0],b.inputs['Base Color'])
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.002,.002,.0025,1)
def area(loc,to,sx,sy,p,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=p;l.color=col
    o=bpy.data.objects.new('a',l);sc.collection.objects.link(o);o.location=loc
    o.rotation_euler=(mathutils.Vector(to)-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False
C=(0,-.25,.4)
if view=='xx':
    area((0,.6,3.6),C,1.6,3.2,30)
    area((-3.8,-.4,2.6),C,.35,5.0,130);area((3.8,-.4,2.6),C,.35,5.0,130)
    area((0,4.6,1.6),C,3.5,.35,150)
    area((-4.5,-6,1.6),(-.4,-1.6,.4),.5,2.2,80);area((4.5,-6,1.6),(.4,-1.6,.4),.5,2.2,80)
    dg=bpy.context.evaluated_depsgraph_get();hit=sc.ray_cast(dg,mathutils.Vector((0,-6,QZ)),mathutils.Vector((0,1,0)));print('HIT',hit[1],hit[2])
    cu=bpy.data.curves.new('q','FONT');cu.body='?';cu.font=bpy.data.fonts.load('/tmp/r/q.ttf');cu.size=QS;cu.extrude=.022;cu.bevel_depth=.006;cu.bevel_resolution=4;cu.align_x='CENTER';cu.align_y='CENTER'
    qo=bpy.data.objects.new('q',cu);sc.collection.objects.link(qo);qo.location=(0,hit[1].y-.025,QZ);qo.rotation_euler=(math.radians(82),0,0)
    qm=bpy.data.materials.new('qm');qm.use_nodes=True;b=qm.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.95,.95,.95,1);b.inputs['Roughness'].default_value=.25;b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=1.1;cu.materials.append(qm)
else:
    area((0,-.2,3.6),C,1.1,5.2,170)          # κεντρικό softbox οροφής
    area((-3.8,-.4,2.6),C,.35,5.0,110)       # ακμή αριστερά
    area((3.8,.2,2.6),C,.35,5.0,110)
    area((0,4.6,1.6),C,3.5,.35,120)          # πίσω περίγραμμα
    area((-1.6,-6.2,1.5),(0,-2,.35),3.4,.6,62)
    area((-6,-5,1.1),(-.6,-.6,.3),.5,2.2,60)
if view=='rear': area((4.6,5.5,1.4),(.6,1,.35),.5,2.6,30)
area((-6.5,-14.5,3.2),(-2.6,-3,.4),6,1.2,420)
KEY=[(o.data,o.data.energy) for o in sc.objects if o.type=='LIGHT' and -10<o.location.y<-4]
area((-2.6,-4.2,4.2),(-2.6,-4,.3),6,2,260);area((-5.6,-.5,4),(-5.2,-1,.3),1.6,5,170);area((-2.4,6.5,2.2),(-2.4,-1.5,.3),7,.5,260);area((-9.5,-2,2),(-4,-2,.3),.5,5,150)
FL=[bpy.context.object] if 0 else None
lc=bpy.data.collections.new('carlit')
for o in ms:
    try: lc.objects.link(o)
    except ReferenceError: pass
for i,o in enumerate([o for o in sc.objects if o.type=='LIGHT']):
    if i not in(0,6,7): o.light_linking.receiver_collection=lc

V3=mathutils.Vector
dg=bpy.context.evaluated_depsgraph_get();hit=sc.ray_cast(dg,mathutils.Vector((0,-6,QZ)),mathutils.Vector((0,1,0)));print('HIT',hit[1],hit[2])
cu=bpy.data.curves.new('q','FONT');cu.body='?';cu.font=bpy.data.fonts.load('/tmp/r/q.ttf');cu.size=QS;cu.extrude=.022;cu.bevel_depth=.006;cu.bevel_resolution=4;cu.align_x='CENTER';cu.align_y='CENTER'
qo=bpy.data.objects.new('q',cu);sc.collection.objects.link(qo);qo.location=(0,hit[1].y-.025,QZ);qo.rotation_euler=(math.radians(82),0,0)
qm=bpy.data.materials.new('qm');qm.use_nodes=True;b=qm.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.95,.95,.95,1);b.inputs['Roughness'].default_value=.25;b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=1.1;cu.materials.append(qm)

D=math.radians
FPS=30;T=3.3;N=int(4.2*FPS)          # στάση στα 2,35 s, μετά κάθεται η ανάρτηση
R_=3.3;L=R_*D(345)
def ss(x): x=min(1,max(0,x));return x*x*(3-2*x)
def state(t):
    u=min(1,t/T);rem=L*(1-u)**1.55;a1=D(-50);al=a1+rem/R_    # κατεύθυνση ταχύτητας
    # τόξο κύκλου που καταλήγει στο (0,0) με κατεύθυνση a1
    cx,cy=-R_*math.cos(a1+math.pi/2)*-1,-R_*math.sin(a1+math.pi/2)*-1
    # δεξιά στροφή: κέντρο δεξιά της κίνησης
    n=(math.sin(a1),-math.cos(a1));c=(n[0]*R_,n[1]*R_)
    p=(c[0]-math.sin(al)*R_,c[1]+math.cos(al)*R_)
    v=L*1.55/T*(1-u)**.55 if u<1 else 0
    be=D(48)-D(8)*ss((u-.6)/.4)
    be+=D(3.5)*math.sin(u*11)*(1-u)
    psi=al-be
    return p,v,al,psi,be,u
root=bpy.data.objects.new('root',None);body=bpy.data.objects.new('body',None)
for o in(root,body):sc.collection.objects.link(o)
body.parent=root;body.location=(0,0,.35)
def rep(o,p):
    m=o.matrix_world.copy();o.parent=p;o.matrix_parent_inverse=mathutils.Matrix();o.matrix_world=m
bpy.context.view_layer.update()
for o in [bpy.data.objects['BodyUnderside'],qo]:rep(o,body)
wh={}
for n in('WheelFrontL','WheelFrontR','WheelRearL','WheelRearR'):
    w_=bpy.data.objects[n];loc=w_.matrix_world.translation.copy()
    st=bpy.data.objects.new(n+'_s',None);sc.collection.objects.link(st);st.parent=root;st.location=loc
    sp=bpy.data.objects.new(n+'_r',None);sc.collection.objects.link(sp);sp.parent=st
    bpy.context.view_layer.update()
    for k in list(w_.children):rep(k,st if 'BrakePad' in k.name else sp)
    wh[n]=(st,sp,loc)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
roll=pit=vr=vp=0;spF=spR=0;log=[];last=None;SUB=8
for f in range(-10,N+2):
    for k in range(SUB):
        t=(f+k/SUB)/FPS;dt=1/FPS/SUB
        p,v,al,psi,be,u=state(max(t,0) if t>=0 else 0)
        p2,v2,al2,*_=state(max(t,0)+dt)
        ax=(math.cos(al2)*v2-math.cos(al)*v)/dt;ay=(math.sin(al2)*v2-math.sin(al)*v)/dt
        fx,fy=math.cos(psi),math.sin(psi)      # μπροστά
        a_f=ax*fx+ay*fy;a_l=-ax*fy+ay*fx       # διαμήκης, αριστερά
        tr=a_l*.0052;tp=-a_f*.0032
        vr+=((tr-roll)*150-vr*7.5)*dt;vp+=((tp-pit)*170-vp*8)*dt;roll+=vr*dt;pit+=vp*dt
        spF+=v*math.cos(be)/.38*dt;spR+=(v*math.cos(be)/.38+38*(1-ss((u-.72)/.28)))*dt
    p,v,al,psi,be,u=state(max(t,0))
    root.location=(p[0],p[1],0);root.rotation_euler=(0,0,psi+math.pi/2)     # το μοντέλο κοιτά -Y
    body.rotation_euler=(pit,-roll*-1,0)
    steer=min(D(34),be)*(1-.35*ss((u-.8)/.2))
    for n,(st,sp,loc) in wh.items():
        fr='Front' in n;st.rotation_euler=(0,0,steer if fr else 0);sp.rotation_euler=(spF if fr else spR,0,0)
        sp.keyframe_insert('rotation_euler',frame=f);st.keyframe_insert('rotation_euler',frame=f)
    for o in(root,body):o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f)
    k=ss((u-.42)/.58+max(0,t-T)*.0);k2=k
    aim=V3((-2.3,-1.7,.35)).lerp(V3((.12,-.25,.36)),k)
    co.location=V3((-6.2+1.2*u,-13.2,2.5)).lerp(V3((-3.9,-6.6,.62)),k2)
    for l_,e0 in KEY:l_.energy=e0*ss((u-.62)/.38);l_.keyframe_insert('energy',frame=f)
    sh=.014*(1-u)*min(1,max(0,t)*4);aim.z+=sh*math.sin(t*47);aim.x+=sh*math.sin(t*61+1)
    e=(aim-co.location).to_track_quat('-Z','Y').to_euler('XYZ',last) if last else (aim-co.location).to_track_quat('-Z','Y').to_euler();last=e
    co.rotation_euler=e;cam.lens=33+(58-33)*k2
    co.keyframe_insert('location',frame=f);co.keyframe_insert('rotation_euler',frame=f);cam.keyframe_insert('lens',frame=f)
r=sc.render;r.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.device='CPU';sc.cycles.max_bounces=6
r.fps=FPS;r.resolution_x=W;r.resolution_y=H;r.resolution_percentage=100;r.use_motion_blur=True;r.motion_blur_shutter=.45;r.use_persistent_data=True
bpy.context.view_layer.use_pass_z=True
r.image_settings.media_type='MULTI_LAYER_IMAGE';r.image_settings.file_format='OPEN_EXR_MULTILAYER';r.image_settings.color_depth='16'
from bpy_extras.object_utils import world_to_camera_view as wcv
import json,os
os.makedirs(out,exist_ok=True)
meta=[]
for f in range(0,N):
    sc.frame_set(f);t=f/FPS;p,v,al,psi,be,u=state(t);M=co.matrix_world
    meta.append(dict(t=t,v=v,u=u,be=be,al=al,cam=[list(x) for x in M],lens=cam.lens,wheels={n:list(st.matrix_world.translation) for n,(st,sp,l) in wh.items()}))
json.dump(meta,open(out+'/meta.json','w'))
import time
for f in range(F0,min(F1,N),ST):
    if os.path.exists(f'{out}/{f:03d}.exr'):continue
    a=time.time();sc.frame_set(f);r.filepath=f'{out}/{f:03d}.exr';bpy.ops.render.render(write_still=True);print('FRAME',f,round(time.time()-a,1),flush=True)
