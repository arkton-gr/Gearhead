import bpy,sys,math,mathutils
QS,QZ=float(sys.argv[7]) if len(sys.argv)>7 else .3,float(sys.argv[8]) if len(sys.argv)>8 else .5
CZ=float(sys.argv[6]) if len(sys.argv)>6 else .55
W,H,S,out,view=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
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
mat('Brakelight',(.6,0,0),0,.2,0,(1,.01,.01),22 if view=='rear' else 4)
for o in list(sc.objects):
    if o.type=='MESH' and any(k in o.name for k in('License','Emblem')): bpy.data.objects.remove(o)
    elif o.type=='MESH' and any(s.material and any(k in s.material.name for k in('Emblem','Logo','License','Plate')) for s in o.material_slots): bpy.data.objects.remove(o)
for n in('WheelFrontL','WheelFrontR'):
    o=bpy.data.objects[n];o.rotation_mode='XYZ';M=o.matrix_world.copy();l,q,sc3=M.decompose();o.matrix_world=mathutils.Matrix.LocRotScale(l,mathutils.Euler((q.to_euler().x,0,math.radians(-9)),'XYZ'),sc3)
mat('Tireside',(.012,.012,.013),0,.6)
bpy.context.view_layer.update()
for o in []:
    if 'WheelFront' in o.name: print('WH',o.name,o.type,o.parent and o.parent.name,o.rotation_mode,[round(math.degrees(x),1) for x in o.matrix_world.to_euler()])
for m in bpy.data.materials:
    if 'ire' in m.name: print('TIRE',m.name)
# δάπεδο
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,0,min((o.matrix_world@mathutils.Vector(c)).z for o in sc.objects if o.type=='MESH' and any(k in o.name for k in('Rim','89','90','91','92','93','94','95','96')) for c in o.bound_box)+.004))
f=bpy.data.materials.new('floor');f.use_nodes=True;b=f.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.0035,.0035,.004,1);b.inputs['Roughness'].default_value=.2;b.inputs['Specular IOR Level'].default_value=.1
bpy.context.object.data.materials.append(f)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.002,.002,.0025,1)
def area(loc,to,sx,sy,p,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=p;l.color=col
    o=bpy.data.objects.new('a',l);sc.collection.objects.link(o);o.location=loc
    o.rotation_euler=(mathutils.Vector(to)-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False
C=(0,-.25,.4)
if view=='nose':
    area((0,.6,3.6),C,1.6,3.2,30)
    area((-3.8,-.4,2.6),C,.35,5.0,130);area((3.8,-.4,2.6),C,.35,5.0,130)
    area((0,4.6,1.6),C,3.5,.35,150)
    area((-4.5,-6,1.6),(-.4,-1.6,.4),.5,2.2,80);area((4.5,-6,1.6),(.4,-1.6,.4),.5,2.2,80)
    dg=bpy.context.evaluated_depsgraph_get();hit=sc.ray_cast(dg,mathutils.Vector((0,-6,QZ)),mathutils.Vector((0,1,0)));print('HIT',hit[1],hit[2])
    cu=bpy.data.curves.new('q','FONT');cu.body='?';cu.font=bpy.data.fonts.load('/tmp/r/q.ttf');cu.size=QS;cu.extrude=.022;cu.bevel_depth=.006;cu.bevel_resolution=4;cu.align_x='CENTER';cu.align_y='CENTER'
    qo=bpy.data.objects.new('q',cu);sc.collection.objects.link(qo);qo.location=(0,hit[1].y-.04,QZ);qo.rotation_euler=(math.radians(82),0,0)
    qm=bpy.data.materials.new('qm');qm.use_nodes=True;b=qm.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.95,.95,.95,1);b.inputs['Roughness'].default_value=.25;b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=.55;cu.materials.append(qm)
else:
    area((0,-.2,3.6),C,1.1,5.2,170)          # κεντρικό softbox οροφής
    area((-3.8,-.4,2.6),C,.35,5.0,110)       # ακμή αριστερά
    area((3.8,.2,2.6),C,.35,5.0,110)
    area((0,4.6,1.6),C,3.5,.35,120)          # πίσω περίγραμμα
    area((-1.6,-6.2,1.5),(0,-2,.35),3.4,.6,62)
    area((-6,-5,1.1),(-.6,-.6,.3),.5,2.2,60)
if view=='rear': area((4.6,5.5,1.4),(.6,1,.35),.5,2.6,30)
lc=bpy.data.collections.new('carlit')
for o in ms:
    try: lc.objects.link(o)
    except ReferenceError: pass
for i,o in enumerate([o for o in sc.objects if o.type=='LIGHT']):
    if i: o.light_linking.receiver_collection=lc
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
V={'front':((-3.9,-6.6,.62),(.12,-.25,.36),62),'rear':((3.9,6.4,1.0),(-.22,-.15,.36),56),'nose':((0,-8.2,CZ),(0,0,.44),92),'side':((-9.5,-.25,.7),(0,-.25,.42),74)}[view]
co.location=V[0];co.rotation_euler=(mathutils.Vector(V[1])-mathutils.Vector(V[0])).to_track_quat('-Z','Y').to_euler();cam.lens=V[2]
r=sc.render;r.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.device='CPU';sc.cycles.max_bounces=8
r.resolution_x=W;r.resolution_y=H;r.resolution_percentage=100;r.image_settings.file_format='PNG';r.filepath=out
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.3
bpy.ops.render.render(write_still=True)
