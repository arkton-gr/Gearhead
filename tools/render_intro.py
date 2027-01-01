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

D=math.radians;FPS=30;GO=3.4;ACC=18;D0=10.2;C1,C2=30,57;IGN=.56;BURN=1.12;END=4.63;N=int(END*FPS)+1;CAMY=-2.45-D0
print('N',N,'END',END)
def ss(x): x=min(1,max(0,x));return x*x*(3-2*x)
KEY=[]
def key(l,f): l.keyframe_insert('energy',frame=f)
def al(*a,**k):
    area(*a,**k);o=[o for o in sc.objects if o.type=='LIGHT'][-1]
    o=max((o for o in sc.objects if o.type=='LIGHT'),key=lambda o:int(o.name.split('.')[1]) if '.' in o.name else 0);return o
FLOORL=[];STU=[]
for y in(0,-4.2,-8.4):o=al((0,y,3.5),(0,y,0),1.3,2.6,80);STU.append((o.data,80));FLOORL.append(o)
for x in(-3.6,3.6):o=al((x,-4.5,1.7),(0,-4.5,.4),13,.45,300);STU.append((o.data,300))
o=al((0,CAMY-3,3.2),(0,-3,.5),4,.5,190);STU.append((o.data,190))
RIM=[al((-2.6,3.6,1.9),(0,0,.6),.4,2.2,70),al((2.6,3.6,1.9),(0,0,.6),.4,2.2,70)]
# δοκάρι με πέντε κόκκινα φώτα
def M_(n,c,em=0,r=.4):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Emission Color'].default_value=(1,.012,.01,1);b.inputs['Emission Strength'].default_value=em;return m
blk=M_('gblk',(.012,.012,.013));bpy.ops.mesh.primitive_cube_add(size=1,location=(0,3.3,3.05));g=bpy.context.object;g.scale=(3.1,.18,.62);g.data.materials.append(blk)
LAMP=[]
for i in range(5):
    m=M_(f'lamp{i}',(.05,.004,.004),0,.25)
    bpy.ops.mesh.primitive_cylinder_add(radius=.21,depth=.06,vertices=48,location=((i-2)*.58,3.19,3.05),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(m)
    bpy.ops.mesh.primitive_torus_add(major_radius=.225,minor_radius=.02,location=((i-2)*.58,3.17,3.05),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(blk)
    o=al(((i-2)*.58,3.05,3.05),((i-2)*.5,-2.5,.2),.4,.4,1,col=(1,.02,.015));LAMP.append((m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'],o.data));FLOORL.append(o)
# γραμμές θέσης εκκίνησης
wl=M_('line',(.62,.62,.6),0,.55)
for loc,sc_ in[((0,-2.85,FZ+.003),(2.7,.13,1)),((-1.35,-2.1,FZ+.003),(.12,1.6,1)),((1.35,-2.1,FZ+.003),(.12,1.6,1))]:
    bpy.ops.mesh.primitive_plane_add(size=1,location=loc);bpy.context.object.scale=sc_;bpy.context.object.data.materials.append(wl)
# μόνο για το κοντινό στον τροχό
WL=[al((3.6,2.2,1.5),(1.05,1.4,.35),1.2,.5,1),al((1.7,4.2,.5),(1.0,1.5,.35),.5,.7,1)]
lc=bpy.data.collections.new('carlit')
for o in ms:
    try: lc.objects.link(o)
    except ReferenceError: pass
for o in sc.objects:
    if o.type=='LIGHT' and o not in FLOORL:o.light_linking.receiver_collection=lc
hl=[m.node_tree.nodes for m in bpy.data.materials if m.name.startswith('Headlight')];hl=[next(n for n in x if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength'] for x in hl]
V3=mathutils.Vector
dg=bpy.context.evaluated_depsgraph_get();hit=sc.ray_cast(dg,mathutils.Vector((0,-6,QZ)),mathutils.Vector((0,1,0)));print('HIT',hit[1],hit[2])
cu=bpy.data.curves.new('q','FONT');cu.body='?';cu.font=bpy.data.fonts.load('/tmp/r/q.ttf');cu.size=QS;cu.extrude=.022;cu.bevel_depth=.006;cu.bevel_resolution=4;cu.align_x='CENTER';cu.align_y='CENTER'
qo=bpy.data.objects.new('q',cu);sc.collection.objects.link(qo);qo.location=(0,hit[1].y-.025,QZ);qo.rotation_euler=(math.radians(82),0,0)
qm=bpy.data.materials.new('qm');qm.use_nodes=True;b=qm.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.95,.95,.95,1);b.inputs['Roughness'].default_value=.25;b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=1.1;cu.materials.append(qm)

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

def state(t):
    u=max(0,t-GO);return .5*ACC*u*u,ACC*u
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.clip_start=.02
pit=vp=0;spF=spR=0;SUB=8
for f in range(-6,N+2):
    for k in range(SUB):
        t=(f+k/SUB)/FPS;dt=1/FPS/SUB;x,v=state(t);a_=ACC*ss((t-GO)/.08) if t>GO else 0
        tp=-a_*.0034-.010*ss((t-BURN)/.3)*(t<GO)+.012*math.sin(60*(t-IGN))*math.exp(-9*max(0,t-IGN))*(t>IGN);vp+=((tp-pit)*240-vp*13)*dt;pit+=vp*dt;spF+=v/.38*dt;spR+=max(v/.38,50*ss((t-BURN)/.45))*dt
    t=f/FPS;x,v=state(t);bz=ss((t-IGN)/.1)*(.5+.5*ss((t-BURN)/.2))*(1-ss((t-GO-.5)/.4))
    root.location=(.006*bz*math.sin(t*83),-x,0);body.location=(0,0,.35+.004*bz*math.sin(t*131));body.rotation_euler=(pit,.004*bz*math.sin(t*97),0)
    for n,(st,sp,loc) in wh.items():
        sp.rotation_euler=(spF if 'Front' in n else spR,0,0);sp.keyframe_insert('rotation_euler',frame=f)
    for o in(root,body):o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f)
    for i,(e,l) in enumerate(LAMP):
        onn=1 if (2.08+i*.2)<=t<GO else 0;e.default_value=5.5*onn;l.energy=34*onn;e.keyframe_insert('default_value',frame=f);l.keyframe_insert('energy',frame=f)
    g_=ss((t-GO)/.22);
    for l,e0 in STU:l.energy=e0*(.05+.55*g_+(.05+.10*ss((t-IGN)/.15))*(f<C1)+.05*(C1<=f<C2));l.keyframe_insert('energy',frame=f)
    for h in hl:h.default_value=(1.0 if .40<=t<.46 else 0)*5+(10+7*math.exp(-7*max(0,t-IGN)))*(t>=IGN)*ss((t-IGN)/.05+.4)+20*g_;h.keyframe_insert('default_value',frame=f)
    for l in RIM:l.data.energy=0 if f<C1 else 70;l.data.keyframe_insert('energy',frame=f)
    for l,e0 in zip(WL,(150,70)):l.data.energy=e0*(C1<=f<C2)*ss((t-1)/.12+.3);l.data.keyframe_insert('energy',frame=f)
def shot(f):
    t=f/FPS;x,v=state(t)
    if f<C1:
        u=t/1.0;return V3((-1.75+.30*u,-4.25+.10*u,.86-.05*u)),V3((-.50,-2.2,.60)),60+4*u
    if f<C2:
        u=(t-1)/.9;j=.006*ss((t-BURN)/.3);return V3((3.05-.25*u+j*math.sin(t*83),3.35-.2*u,.30+j*math.sin(t*61))),V3((1.0,1.5-.05*u,.40)),47
    g=ss((t-GO)/.22);k=ss((t-GO-.05)/.95);sh=.022*g*min(1,v/10);p=ss((t-1.9)/1.5)
    pos=V3((1.72*k+sh*math.sin(t*71),CAMY-.5+.5*p,.66-.18*k+sh*math.sin(t*57)))
    fy=-x-2.4;gap=fy-CAMY
    if gap>1.6:aim=V3((.12*k,fy,1.02-.12*p-.5*ss(1-(gap-.6)/9)))
    else:
        w=ss((1.6-gap)/4.2);yaw0=math.atan2(.12*k-pos.x,1.6);yw=yaw0+(-1.75-yaw0)*w;aim=pos+V3((math.sin(yw)*2,math.cos(yw)*2,.10-.02*w))
    return pos,aim,80-52*ss((t-GO)/1.0)
def put(f,at):
    p,a,l=shot(f);co.location=p;co.rotation_euler=(a-p).to_track_quat('-Z','Y').to_euler();cam.lens=l
    co.keyframe_insert('location',frame=at);co.keyframe_insert('rotation_euler',frame=at);cam.keyframe_insert('lens',frame=at)
for f in range(-1,N+2):
    put(f,f)
    if f+1 in(C1,C2):put(f,f+.49);put(f+1,f+.51)
r=sc.render;r.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.device='CPU';sc.cycles.max_bounces=6
r.fps=FPS;r.resolution_x=W;r.resolution_y=H;r.resolution_percentage=100;r.use_motion_blur=True;r.motion_blur_shutter=.5;r.use_persistent_data=True
bpy.context.view_layer.use_pass_z=True
r.image_settings.media_type='MULTI_LAYER_IMAGE';r.image_settings.file_format='OPEN_EXR_MULTILAYER';r.image_settings.color_depth='16'
from bpy_extras.object_utils import world_to_camera_view as wcv
import json,os
os.makedirs(out,exist_ok=True)
meta=[]
for f in range(0,N):
    sc.frame_set(f);t=f/FPS;x,v=state(t);M=co.matrix_world
    meta.append(dict(t=t,shot=0 if f<C1 else 1 if f<C2 else 2,v=v,x=x,cam=[list(x) for x in M],lens=cam.lens,wheels={n:list(st.matrix_world.translation) for n,(st,sp,l) in wh.items()}))
json.dump(meta,open(out+'/meta.json','w'))
import time
PAR=int(sys.argv[8]) if len(sys.argv)>8 else -1
for f in range(F0,min(F1,N),ST):
    if (f%2)!=PAR and PAR>=0 or os.path.exists(f'{out}/{f:03d}.exr'):continue
    a=time.time();sc.frame_set(f);r.filepath=f'{out}/{f:03d}.exr';bpy.ops.render.render(write_still=True);print('FRAME',f,round(time.time()-a,1),flush=True)
