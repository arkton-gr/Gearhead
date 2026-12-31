import OpenEXR,numpy as np,PyOpenColorIO as O,glob,sys
cfg=O.Config.CreateFromFile(glob.glob('/usr/local/lib/python3.13/site-packages/bpy/5.3/datafiles/colormanagement/config.ocio')[0])
g=O.GroupTransform();e=2**.3
g.appendTransform(O.MatrixTransform.Scale([e,e,e,1]))
lk=next(l for l in cfg.getLookNames() if 'Medium High' in l and 'AgX' in l)
d=O.LookTransform(src='Linear Rec.709',dst='AgX Base sRGB',looks='+'+lk) if 0 else O.DisplayViewTransform(src='Linear Rec.709',display='sRGB',view='AgX')
lv=O.LegacyViewingPipeline();lv.setDisplayViewTransform(d);lv.setLooksOverrideEnabled(True);lv.setLooksOverride(lk)
P=cfg.getProcessor(g).getDefaultCPUProcessor();P2=lv.getProcessor(cfg).getDefaultCPUProcessor()
def tone(a):
    a=np.ascontiguousarray(a.astype('f4'));P.applyRGB(a);P2.applyRGB(a);return a.clip(0,1)
def load(p):
    c={k:v for q in OpenEXR.File(p,separate_channels=True).parts for k,v in q.channels.items()};k=list(c)
    f=lambda s:next(c[x].pixels for x in k if x.endswith(s))
    rgb=np.stack([f('Combined.'+x) for x in 'RGB'],-1).astype('f4')
    z=next(c[x].pixels for x in k if 'Depth' in x or x.endswith('Z')).astype('f4');return rgb,z
