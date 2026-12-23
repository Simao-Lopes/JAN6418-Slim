# /// script
# requires-python = '>=3.12,<3.13'
# dependencies = ['cadquery==2.6.1', 'trimesh==5.2.6', 'scipy==1.15.3']
# ///
"""P01 inert ergonomics model, mm. Run: uv run mechanical/fit.py"""
from pathlib import Path
from itertools import combinations
import cadquery as cq
import trimesh

out = Path(__file__).resolve().parent
stl = out / 'print'
stl.mkdir(exist_ok=True)
W = cq.Workplane
L, B, H, wall = 148, 58, 27, 2.4

def block(x,y,z,a,b,h,r=0):
    p = W('XY').box(a,b,h,centered=(True,True,False))
    if r: p = p.edges('|Z').fillet(r)
    return p.translate((x,y,z))

def shaft(x,y,z,r,h):
    return W('YZ',origin=(x,y,z)).circle(r).extrude(h)

tray = block(0,0,0,L,B,H-wall,6).cut(block(0,0,wall,L-2*wall,B-2*wall,H,3.6))
for y in [-17,0,17]: tray = tray.cut(shaft(-76,y,13.5,3.5 if y else 3.4,8))
for z,w in [(10,10),(18,8)]: tray = tray.cut(block(73,10,z-2,7,w,4))
for y in [-29,29]:
    for z in [5,8,11,14,17]: tray = tray.cut(block(0,y,z,128,1.3,1.2))
# Inert bay: integral pedestal deliberately prevents seating a live cell.
tray = tray.union(block(31,-3,2,81,2,22.6)).union(block(-9,-14,2,2,24,22.6))
tray = tray.union(block(31,-15,2,50,12,4,2))
tray = tray.union(block(31,-15,5,5,8,7))
for x in [-57,-18,58]:
    for y in ([-19,19] if x<0 else [16]):
        tray = tray.union(W('XY',origin=(x,y,2)).circle(3).extrude(3.5))
# Loose drop-in cover, registration tabs beneath; print face down.
lid = block(0,0,24.6,L,B,wall,6).cut(block(31,-15,24,77,21,5,3))
for y in [-10,10]:
    for x in [-47,-37,-27,-17]: lid = lid.cut(block(x,y,24,7.8,12,5,3.8))
for i in range(10): lid = lid.cut(block(21+i*4.2,11,24,2.2,17,5,1.05))
for x,y,a,b in [(-35,25.25,44,1.8),(-35,-25.25,44,1.8),(46,25.25,30,1.8),(-70.25,0,1.8,18),(70.25,10,1.8,13)]:
    lid = lid.union(block(x,y,21.6,a,b,3.4))
# Hatch has an overlapping lip and recessed grip. No latch or electrical contacts.
hatch = block(31,-15,25,76,20,2.2,2.6).union(block(31,-15,27,80,23,1.4,3))
for j in range(6): hatch = hatch.cut(block(53+j*2,-15,27.7,1,13,1))
# Board proxy with sacrificial integral saddles for printed rods only.
board = W('XY',origin=(0,0,5.5)).polyline([(-69,-24),(-11,-24),(-11,-1),(69,-1),(69,24),(-69,24)]).close().extrude(1.6)
for y in [-10,10]:
    for x in [-43,-21]:
        saddle = block(x,y,7,5,12,9).cut(shaft(x-4,y,16,4.7,8))
        board = board.union(saddle)
knob = shaft(-84,0,13.5,9,10).union(shaft(-75,0,13.5,3,5))
for i in range(24):
    import math
    theta = i*math.pi/12
    knob = knob.cut(shaft(-85,9*math.sin(theta),13.5+9*math.cos(theta),.52,12))
# Flatten one face of each dummy to allow bed contact. Two nominal 9 mm collars.
rod = shaft(-48,0,15.8,3.5,32)
for x in [-43,-21]: rod = rod.union(shaft(x-1.6,0,15.8,4.5,3.2))
rod = rod.cut(block(-32,0,18.75,40,20,5))
dummy = shaft(-1.5,-15,15.4,9,65).cut(block(31,-15,4,80,22,3))
dummy = dummy.cut(block(31,-15,5,6.4,22,8))
parts = {'tray':tray,'lid':lid,'hatch':hatch,'board-gauge':board,'knob':knob,'valve-gauge':rod,'bay-gauge':dummy}
assembly = cq.Assembly(name='SLIM-P01')
placed = []
lines = ['file,qty,x_mm,y_mm,z_mm,watertight,solids']
for name,part in parts.items():
    assert part.val().isValid() and len(part.solids().vals()) == 1, name
    copies = [-10,10] if name=='valve-gauge' else [0]
    for dy in copies:
        obj = part.translate((0,dy,0))
        tag = name+str(dy) if dy else name
        placed.append((tag,obj.val()))
        color = {'knob':'#C48B55','valve-gauge':'#B7714B','board-gauge':'#21756C','bay-gauge':'#5A898D','hatch':'#18282F'}.get(name,'#354850')
        assembly.add(obj,name=tag,color=cq.Color(*[int(color[i:i+2],16)/255 for i in [1,3,5]]))
    if name in ['lid','hatch','valve-gauge']: part = part.rotate((0,0,0),(1,0,0),180)
    if name=='knob': part = part.rotate((0,0,0),(0,1,0),-90)
    bb = part.val().BoundingBox()
    part = part.translate((-bb.xmin,-bb.ymin,-bb.zmin))
    target = stl/(name+'.stl')
    cq.exporters.export(part,str(target),tolerance=.025,angularTolerance=.12)
    m = trimesh.load_mesh(target)
    assert m.is_volume and m.is_watertight and m.body_count==1, name
    lines.append(','.join([target.name,str(len(copies)),*(f'{a:.2f}' for a in m.extents),'yes','1']))
for (a,p),(b,q) in combinations(placed,2):
    volume = p.intersect(q).Volume()
    assert volume < 1e-5,(a,b,volume)
assembly.export(str(out/'P01.step'))
assert len(cq.importers.importStep(str(out/'P01.step')).solids().vals())==len(placed)
(out/'validation.csv').write_text('\n'.join(lines)+'\n')
print(*lines,sep='\n');print('STEP reimport and pairwise nominal interference check passed')