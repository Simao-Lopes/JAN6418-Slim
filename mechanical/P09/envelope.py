# /// script
# requires-python = '>=3.12,<3.13'
# dependencies = ['cadquery==2.6.1', 'trimesh==5.2.6', 'scipy==1.15.3']
# ///
"""P09: unpowered mechanical review of E07. Units mm, +X towards USB."""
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

board=c.importers.importStep(str(out.parents[1]/'electronics/E07/checks/bare-board.step')).translate((-71,26,6.6))
bb=board.val().BoundingBox();assert abs(bb.xlen-142)<.01 and abs(bb.ylen-52)<.01
shell=box(0,0,0,148,64,33.6,5).edges(">Z or <Z").fillet(.85).cut(box(0,0,2.4,143.6,59.6,28.6,3))
for x in [-55,55]:
    for y in [-29.25,29.25]:
        shell=shell.union(post(x,y,0,2.65,32)).cut(post(x,y,-1,1.22,19)).cut(post(x,y,17,0.87,13))
# Large split ports; verify plug and barrel clearances with samples.
for y in [-17,17]:shell=shell.cut(axial(-76,y,11.2,3.8,7))
shell=shell.cut(axial(-76,0,14.61,4.35,7)).cut(box(73,17,6.9,7,14,7.8))
for y in [-32,32]:
    for z in [4.5,7.5,14,17,20,23,26]:shell=shell.cut(box(0,y,z,126,1.05,.8))
    shell=shell.cut(box(-42,y,29,39,.85,.58))
# Flush top, protected parallel tube windows, engraved accent channels.
for side in [-1,1]:
    y=side*13
    shell=shell.cut(box(-39,y,30,43,11.4,6,5.5))
    for x in [-50,-39,-28]:shell=shell.union(box(x,y,30.9,1.35,12.6,1.35))
    shell=shell.cut(box(-39,side*21,33.15,40,.65,1,.28))
for j in range(10):shell=shell.cut(box(16+4.4*j,11,30,1.8,15.5,6,.86))
shell=shell.cut(box(38,24.5,30,11.8,6.3,6))
for x in [30.25,45.75]:shell=shell.cut(post(x,24.5,30,1.1,6))
# Inset sliding panel. Recess undercut exits toward USB; ledge on both sides.
shell=shell.union(box(31,-14.5,29.45,81,27.8,2,2))
shell=shell.cut(box(30.5,-14.5,28,71.5,20.4,8,2))
shell=shell.cut(box(35,-14.5,30.55,90,26.8,1.75,1.5)).cut(box(35,-14.5,31.7,90,24.4,4,2))
tray=shell.intersect(box(0,0,0,154,70,11.5))
cover=shell.intersect(box(0,0,11.5,154,70,25))
# Support rectangular board at edge and under battery, clear of pins and fuse.
for x,y in [(-50,26),(-20,26),(8,26),(61,26),(-49,-26),(-22,-26),(6,-26),(44,-26)]:
    sign=1 if y>0 else -1
    tray=tray.union(box(x,y+sign,2,5,4,4.6))
    tray=tray.union(box(x,y+sign*1.35,6.4,5,1.8,3))
for x in [11.5,30.5,47]:tray=tray.union(box(x,-14.5,2,5,14,4.6,.9))
mount=[(-53,23),(-49,-23),(-13,-23),(61,-1)]
for x,y in mount:
    tray=tray.union(post(x,y,2,2.5,4.6)).cut(post(x,y,1.1,.85,6))
    assert post(x,y,6.59,1.15,1.7).val().intersect(board.val()).Volume()<1e-5
hatch=box(31,-14.5,30.85,80.8,26.1,1.15,2).union(box(31,-14.5,31.95,80.6,23.75,1.55,2))
for j in range(5):hatch=hatch.cut(box(55+2*j,-14.5,33.03,.96,10,1,.45))
for x in [-6.6,68]:hatch=hatch.cut(box(x,-14.5,33,3,.65,1))
hatch=hatch.cut(box(68,-14.5,33,.65,3,1))
# Cantilever tongue in the lid flange, retained only when closed.
hatch=hatch.cut(box(65,-25.5,30,15,.85,5,.4))
hatch=hatch.union(post(67,-27,30.88,1.2,1.04))
cover=cover.cut(post(67,-27,30.5,1.55,1.84))
# Two opposite rails: axial magnet pockets and fixed NO capsule recesses.
# Full leads represented straight to splice locations; the seat opens downwards.
sensors=[]
for j,(x,y,ym) in enumerate([(18,-26.35,-24.85),(38,-2.65,-4.15)],2):
    cover=cover.union(box(x,y,26.65,42.4,3.2,3.05,.45))
    cover=cover.cut(box(x,y,26.45,14.2,2.4,2.75,.3)).cut(box(x,y,26.45,43,1.3,2))
    hatch=hatch.cut(box(x,ym,30.70,4.5,2.3,2.42,.25))
    glass=axial(x-6.35,y,28,0.9,12.7).union(axial(x-20.19,y,28,.26,40.38))
    magnet=axial(x-2,ym,32,1,4)
    sensors.extend([(f'SW{j}',glass),(f'M{j}',magnet)])
    assert magnet.val().intersect(hatch.val()).Volume()<1e-6
    for dx in range(0,86,2):
        assert magnet.translate((dx,0,0)).val().intersect(cover.val()).Volume()<1e-6
