import bpy,sys,mathutils
W,H,S,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
V=mathutils.Vector
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath='/tmp/r/g/Models/ToyCar/glTF-Binary/ToyCar.glb')
sc=bpy.context.scene
for o in list(sc.objects):
    if o.name.startswith('Fabric') or o.type in('CAMERA','LIGHT'):bpy.data.objects.remove(o)
r=[o for o in sc.objects if not o.parent]
for o in r:o.matrix_world=mathutils.Matrix.Scale(50,4)@o.matrix_world
bpy.ops.mesh.primitive_plane_add(size=40,location=(0,0,0));f=bpy.data.materials.new('f');f.use_nodes=True;b=f.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.0035,.0035,.004,1);b.inputs['Roughness'].default_value=.25;bpy.context.object.data.materials.append(f)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.002,.002,.002,1)
def area(l,t,sx,sy,p):
    d=bpy.data.lights.new('a','AREA');d.shape='RECTANGLE';d.size=sx;d.size_y=sy;d.energy=p;o=bpy.data.objects.new('a',d);sc.collection.objects.link(o);o.location=l;o.rotation_euler=(V(t)-V(l)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False
area((0,0,2.5),(0,0,.2),.5,2,30);area((-2.5,0,1.5),(0,0,.2),.3,2.5,25);area((2.5,.5,1.5),(0,0,.2),.3,2.5,25)
c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);sc.camera=o;l=V((-2.4,-3.6,1.0));o.location=l;o.rotation_euler=(V((.12,0,.06))-l).to_track_quat('-Z','Y').to_euler();c.lens=76
r=sc.render;r.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;r.resolution_x=W;r.resolution_y=H;r.filepath=out;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
bpy.ops.render.render(write_still=True)
