# /// script
# requires-python = '>=3.12,<3.13'
# dependencies = ['cadquery==2.6.1', 'trimesh==5.2.6', 'scipy==1.15.3']
# ///
"""P04: unpowered mechanical review of E02. Units mm, +X towards USB."""
from pathlib import Path
from itertools import combinations
import cadquery as c
import trimesh
out=Path(__file__).resolve().parent
stl=out/'print';stl.mkdir(exist_ok=True)
W=c.Workplane

def box(x,y,z,l,b,h,r=0):
    p=W('XY').box(l,b,h,centered=(True,True,False))
    if r:p=p.edges('|Z').fillet(r)
    return p.translate((x,y,z))

def post(x,y,z,r,h):return W('XY',origin=(x,y,z)).circle(r).extrude(h)
def axial(x,y,z,r,h):return W('YZ',origin=(x,y,z)).circle(r).extrude(h)

board=c.importers.importStep(str(out.parents[1]/'electronics/E02/checks/bare-board.step')).translate((-71,26,6.6))
bb=board.val().BoundingBox();assert abs(bb.xlen-142)<.01 and abs(bb.ylen-52)<.01
shell=box(0,0,0,148,64,30,5).cut(box(0,0,2.4,143.6,59.6,25.2,3))
for x in [-55,55]:
    for y in [-29.25,29.25]:
        shell=shell.union(post(x,y,0,2.65,30)).cut(post(x,y,-1,1.22,19)).cut(post(x,y,17,0.87,10))
# Large split ports; verify plug and barrel clearances with samples.
for y in [-17,17]:shell=shell.cut(axial(-76,y,11.2,3.8,7))
shell=shell.cut(axial(-76,0,14.61,4.35,7)).cut(box(73,17,6.9,7,14,7.8))
for y in [-32,32]:
    for z in [4,7,15,18,21]:shell=shell.cut(box(0,y,z,100,1.1,1.2))
# Local raised spine for 22 mm seated capacitors, no thickening of the grip.
shell=shell.union(box(-37,0,29,33,16,5.2,3)).cut(box(-37,0,25,30,14,7,2))
# EG1201A panel cut-out plus 0.3 mm allowance on both axes.
shell=shell.cut(box(38,24.5,26,11.8,6.3,6))
for x in [30.25,45.75]:shell=shell.cut(post(x,24.5,26,1.1,6))
for y in [-13,13]:
    for x in [-49,-40,-31,-22]:shell=shell.cut(box(x,y,26,7.2,10.5,6,3.5))
for j in range(10):shell=shell.cut(box(14+4.3*j,12,26,2,16,6,.95))
shell=shell.cut(box(30,-14.5,26,76,21,6,2.8))
tray=shell.intersect(box(0,0,0,154,70,11.5))
cover=shell.intersect(box(0,0,11.5,154,70,25))
# Rails contact the edge only. The tail is supported from the central barrier.
for x,y in [(-50,26),(-20,26),(8,26),(61,26),(-49,-26),(-22,-26),(6,-2),(56,-2)]:
    sign=1 if y>0 else -1
    tray=tray.union(box(x,y+sign,2,5,4,4.6))
    tray=tray.union(box(x,y+sign*1.35,6.4,5,1.8,3))
# Inert removable gauge only. The bay remains keyed for a dummy.
tray=tray.union(box(31,-4.5,2,77,1.8,9.5)).union(box(-7.5,-16,2,2,25,9.5))
tray=tray.union(box(30,-16,2,6,9,10))
# Two curved seats around an asymmetric plastic gauge. Flat floor under the lifting key.
for cx in [9,51]:
    cradle=box(cx,-14.5,2,7,21.6,9.5).cut(axial(cx-5,-14.5,13.4,9.35,10))
    tray=tray.union(cradle)
for cx in [-4.6,64.6]:tray=tray.union(box(cx,-14.5,2,2,16,9.5))
# Inert snap trial: two parallel flexures on the unobstructed side. The small ramps engage past the equator.
for cx,side in [(18,-1),(42,-1)]:
    y=-14.5+side*10.15
    beam=box(cx,y,2,6,1,15.8)
    pts=[(-14.5+side*dy,z) for dy,z in [(9.9,16.3),(8.75,17.45),(9.9,18.6),(10.65,18.6),(10.65,16.3)]]
    lip=W('YZ',origin=(cx-3,0,0)).polyline(pts).close().extrude(6)
    tray=tray.union(beam.union(lip))
# Slide out in +X. Two guide lips capture the door; no latch in this coupon.
for side in [-1,1]:
    cover=cover.union(box(31,-14.5+side*12.7,29.8,84,1.4,2.4)).union(box(31,-14.5+side*11.85,32,84,3.1,1.1))