# Axial pilot SW4: spring bodies fixed to roof, target bonded to leading edge.
# Contact face x -9.60. Tail datum -12.58. Nominal compression 0.50.
# Local flat on the stepped edge. Relief for insulated tails behind each pin.
hatch=hatch.union(box(-9.15,-14.5,31.1,.5,9,1.8))
bridge=box(-9.5,-14.5,31.0,.2,8,1.7)
# Integral retention stud and a punched target. STL is BEFORE staking.
bridge=bridge.cut(axial(-9.8,-14.5,31.85,.56,1))
hatch=hatch.union(axial(-10.25,-14.5,31.85,.46,1.05))
sensors.append(('SW4_target',bridge))
cover=cover.union(box(-11.48,-14.5,29.9,3.04,12,2.9))
cover=cover.cut(axial(-11.1,-14.5,31.85,.86,2))
assert axial(-10.03,-14.5,31.85,.72,.43).val().intersect(cover.val()).Volume()<1e-6
for i,y in enumerate([-17,-12]):
    cover=cover.cut(axial(-13.1,y,31.75,1.04,3.30)).cut(box(-14.65,y,28,4.14,2.5,4.62))
    pin=axial(-14.333,y,31.75,.216,1.753).union(axial(-12.58,y,31.75,.915,2.083)).union(axial(-10.497,y,31.75,.534,.897))
    sensors.append(('SW4_pin'+str(i),pin))
    assert axial(-10.497,y,31.75,.534,1.397).val().intersect(cover.val()).Volume()<1e-6
for y in [-19.55,-9.45]:cover=cover.union(box(-9.83,y,30.7,.76,1,1.05))
for dx in [0,.5,1,3,7,30,74,85]:
    assert axial(-10.25+dx,-14.5,31.85,.46,1.05).val().intersect(cover.val()).Volume()<1e-6
    assert bridge.translate((dx,0,0)).val().intersect(cover.val()).Volume()<1e-6
assert hatch.val().intersect(cover.val()).Volume()<1e-6
# Rigid sweep excluding the spring tip. Test the displaced nose separately.
for dx in range(10):
    assert post(67+dx,-26.60,30.88,1.2,1.04).val().intersect(cover.val()).Volume()<1e-6
assert post(70,-27,30.88,1.2,1.04).val().intersect(cover.val()).Volume()>0
gauge=W('XY',origin=(0,0,6.6)).polyline([(-71,26),(71,26),(71,-26),(-71,-26)]).close().extrude(1.6)
for x,y in mount:gauge=gauge.cut(post(x,y,6,1.2,4))
# Actual BT1 pattern for a nonconductive 1:1 pin trial. FDM holes are not drill tolerances.
for x,y,dia in [(66.61,-14.5,1.32),(-5.61,-14.5,1.32),(2.9,-22.5,3.55),(58.1,-6.5,3.55),(66.3,-22.5,2.39)]:
    gauge=gauge.cut(post(x,y,6,dia/2,4))
for cx,cy,l,w in [(61,-14.5,4,1),(61,-14.5,1,4),(0,-14.5,4,1)]:
    gauge=gauge.cut(box(cx,cy,7.7,l,w,1))
# Removable spacing sample; final suspension needs elastomer and positive retention.
saddle=box(0,0,8.2,27,10,1.6)
for x in [-11,11]:saddle=saddle.union(box(x,0,9.6,5,10,6.6)).cut(axial(x-4,0,16.2,4.6,8))
# R34 is under the right prong on one side. Relieve both edges for a reversible dummy.
for y in [-4.25,4.25]:saddle=saddle.cut(box(11,y,8,6,3.5,1.6))
# Split visual envelope; not an exact model of clips or springs. 65.5x18.5 is a clearance challenge, not cell selection.
holder=box(30.5,-14.5,8.2,77.1,20.7,18).cut(box(30.5,-14.5,9.8,71,19.5,25))
slug=axial(-2.25,-14.5,19.6,9.25,65.5)
travel=box(73,-14.5,30.85,164.8,26.1,1.15,2).union(box(73,-14.5,31.95,164.6,23.75,1.55,2))
assert travel.val().intersect(cover.val()).Volume()<1e-5
shaft=box(30.5,-14.5,10,65.5,18.5,46)
for obj in [cover,holder]:assert shaft.val().intersect(obj.val()).Volume()<1e-5
for x,y in [(66.61,-14.5),(-5.61,-14.5),(2.9,-22.5),(58.1,-6.5),(66.3,-22.5)]:
    assert post(x,y,4.2,2,2.4).val().intersect(tray.val()).Volume()<1e-6
