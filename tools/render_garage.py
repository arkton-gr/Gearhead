# γκαράζ: κάθε χρώμα, ζάντες και φως δαπέδου. python3 render_garage.py <front|nose> W H S <φάκελος> [ονόματα...]
import sys,os,math
view,W,H,S,D=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),sys.argv[5];only=sys.argv[6:]
here=os.path.dirname(os.path.abspath(__file__))
src=open(here+'/render_logo.py').read().rstrip().rsplit('\n',1)[0]
CZ0,QS0,QZ0=os.environ.get('LOGO','1.4 .45 .47').split()
sys.argv=['x',W,H,str(S),D+'/x.png',view,CZ0,QS0,QZ0]
exec(src)
P1=[m for m in bpy.data.materials if m.name.startswith('Paint 1')][0];N,L=P1.node_tree.nodes,P1.node_tree.links
B=next(n for n in N if n.type=='BSDF_PRINCIPLED');keep={n.name for n in N}
for k in('Normal','Coat Normal'):
    if k in B.inputs: KN=[(l.from_socket,k) for l in B.inputs[k].links]
def clean():
    for n in list(N):
        if n.name not in keep: N.remove(n)
def paint(c,metal=.55,rough=.28,coat=1): clean();mat('Paint 1',c,metal,rough,coat)
def add(t,**k):
    n=N.new(t)
    for a,v in k.items(): setattr(n,a,v)
    return n
def stripes():
    paint((.72,.72,.70),0,.3,1)
    g=add('ShaderNodeNewGeometry');s=add('ShaderNodeSeparateXYZ');a=add('ShaderNodeMath',operation='ABSOLUTE');r=add('ShaderNodeValToRGB')
    L.new(g.outputs['Position'],s.inputs[0]);L.new(s.outputs[0],a.inputs[0]);L.new(a.outputs[0],r.inputs[0]);L.new(r.outputs[0],B.inputs['Base Color'])
    e=r.color_ramp;e.interpolation='CONSTANT';W_,R_=(.72,.72,.70,1),(.62,.004,.008,1)
    e.elements[0].position=0;e.elements[0].color=W_;e.elements[1].position=.06;e.elements[1].color=R_
    for p,c in((.27,W_),(.30,R_),(.33,W_)):x=e.elements.new(p);x.color=c
def cham():
    paint((.1,0,.3),.85,.22,1);w=add('ShaderNodeLayerWeight');w.inputs[0].default_value=.5;r=add('ShaderNodeValToRGB');L.new(w.outputs['Facing'],r.inputs[0]);L.new(r.outputs[0],B.inputs['Base Color'])
    e=r.color_ramp;e.elements[0].position=.05;e.elements[0].color=(.0,.45,.42,1);e.elements[1].position=.85;e.elements[1].color=(.75,.12,.02,1)
    for p,c in((.28,(.02,.08,.75,1)),(.52,(.38,.01,.6,1))):x=e.elements.new(p);x.color=c
def carbon():
    paint((.02,.02,.022),.3,.35,1);g=add('ShaderNodeNewGeometry');c=add('ShaderNodeTexChecker');c.inputs['Scale'].default_value=64;c.inputs['Color1'].default_value=(.045,.045,.05,1);c.inputs['Color2'].default_value=(.004,.004,.005,1)
    m=add('ShaderNodeMapping');m.inputs['Rotation'].default_value=(math.radians(35),math.radians(20),math.radians(45));L.new(g.outputs['Position'],m.inputs[0]);L.new(m.outputs[0],c.inputs['Vector']);L.new(c.outputs[0],B.inputs['Base Color'])
COL={'red':lambda:paint((.55,.003,.006)),'white':lambda:paint((.75,.75,.74),0,.3),'black':lambda:paint((.006,.006,.007),.3,.2),'silver':lambda:paint((.42,.43,.45),.9,.3),
'blue':lambda:paint((.006,.045,.5)),'yellow':lambda:paint((.85,.48,.004),.1,.28),'orange':lambda:paint((.85,.13,.004),.3,.28),'green':lambda:paint((.004,.085,.03),.45,.28),
'matte':lambda:paint((.035,.036,.04),.5,.55,0),'gold':lambda:paint((.83,.48,.11),1,.24,1),'chrome':lambda:paint((.86,.87,.9),1,.2,0),'cham':cham,'carbon':carbon,'stripes':stripes}
def rim(c,metal=1,rough=.3):
    mat('Rim1',c,metal,rough);mat('Rim2',c,metal,rough)
RIM={'silver':lambda:rim((.78,.79,.82),1,.2),'bronze':lambda:rim((.30,.14,.055)),'gold':lambda:rim((.85,.47,.10),1,.22),'red':lambda:rim((.6,.004,.008),.5,.3),'white':lambda:rim((.75,.75,.75),0,.35)}
NEON={'red':(1,.02,.03),'blue':(.03,.18,1),'violet':(.45,.03,1)}
def go(n):
    r.filepath=f'{D}/{n}.png';bpy.ops.render.render(write_still=True);print('OK',n,flush=True)
want=lambda n:not only or n in only
for n,f in COL.items():
    if want('p-'+n): f();go('p-'+n)
if view=='front':
    paint((.006,.006,.007),.3,.2)
    for n,f in RIM.items():
        if want('w-'+n): f();go('w-'+n)
    LI=[o for o in sc.objects if o.type=='LIGHT'];E={o.name:o.data.energy for o in LI}
    for o in LI:o.data.energy=0
    mat('Headlight',(0,0,0));mat('Brakelight',(0,0,0));paint((.12,.12,.13),.3,.3);w.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1)
    bpy.data.materials['floor'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.05,.05,.05,1);bpy.data.materials['floor'].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=1;bpy.data.materials['floor'].node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0
    T=[]
    area((0,-.25,.0),(0,-.251,-1),1.6,4.2,85);area((-1.0,-.25,.12),(-1.35,-.25,-.16),.1,2.0,7);area((0,-2.3,.12),(0,-2.75,-.16),1.5,.1,7)
    T=[o for o in sc.objects if o.type=='LIGHT' and o not in LI]
    for n,c in NEON.items():
        for o in T:o.data.color=c
        if want('n-'+n): go('n-'+n)
    # μάσκα: μόνο οι ζάντες λευκές
    if want('mask'):
        for m in bpy.data.materials:
            m.use_nodes=True;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');o=t.nodes.new('ShaderNodeOutputMaterial');v=1 if m.name.startswith('Rim') else 0;e.inputs[0].default_value=(v,v,v,1);t.links.new(e.outputs[0],o.inputs[0])
        for o in T:o.data.energy=0
        sc.view_settings.view_transform='Standard';sc.view_settings.look='None';sc.view_settings.exposure=0;sc.cycles.use_denoising=False;sc.cycles.samples=64;go('mask')
