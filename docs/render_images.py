# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = ["cadquery==2.6.1", "matplotlib", "pillow"]
# ///
"""Render existing P09 STEP and E08 schematic; never regenerate or alter manufacturing CAD."""
from pathlib import Path
import cadquery as cq
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from PIL import Image
R=Path(__file__).resolve().parents[1];out=R/'docs/images';out.mkdir(exist_ok=True)
# Crop only the existing styling concept. Do not present it as a new geometry or hardware photo.
Image.open(R/'viewer/view0.png').crop((140,115,920,650)).save(out/'design-concept.png')
solids=cq.importers.importStep(str(R/'mechanical/P09/P09-review.step')).solids().vals()
meshes=[]
for solid in solids:
 box=solid.BoundingBox();v,f=solid.tessellate(.12,.2);v=np.array([p.toTuple() for p in v]);f=np.array(f)
 tag='part';color='#a8afb0'
 if abs(box.xlen-148)<.1 and abs(box.ylen-64)<.1:
  tag='upper' if box.zlen>20 else 'lower';color='#34474e'
 elif abs(box.xlen-142)<.1 and abs(box.ylen-52)<.1:tag='pcb';color='#477a65'
 elif 80<box.xlen<83 and 26<box.ylen<28:tag='door';color='#9a8060'
 elif abs(box.xlen-32)<.1 and abs(box.ylen-7)<.1:tag='tube';color='#d9ad6d'
 meshes.append((v,f,tag,color))
for exploded in [False,True]:
 fig=plt.figure(figsize=(14,8),dpi=150,facecolor='#f4f3ed');ax=fig.add_subplot(111,projection='3d',computed_zorder=True);ax.set_facecolor('#f4f3ed')
 for v,f,tag,color in meshes:
  a=v.copy()
  if exploded:a[:,2]+={'lower':0,'upper':50,'door':70}.get(tag,15)
  triangles=a[f];norm=np.cross(triangles[:,1]-triangles[:,0],triangles[:,2]-triangles[:,0]);norm/=np.maximum(np.linalg.norm(norm,axis=1)[:,None],1e-10)
  rgb=np.array(matplotlib.colors.to_rgb(color));light=.55+.45*np.abs(norm@np.array([.3,-.4,.866]));colors=np.clip(rgb[None,:]*light[:,None],0,1)
  ax.add_collection3d(Poly3DCollection(triangles,facecolors=colors,edgecolors='none',linewidths=0,rasterized=True))
 ax.set_proj_type('ortho');ax.view_init(elev=27 if exploded else 38,azim=-132)
 ax.set_xlim(-98,80);ax.set_ylim(-42,42);ax.set_zlim(0,115 if exploded else 45);ax.set_box_aspect((178,84,115 if exploded else 45));ax.set_axis_off()
 fig.subplots_adjust(left=0,right=1,top=1,bottom=0)
 fig.text(.04,.93,'P09 / '+('EXPLODED CAD' if exploded else 'ENCLOSURE CAD'),fontfamily='DejaVu Sans',fontsize=18,color='#23373e',weight='bold')
 fig.text(.04,.885,'Existing STEP geometry · partial component envelopes · not a photograph',fontsize=10,color='#536067')
 fig.text(.04,.04,'Simao Lopes / JAN6418 Slim',fontsize=10,color='#536067')
 fig.savefig(out/('p09-exploded.png' if exploded else 'p09-closed.png'),facecolor=fig.get_facecolor());plt.close(fig)
print('Rendered',len(solids),'existing P09 bodies; original CAD untouched.')