# Split elastomer test pieces for plastic gauges only, not for glass.
ring=axial(-1.6,0,0,4.5,3.2).cut(axial(-2,0,0,3.55,4)).cut(box(0,0,3,5,1.3,3))
ringprint=ring.rotate((0,0,0),(0,1,0),90)
parts={'collar':ringprint,'key':slug,'holder':holder,'lower':tray,'upper':cover,'door':hatch,'spacer':saddle,'outline':gauge}
items=[('pcb',board),('lower',tray),('upper',cover),('door',hatch)]
items.extend([('dummy',slug),('sw',box(38,24.5,22.5,11.2,6.1,8.5).union(box(38,24.5,31,6,3,5.5))),('K1',box(-55.46,.2,7+1.2,7.6,10.2,6)),('K2',box(-17.26,.2,8.2,7.6,10.2,6)),('BT1',holder),('TH1_base',box(48,-1.7,8.2,4,2.4,12)),('F1_space',box(66.25,-8,4.6,2.3,4.5,2)),('SW1',box(66,4,8.2,6,5,13)),('R34',box(-28,9,8.2,3.2,1.6,1.1))])
for i in [-1,1]:items.append(('support'+str(i),saddle.translate((-39,i*13,0))))
for x,y,r,h in [(26.5,26,6.25,22),(41.5,26,6.25,22),(40.25,4,3.15,12.7),(40.25,48,3.15,12.7),(87.85,5,4,15),(100.85,23.35,4,15),(85.65,15.55,3.15,12.7),(92.85,15.6,3.15,12.7),(85.65,23,3.15,12.7),(92.85,23,3.15,12.7)]:
    items.append((f'cap-{x}-{y}',post(x-71,26-y,8.2,r,h)))
for y in [-17,17]:items.append(('jack'+str(y),box(-64.05,y,8.2,13.9,11.5,6).union(axial(-74.6,y,11.2,3,4))))
for y in [-13,13]:
    for x in [-50,-28]:items.append((f'collar{x}_{y}',ring.translate((x,y,16.2))))
for y in [-13,13]:items.append(('tube'+str(y),axial(-55,y,16.2,3.5,32)))
items.append(('level',box(-66,0,8.2,9.55,9.5,11).union(axial(-91,0,14.61,3.5,21))))
items.append(('usb',box(67.5,17,8.2,9,10,4)))
for j,(x,y) in enumerate(mount):
    items.append(('head'+str(j),post(x,y,8.2,2,1.6)))
    assert post(x,y,8.2,2.1,28).val().intersect(holder.val()).Volume()<1e-5
for n,x,y,l,w in [('Q7',72,39,3.8,3.2),('Q8',76,39,3.8,3.2),('Q9',131,37,3.8,3.2),('Q10',130,43,3.8,3.2),('U14',88,39,2,1.6),('C100',90.5,38.05,1.6,3.3),('R100',94,39,3.3,1.6),('R101',92,43,3.3,1.6),('R102',128,47,3.3,1.6)]:items.append((n,box(x-71,26-y,5,l,w,1.6)))
items.extend(sensors)
# E07 exported B.CrtYd is stepped at Q11. A rectangular union falsely crosses C101.
qpoly=[(-1.93,-1.5),(-1.93,-.39),(-.9,-.39),(-.9,.39),(-1.93,.39),(-1.93,1.5),(-.9,1.5),(-.9,1.7),(.9,1.7),(.9,.55),(1.93,.55),(1.93,-.55),(.9,-.55),(.9,-1.7),(-.9,-1.7),(-.9,-1.5)]
items.append(('Q11',W('XY',origin=(54,-12,5)).polyline([(x,-y) for x,y in qpoly]).close().extrude(1.6)))
for n,x,y,l,w in [('R103',123,47,3.36,1.9),('R104',134,44,1.9,3.36),('C101',127,41,1.96,3.4),('SW2pads',95,48,5,2.2),('SW3pads',107,48,5,2.2)]:items.append((n,box(x-71,26-y,5,l,w,1.6)))
for name,part in parts.items():
    if name in ['upper','door']:part=part.rotate((0,0,0),(1,0,0),180)
    b=part.val().BoundingBox();part=part.translate((-b.xmin,-b.ymin,-b.zmin));path=stl/(name+'.stl')
    c.exporters.export(part,str(path),tolerance=.025,angularTolerance=.12)
    m=trimesh.load_mesh(path);assert m.is_volume and m.is_watertight and m.body_count==1,name
    print(name,m.extents)
asm=c.Assembly(name='P09')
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
asm.export(str(out/'P09-review.step'))
assert cover.val().BoundingBox().zmax>33.5
assert len(c.importers.importStep(str(out/'P09-review.step')).solids().vals())==len(items)
print(len(items),'bodies reimported; partial envelopes only')