# λεπτομέρειες του αυτοκινήτου για τα κουμπιά των κατηγοριών
import bpy,sys,math,mathutils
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
mat('Brakelight',(.6,0,0),0,.2,0,(1,.01,.01),22 if view in('rear','tail') else 4)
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
area((0,-.2,3.6),C,1.1,5.2,170)          # κεντρικό softbox οροφής
area((-3.8,-.4,2.6),C,.35,5.0,110)       # ακμή αριστερά
area((3.8,.2,2.6),C,.35,5.0,110)
area((0,4.6,1.6),C,3.5,.35,120)          # πίσω περίγραμμα
area((-1.6,-6.2,1.5),(0,-2,.35),3.4,.6,62)
area((-6,-5,1.1),(-.6,-.6,.3),.5,2.2,60)
if view in('rear','tail'): area((4.6,5.5,1.4),(.6,1,.35),.5,2.6,30)
lc=bpy.data.collections.new('carlit')
for o in ms:
    try: lc.objects.link(o)
    except ReferenceError: pass
for i,o in enumerate([o for o in sc.objects if o.type=='LIGHT']):
    if i: o.light_linking.receiver_collection=lc
if view=='wheel': area((-4,-3.5,.9),(-1.1,-1.48,.38),.8,.8,45)
if view=='wheelin':
    area((0,-.2,1.08),(0,-1.05,.6),.9,.25,5);area((-.6,-.7,1.0),(0,-1,.65),.2,.5,3,(1,.05,.05));area((.6,-.7,1.0),(0,-1,.65),.2,.5,3,(1,.05,.05))
if view=='film':   # κλακέτα μπροστά από το αυτοκίνητο
    def m2(n,c,r=.35,me=0):
        m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=me;return m
    K,Wh,Me=m2('ck',(.012,.012,.014),.3),m2('cw',(.8,.8,.78),.4),m2('cm',(.5,.5,.52),.25,1)
    root=bpy.data.objects.new('clap',None);sc.collection.objects.link(root)
    def poly(pts,y0,y1,m,par=root,bev=0):
        n=len(pts);v=[(x,y0,z) for x,z in pts]+[(x,y1,z) for x,z in pts]
        me=bpy.data.meshes.new('p');me.from_pydata(v,[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]);me.materials.append(m)
        o=bpy.data.objects.new('p',me);sc.collection.objects.link(o);o.parent=par
        if bev: d=o.modifiers.new('b','BEVEL');d.width=bev;d.segments=3
        return o
    box=lambda x0,z0,x1,z1:[(x0,z0),(x1,z0),(x1,z1),(x0,z1)]
    poly(box(0,0,.62,.42),0,.02,K,bev=.006)
    for z in(.30,.20,.10): poly(box(.03,z-.0025,.59,z+.0025),-.001,.004,Wh)
    for x,z0,z1 in((.22,.20,.30),(.41,.20,.30),(.31,.02,.10)): poly(box(x-.0025,z0,x+.0025,z1),-.001,.004,Wh)
    def bar(par):
        poly(box(0,0,.62,.075),0,.022,K,par,.004)
        for i in range(5):
            x=.035+i*.125;poly([(x,.004),(x+.06,.004),(x+.095,.071),(x+.035,.071)],-.0015,.003,Wh,par)
    b0=bpy.data.objects.new('b0',None);sc.collection.objects.link(b0);b0.parent=root;b0.location=(0,0,.43);bar(b0)
    b1=bpy.data.objects.new('b1',None);sc.collection.objects.link(b1);b1.parent=root;b1.location=(0,0,.512);b1.rotation_euler=(0,math.radians(-19),0);bar(b1)
    poly([(0,.40),(.075,.43),(.075,.55),(.0,.56)],-.004,-.001,Me)
    root.location=(-2.02,-4.15,0);root.rotation_euler=(math.radians(-6),0,math.radians(-8))
    area((-3.2,-5.6,1.4),(-1.7,-4.15,.35),.7,.7,30);area((-.5,-3.6,1.1),(-1.6,-4.1,.45),.25,.8,14,(1,.12,.08))
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
V={'film':((-1.75,-7.6,.72),(-.72,-2.0,.16),50),'wheel':((-3.3,-3.1,.5),(-1.0,-1.42,.30),98),'light':((-1.9,-4.6,.95),(-.50,-2.15,.54),112),'wheelin':((.02,.15,.93),(0,-1.1,.66),34),'tail':((1.9,4.4,1.25),(.35,1.5,.86),85),'side':((-9.5,-.25,.7),(0,-.25,.42),68)}[view]
co.location=V[0];co.rotation_euler=(mathutils.Vector(V[1])-mathutils.Vector(V[0])).to_track_quat('-Z','Y').to_euler();cam.lens=V[2]
r=sc.render;r.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.device='CPU';sc.cycles.max_bounces=8
r.resolution_x=W;r.resolution_y=H;r.resolution_percentage=100;r.image_settings.file_format='PNG';r.filepath=out
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.3
bpy.ops.render.render(write_still=True)