cover=cover.union(box(-10.5,-14.5,29.8,1.5,24.6,2.4))
hatch=box(31,-14.5,30.15,81,23.2,1.5,1.6)
for j in range(6):hatch=hatch.cut(box(51+2*j,-14.5,31.12,1,13,1))
gauge=W('XY',origin=(0,0,6.6)).polyline([(-71,26),(71,26),(71,-2),(-9,-2),(-9,-26),(-71,-26)]).close().extrude(1.6)
# Removable spacing sample; final suspension needs elastomer and positive retention.
saddle=box(0,0,8.2,27,10,1.6)
for x in [-11,11]:saddle=saddle.union(box(x,0,9.6,5,10,6.6)).cut(axial(x-4,0,16.2,4.6,8))
# R34 is under the right prong on one side. Relieve both edges for a reversible dummy.
for y in [-4.25,4.25]:saddle=saddle.cut(box(11,y,8,6,3.5,1.6))
# keyed dummy with flat base, not an electrical holder
slug=axial(-2.75,-14.5,13.4,9.25,65.5).cut(box(30,-14.5,0,80,30,4.6)).cut(box(30,-16,1,8,11,13))
slug=slug.union(box(30,-14.5,21,16,3,7.8,1.3))
# Check the continuous swept volumes, excluding the moving part itself.
travel=box(71,-14.5,30.15,161,23.2,1.5)
assert travel.val().intersect(cover.val()).Volume()<1e-5
shaft=box(30,-14.5,11.51,65.5,18.5,46)
assert shaft.val().intersect(cover.val()).Volume()<1e-5
# Separate intentional ramp interference from hard obstructions. No force estimate.
rigid=tray
for cx,side in [(18,-1),(42,-1)]:rigid=rigid.cut(box(cx,-14.5+side*9.75,15.9,6.1,2.1,3))
engagement=[]
for z in [0,1,2,3,4,5,6,7,8,10,12,16]:
    moved=slug.translate((0,0,z)).val()
    assert moved.intersect(rigid.val()).Volume()<1e-5
    engagement.append(round(moved.intersect(tray.val()).Volume(),4))
print('Rigid ramp overlap during lift, mm3',engagement)
assert engagement[0]==engagement[-1]==0 and max(engagement)>0
# Arrest upward travel above populated edge strips. These fingers print with the roof.
for x,y in [(-50,25.5),(-50,-25.5),(-11,25.5),(10,-1.5),(60,-1.5)]:
    cover=cover.union(box(x,y,8.65,3,1.5,19.5))
# Split elastomer test pieces for plastic gauges only, not for glass.
ring=axial(-1.6,0,0,4.5,3.2).cut(axial(-2,0,0,3.55,4)).cut(box(0,0,3,5,1.3,3))
ringprint=ring.rotate((0,0,0),(0,1,0),90)
parts={'collar':ringprint,'key':slug,'lower':tray,'upper':cover,'door':hatch,'spacer':saddle,'outline':gauge}
items=[('pcb',board),('lower',tray),('upper',cover),('door',hatch)]
items.extend([('dummy',slug),('sw',box(38,24.5,19.1,11.2,6.1,8.5).union(box(38,24.5,27.6,6,3,5.5))),('K1',box(-55.46,.2,7+1.2,7.6,10.2,6)),('K2',box(-17.26,.2,8.2,7.6,10.2,6)),('J4',box(52.5,3,8.2,10,6,15)),('SW1',box(66,4,8.2,6,5,13)),('R34',box(-28,9,8.2,3.2,1.6,1.1))])
for i in [-1,1]:items.append(('support'+str(i),saddle.translate((-39,i*13,0))))
for x,y,r,h in [(26.5,26,6.25,22),(41.5,26,6.25,22),(40.25,4,3.15,12.7),(40.25,48,3.15,12.7),(87.85,5,4,15),(100.85,23.35,4,15),(85.65,15.55,3.15,12.7),(92.85,15.6,3.15,12.7),(85.65,23,3.15,12.7),(92.85,23,3.15,12.7)]:
    items.append((f'cap-{x}-{y}',post(x-71,26-y,8.2,r,h)))
for y in [-17,17]:items.append(('jack'+str(y),box(-64.05,y,8.2,13.9,11.5,6).union(axial(-74.6,y,11.2,3,4))))
for y in [-13,13]:
    for x in [-50,-28]:items.append((f'collar{x}_{y}',ring.translate((x,y,16.2))))
for y in [-13,13]:items.append(('tube'+str(y),axial(-55,y,16.2,3.5,32)))
items.append(('level',box(-66,0,8.2,9.55,9.5,11).union(axial(-91,0,14.61,3.5,21))))
items.append(('usb',box(67.5,17,8.2,9,10,4)))
for name,part in parts.items():
    if name in ['upper','door']:part=part.rotate((0,0,0),(1,0,0),180)
    b=part.val().BoundingBox();part=part.translate((-b.xmin,-b.ymin,-b.zmin));path=stl/(name+'.stl')
    c.exporters.export(part,str(path),tolerance=.025,angularTolerance=.12)
    m=trimesh.load_mesh(path);assert m.is_volume and m.is_watertight and m.body_count==1,name
    print(name,m.extents)
asm=c.Assembly(name='P04')
for name,part in items:
    assert part.val().isValid(),name
    asm.add(part,name=name)
errors=[]
for (a,p),(b,q) in combinations(items,2):
    u,v=p.val().BoundingBox(),q.val().BoundingBox()
    if any(getattr(u,k+'max')<=getattr(v,k+'min')-1e-6 or getattr(v,k+'max')<=getattr(u,k+'min')-1e-6 for k in 'xyz'):continue
    vol=p.val().intersect(q.val()).Volume()
    if vol>1e-5:errors.append((a,b,vol))
print('Nominal intersections',errors);assert not errors
asm.export(str(out/'P04-review.step'))
assert cover.val().BoundingBox().zmax>34 and cover.val().BoundingBox().zmin<9
assert len(c.importers.importStep(str(out/'P04-review.step')).solids().vals())==len(items)
print(len(items),'bodies reimported; partial envelopes only')