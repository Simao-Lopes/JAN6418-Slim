# /// script
# requires-python = '>=3.12,<3.13'
# dependencies = ['trimesh==5.2.6','lib3mf==2.5.0','lxml','scipy','networkx']
# ///
"""Build and independently reopen the P08 print plate, in mm."""
from pathlib import Path
import lib3mf, trimesh as tm, numpy as np
out=Path(__file__).resolve().parent
stl=out.parent/'mechanical/P08/print'
w=lib3mf.get_wrapper()
for tag,layout in {'collars':[('collar',10+16*j,10) for j in range(4)],'case':[('lower',8,5),('upper',8,75),('door',16,145),('spacer',102,145),('spacer',102,161)],'gauges':[('outline',8,5),('holder',8,65),('key',100,65)]}.items():
    m=w.CreateModel();m.SetUnit(lib3mf.ModelUnit.MilliMeter);expected=[];bb=[]
    for i,(name,x,y) in enumerate(layout):
        part=tm.load_mesh(stl/(name+'.stl'));assert part.is_volume and part.is_watertight
        if name=='key':part.apply_transform(tm.transformations.rotation_matrix(np.pi/2,[0,0,1]))
        part.apply_translation([x,y,0]-part.bounds[0]);a,b=part.bounds
        assert min(a)>=-1e-5 and max(b[:2])<=180
        assert all(any((b[:2]+4<=c[:2])|(d[:2]+4<=a[:2])) for c,d in bb);bb.append((a,b))
        obj=m.AddMeshObject();obj.SetName('P08 '+name+' '+str(i+1));obj.SetGeometry([lib3mf.Position(tuple(v)) for v in part.vertices],[lib3mf.Triangle(tuple(t)) for t in part.faces]);assert obj.IsManifoldAndOriented();m.AddBuildItem(obj,w.GetIdentityTransform());expected.append(part)
    path=out/('Slim-P08-'+tag+'.3mf');m.QueryWriter('3mf').WriteToFile(str(path))
    loaded=w.CreateModel();reader=loaded.QueryReader('3mf');reader.SetStrictModeActive(True);reader.ReadFromFile(str(path));assert reader.GetWarningCount()==0 and loaded.GetUnit()==lib3mf.ModelUnit.MilliMeter
    scene=tm.load_scene(path);meshes=scene.dump();assert len(meshes)==len(layout)
    for mesh in meshes:
        match,=[p for p in expected if np.allclose(p.bounds,mesh.bounds,atol=.0001)]
        assert mesh.is_volume and mesh.is_watertight and abs(mesh.volume-match.volume)<.1
    print(tag,len(meshes),scene.bounds,path.stat().st_size)