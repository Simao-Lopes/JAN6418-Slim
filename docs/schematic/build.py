"""Documentation-only KiCad redraw. Run with uv run --with sexpdata python docs/schematic/build.py.
The original E08 schematic is the electrical source; no manufacturing files are written.
Coordinates below are in 2.54 mm schematic grid units, screen Y downward.
"""
from pathlib import Path
import sexpdata as sx
import csv, json, uuid, xml.etree.ElementTree as ET
from collections import defaultdict
ROOT=Path(__file__).resolve().parents[2]; OUT=Path(__file__).parent
S=sx.Symbol
uid=lambda name:str(uuid.uuid5(uuid.NAMESPACE_URL,'jan6418-readable/'+name))
mm=lambda n:round(float(n)*2.54,4)
quote=lambda t:json.dumps(str(t),ensure_ascii=False)
def kids(o,k):return [i for i in o if isinstance(i,list) and i and str(i[0])==k]
def one(o,k):return kids(o,k)[0]
src=sx.loads((ROOT/'electronics/E08/Slim-E08.kicad_sch').read_text())
libs={l[1]:l for l in kids(one(src,'lib_symbols'),'symbol')}
orig={one(i,'property')[2]:i for i in kids(src,'symbol')}
rows={r['Ref']:r for r in csv.DictReader((ROOT/'electronics/E08/circuit.csv').open())}
pinnets={(n.get('ref'),n.get('pin')):net.get('name') for net in ET.parse(ROOT/'electronics/E08/checks/net.xml').findall('.//nets/net') for n in net.findall('node')}
for ref in orig:
 if ref.startswith('#'):rows[ref]={'Ref':ref,'Value':'Feed','Provisional footprint':'','Pin:net':'1:'+next(l[1] for l in kids(src,'label') if one(l,'at')[1:3]==one(orig[ref],'at')[1:3])}
# Electrical types and pin names come verbatim from the frozen source, not a new pinout.
meta={ref:{one(p,'number')[1]:(one(p,'name')[1],str(p[1])) for u in kids(libs[one(o,'lib_id')[1]],'symbol') for p in kids(u,'pin')} for ref,o in orig.items()}
netmap={ref:dict(t.split(':',1) for t in r['Pin:net'].split()) for ref,r in rows.items()}
geom={};library={};instances=[];placed=defaultdict(set)
font=lambda size=1.1:f'(effects(font(size {size} {size})))'
def line(a,b,w=.2):return f'(polyline(pts(xy {mm(a[0])} {mm(-a[1])})(xy {mm(b[0])} {mm(-b[1])}))(stroke(width {w})(type default))(fill(type none)))'
def poly(points):return '(polyline(pts'+''.join(f'(xy {mm(x)} {mm(-y)})' for x,y in points)+')(stroke(width 0.254)(type default))(fill(type none)))'
def rect(x1,y1,x2,y2):return f'(rectangle(start {mm(x1)} {mm(-y1)})(end {mm(x2)} {mm(-y2)})(stroke(width 0.254)(type default))(fill(type background)))'
def txt(t,x,y,size=1):return f'(text {quote(t)}(at {mm(x)} {mm(-y)} 0){font(size)})'
def define(ref,mode='H'):
 key=ref+'_'+mode
 if key in geom:return key
 typ=one(orig[ref],'lib_id')[1].split(':')[1];pins=meta[ref]; units={}; shapes={};h=2
 def pin(n,x,y,d):return (str(n),x,y,d)
 def box(unit,left,right,top=(),bottom=(),w=5):
  nonlocal h
  h=max(3,(max(len(left),len(right))-1)*1.5+2)
  ps=[]
  for side,ns in [('L',left),('R',right)]:
   for j,n in enumerate(ns):ps.append(pin(n,-w-2 if side=='L' else w+2,-(len(ns)-1)*1.5+j*3,side))
  for side,ns in [('U',top),('D',bottom)]:
   for j,n in enumerate(ns):ps.append(pin(n,-(len(ns)-1)*1.5+j*3,-h-2 if side=='U' else h+2,side))
  units[unit]=ps;shapes[unit]=rect(-w,-h,w,h)
 if typ in ['R','C','CP','L','Fuse','NTC','LED','Schottky','Flyback','PowerSwitch','Lid','Holder']:
  vertical=mode=='V'; flip=mode=='F'; units[1]=[pin('1',0,-2,'U'),pin('2',0,2,'D')] if vertical else ([pin('1',2,0,'R'),pin('2',-2,0,'L')] if flip else [pin('1',-2,0,'L'),pin('2',2,0,'R')])
  def tr(p):return (-p[1],p[0]) if vertical else ((-p[0],p[1]) if flip else p)
  def ln(a,b):return line(tr(a),tr(b))
  if typ in ['C','CP']:
   shapes[1]=ln((-.22,-.9),(-.22,.9))+ln((.22,-.9),(.22,.9))+ln((-2,0),(-.22,0))+ln((.22,0),(2,0))
   if typ=='CP':shapes[1]+=txt('+',*(tr((-1,-1))),1.2)
  elif typ in ['LED','Schottky','Flyback']:
   # Existing mapping is 1 cathode, 2 anode.
   shapes[1]=poly([tr(p) for p in [(-.65,-.9),(-.65,.9),(.7,0),(-.65,-.9)]])+ln((.7,-.9),(.7,.9))
   # Reverse the graphic so the cathode bar is at pin 1.
   shapes[1]=poly([tr(p) for p in [(.65,-.9),(.65,.9),(-.7,0),(.65,-.9)]])+ln((-.7,-.9),(-.7,.9))+ln((-2,0),(-.7,0))+ln((.65,0),(2,0))
   if typ=='LED':shapes[1]+=ln((.6,-1.3),(1.4,-2))+ln((1.1,-1.2),(1.9,-1.9))
  elif typ in ['PowerSwitch','Lid']:
   shapes[1]=ln((-2,0),(-.7,0))+ln((-.7,0),(.7,-.8))+ln((.9,0),(2,0))
  elif typ=='Holder':
   shapes[1]=ln((-.3,-1.2),(-.3,1.2))+ln((.3,-.6),(.3,.6))+ln((-2,0),(-.3,0))+ln((.3,0),(2,0));shapes[1]+=txt('+',*(tr((-1,-1.3))),1)
  else:shapes[1]=poly([tr(p) for p in [(-1,-.45),(1,-.45),(1,.45),(-1,.45),(-1,-.45)]])+ln((-2,0),(-1,0))+ln((1,0),(2,0))
 elif typ=='OPA1688' or typ=='Window':
  maps=[('3','2','1'),('5','6','7')] if typ=='OPA1688' else [('5','4','2'),('7','6','1'),('9','8','14'),('11','10','13')]
  for u,(plus,minus,out) in enumerate(maps,1):
   units[u]=[pin(plus,-6,-2,'L'),pin(minus,-6,2,'L'),pin(out,6,0,'R')];shapes[u]=poly([(-4,-4),(-4,4),(4,0),(-4,-4)])+txt('+',-2.8,-2)+txt('−',-2.8,2)
  box(len(maps)+1,[],[],top=['8' if typ=='OPA1688' else '3'],bottom=['4' if typ=='OPA1688' else '12'],w=2)
 elif typ=='JAN6418':
  units[1]=[pin('4',-6,0,'L'),pin('1',0,-6,'U'),pin('2',3,-6,'U'),pin('3',-2,6,'D'),pin('5',2,6,'D')]
  shapes[1]=f'(circle(center 0 0)(radius {mm(4.5)})(stroke(width 0.254)(type default))(fill(type none)))'+line((-1.7,-3),(1.7,-3))+line((0,-6),(0,-3))+poly([(3,-6),(3,-1.5),(2,-1.5)])+line((-6,0),(-2,0))+poly([(-2,6),(-2,3),(0,2),(2,3),(2,6)])
  for yy in [-1.5,0]:
   for xx in [-2,-.6,.8]:shapes[1]+=line((xx,yy),(xx+.85,yy))
 elif typ=='FET':
  units[1]=[pin('1',-5,0,'L'),pin('2',2,4,'D'),pin('3',2,-4,'U')]
  standard='Q_PMOS_GSD' if rows[ref]['Value']=='AO3401A' else 'Q_NMOS_GSD'
  drawings=sx.loads(json.loads((OUT/'mosfet-graphics.json').read_text())[standard])
  def scale(o):
   if isinstance(o,list):
    if o and str(o[0]) in ['xy','center']:o[1:]=[round(float(z)*2,4) for z in o[1:]]
    elif o and str(o[0])=='radius':o[1]=round(float(o[1])*2,4)
    else:
     for sub in o:scale(sub)
  scale(drawings);shapes[1]=''.join(sx.dumps(z) for z in drawings)+line((-3,0),(-2,0))
 elif typ=='Relay':
  units[1]=[pin('A1',0,-4,'U'),pin('A2',0,4,'D')];shapes[1]=rect(-1.5,-2,1.5,2)+line((0,-4),(0,-2))+line((0,2),(0,4))
  for u,c,nc,no in [(2,'11','12','14'),(3,'21','22','24')]:
   units[u]=[pin(c,-5,0,'L'),pin(nc,5,-2,'R'),pin(no,5,2,'R')];shapes[u]=line((-5,0),(-2,0))+line((-2,0),(2,-2))+line((2,-2),(5,-2))+line((2,2),(5,2))
 elif typ=='Volume':
  for u,ns in [(1,['1','2','3']),(2,['4','5','6'])]:
   units[u]=[pin(ns[0],0,-5,'U'),pin(ns[1],5,0,'R'),pin(ns[2],0,5,'D')];shapes[u]=rect(-.6,-3,.6,3)+line((0,-5),(0,-3))+line((0,3),(0,5))+line((5,0),(1,0))+poly([(1.8,-.6),(1,0),(1.8,.6)])
 elif typ=='Jack':box(1,['T','R','S'],[])
 elif typ=='USB_C':box(1,['A5','B5','A6','B6','A7','B7','A8','B8'],['A4','A9','B4','B9'],bottom=['A1','A12','B1','B12','SH'])
 elif typ=='BQ24074':box(1,['13','2','3','1'],['10','11','6','9','7','15'],bottom=['4','5','8','17','12','14','16'])
 elif typ=='TPS61085':box(1,['6','3','7'],['5','2','1','8'],bottom=['4'])
 elif typ=='LDO':box(1,['1','3'],['5','4'],bottom=['2'])
 elif typ=='Watch':box(1,['5','3'],['1','4'],top=['6'],bottom=['2'])
 elif typ=='Protector':box(1,['5','6'],['3','2','1'],bottom=['4'])
 elif typ=='DualFF':
  box(1,['2','3'],['5','6'],top=['4'],bottom=['1'])
  box(2,['12','11'],['9','8'],top=['10'],bottom=['13'])
  box(3,[],[],top=['14'],bottom=['7'],w=2)
 elif typ in ['Test','Feed']:
  units[1]=[pin('1',0,2,'D')];shapes[1]=f'(circle(center 0 0)(radius 0.75)(stroke(width 0.2)(type default))(fill(type none)))'+line((0,0),(0,2));h=1
 else:raise ValueError((ref,typ))
 # Pins drawn inside the graphic for passives; IC pins use 2 grid leads.
 passive=typ in ['R','C','CP','L','Fuse','NTC','LED','Schottky','Flyback','PowerSwitch','Lid','Holder','Test','Feed']
 text='(symbol '+quote('READ:'+key)+'(pin_names(offset 0.5)'+(' hide' if passive or typ in ['OPA1688','Window','JAN6418'] else '')+')(in_bom yes)(on_board yes)'
 if passive:text+='(pin_numbers hide)'
 for id,n in enumerate(['Reference','Value','Footprint','Datasheet']):text+=f'(property {quote(n)} "" (id {id})(at 0 0 0){font()}'+')'
 for u,ps in units.items():
  text+='(symbol '+quote(key+f'_{u}_1')+shapes[u]
  for n,x,y,d in ps:
   name,et=pins[n];angle={'L':0,'R':180,'U':270,'D':90}[d]
   text+=f'(pin {et} line(at {mm(x)} {mm(-y)} {angle})(length {0 if passive else mm(2)})(name {quote(name)}{font(.9)})(number {quote(n)}{font(.8)}))'
  text+=')'
 text+=')';library[key]=text;geom[key]=(units,h,typ);return key
class Page:
 def __init__(self,num,title,sub):
  self.num=num;self.title=title;self.sub=sub;self.name=f'{num:02d}-'+title.lower().replace(' ','-');self.id=uid(self.name);self.items=[];self.pins={};self.segs=[];self.ports={};self.keys=set();self.symbols=[]
  self.text(title,8,9,2.4);self.text(sub,8,13,1.1)
 def text(self,t,x,y,size=1.2):self.items.append(f'(text {quote(t)}(at {mm(x)} {mm(y)} 0)(effects(font(size {size} {size}))(justify left top))(uuid {uid(self.name+str(len(self.items)))}))')
 def comp(self,ref,x,y,mode='H',u=1):
  key=define(ref,mode);self.keys.add(key);units,h,typ=geom[key];assert u not in placed[ref],(ref,u);placed[ref].add(u)
  symid=uid(ref+':'+str(u)); ps={}
  for n,dx,dy,d in units[u]:
   pt=(x+dx,y+dy);self.pins[(ref,n)]=(pt,netmap[ref].get(n,'-'),d);ps[n]=pt
  r=rows[ref];non=ref.startswith('#');attrs='(in_bom no)(on_board no)' if non else '(in_bom yes)(on_board yes)'
  symbol=f'(symbol(lib_id {quote("READ:"+key)})(at {mm(x)} {mm(y)} 0)(unit {u}){attrs}(uuid {symid})'
  for id,n in enumerate(['Reference','Value','Footprint','Datasheet']):
   val=[ref,r['Value'],r['Provisional footprint'],''][id]
   if mode=='V' and typ in ['R','C','CP','L','Fuse','NTC','PowerSwitch','Lid','Holder','LED','Schottky','Flyback']:px,py=x+2.5,y-1+id*2
   elif typ in ['R','C','CP','L','Fuse','NTC','PowerSwitch','Lid','Holder','LED','Schottky','Flyback']:px,py=x,y-2.4 if id==0 else y+2.4
   elif typ=='FET':px,py=x+6,y-1+id*2
   elif typ=='JAN6418':px,py=x+7,y-4+id*2
   elif typ=='Relay' and u==1:px,py=x+5,y-3+id*2
   elif typ=='Relay':px,py=x,y-7+id*2
   else:px,py=x+3,y-h-4+id*2
   symbol+=f'(property {quote(n)} {quote(val)}(id {id})(at {mm(px)} {mm(py)} 0)(effects(font(size 1.27 1.27))'+(' hide' if id>1 or non else '')+'))'
  for n in ps:symbol+=f'(pin {quote(n)}(uuid {uid(ref+str(u)+n)}))'
  symbol+=f'(instances(project "Slim-readable"(path "/{uid("root")}/{self.id}"(reference {quote(ref)})(unit {u})))))';self.symbols.append(symbol)
  instances.append(f'(path "/{self.id}/{symid}"(reference {quote(ref)})(unit {u})(value {quote(r["Value"])})(footprint {quote(r["Provisional footprint"])}))')
  return ps
 def wire(self,*pts):
  for a,b in zip(pts,pts[1:]):
   if a!=b:assert a[0]==b[0] or a[1]==b[1],(a,b);self.segs.append((a,b))
 def port(self,net,pt):self.ports[pt]=net
 def branch(self,ref,x,y,top,bottom='GND',mode='V'):
  p=self.comp(ref,x,y,mode);self.wire((x,y-5),p['1']);self.port(top,(x,y-5));self.wire(p['2'],(x,y+5));self.port(bottom,(x,y+5));return p
 def finish(self):
  # Split wires at all branch endpoints/pins. Plain crossings do not create a junction.
  points=set(self.ports)|{v[0] for v in self.pins.values()}|{p for ab in self.segs for p in ab};graph=defaultdict(set);segments=set()
  for a,b in self.segs:
   on=sorted(p for p in points if min(a[0],b[0])<=p[0]<=max(a[0],b[0]) and min(a[1],b[1])<=p[1]<=max(a[1],b[1]) and (a[0]==b[0]==p[0] or a[1]==b[1]==p[1]))
   for c,d in zip(on,on[1:]):graph[c].add(d);graph[d].add(c);segments.add((c,d))
  pn=defaultdict(set)
  for pt,net,d in self.pins.values():pn[pt].add(net)
  seen=set();labels=dict(self.ports)
  for pt in points:
   if pt in seen:continue
   todo=[pt];island=set()
   while todo:
    cur=todo.pop()
    if cur in island:continue
    island.add(cur);todo.extend(graph[cur]-island)
   seen|=island; nets=set().union(*(pn[p] for p in island))|{self.ports[p] for p in island if p in self.ports}
   assert len(nets)<=1,(self.name,'SHORT',nets,island)
   if not nets:continue
   net=next(iter(nets))
   if net=='-':
    assert len(island)==1
    self.items.append(f'(no_connect(at {mm(pt[0])} {mm(pt[1])})(uuid {uid(self.name+str(pt)+"nc")}))');continue
   if not any(p in self.ports for p in island):
    opts=[(p,d) for p,n,d in self.pins.values() if p in island];anchor,d=opts[0]
    # Put an island label at a free wire end when available; otherwise add a short outward lead.
    free=[p for p in island if len(graph[p])==1 and p not in pn]
    if free:anchor=free[0]
    else:
     dx,dy={'L':(-3,0),'R':(3,0),'U':(0,-3),'D':(0,3)}[d];end=(anchor[0]+dx,anchor[1]+dy);segments.add((anchor,end));anchor=end
    labels[anchor]=net
  for a,b in sorted(segments):self.items.append(f'(wire(pts(xy {mm(a[0])} {mm(a[1])})(xy {mm(b[0])} {mm(b[1])}))(stroke(width 0)(type default))(uuid {uid(self.name+str((a,b)))}))')
  for p,adj in graph.items():
   if len(adj)>2:self.items.append(f'(junction(at {mm(p[0])} {mm(p[1])})(diameter 0)(color 0 0 0 0)(uuid {uid(self.name+str(p)+"junction")}))')
  for (x,y),net in labels.items():self.items.append(f'(global_label {quote(net)}(shape input)(at {mm(x)} {mm(y)} 0)(effects(font(size 1 1))(justify left))(uuid {uid(self.name+str((x,y))+net)}))')
  header=f'(kicad_sch(version 20211123)(generator eeschema)(uuid {self.id})(paper "A3")(title_block(title "JAN6418 Slim — {self.title}")(rev "E08 documentation D1")(company "Simao Lopes | AI-assisted redraw")(comment 1 "Same E08 circuitry. Documentation only; manufacturing sources unchanged."))'
  (OUT/(self.name+'.kicad_sch')).write_text(header+'(lib_symbols'+''.join(library[k] for k in sorted(self.keys))+')\n'+'\n'.join(self.items+self.symbols)+')',encoding='utf8')
pages=[]
def page(title,sub):p=Page(len(pages)+2,title,sub);pages.append(p);return p
# Sheet 2: USB and charger. Continuous input/output rails, shared ground and programming network.
p=page('USB and charger','USB-C 5 V input → BQ24074 power path → SYS. BAT goes to the cell interface on sheet 3.')
j=p.comp('J3',28,40);u=p.comp('U7',88,40)
for n in ['A4','A9','B4','B9']:p.wire(j[n],(45,j[n][1]))
p.wire((45,35.5),(45,44.5),(58,44.5),(58,u['13'][1]),u['13']);p.port('VBUS',(58,35.5));p.wire((58,35.5),(58,44.5))
for n in ['10','11','6']:p.wire(u[n],(108,u[n][1]))
p.wire((108,u['10'][1]),(108,u['6'][1]));p.port('SYS',(108,u['10'][1]))
for n in ['2','3']:p.wire(u[n],(72,u[n][1]))
p.wire((72,u['2'][1]),(72,u['3'][1]));p.port('BAT',(72,u['2'][1]))
for r,x,net in [('R20',15,'CC1'),('R21',40,'CC2'),('C20',60,'VBUS'),('C21',75,'BAT'),('C22',100,'SYS'),('TH1',120,'TS')]:p.branch(r,x,76,net)
for r,x,net in [('R22',70,'SET'),('R23',92,'LIM'),('R24',114,'TMR')]:p.branch(r,x,96,net)
a=p.comp('R25',127,30);b=p.comp('D2',144,30);p.wire(a['2'],(134,30),(134,38),(150,38),(150,30),b['2']);p.port('SYS',a['1']);p.port('CHG',b['1'])
p.text('Charge indication',120,23);p.text('R20/R21 identify a USB-C sink. Data pins are intentionally unused.',8,61)
p.text('R22 charge current / R23 input limit / R24 timer. Values are preserved from E08.',8,108,1)
# Sheet 3 cell interface
p=page('Cell interface','Bare-cell interface, low-side protection and lid-controlled back-to-back P-channel MOSFETs. NEG is not GND.')
b=p.comp('BT1',18,33);f=p.comp('F1',36,33);p.wire(b['1'],(13,33),(13,24),(30,24),(30,33),f['1']);p.port('CELL',(13,24));p.port('PRE',f['2'])
p.text('F1 MUST REMAIN OPEN\nExisting engineering hold — not changed by this redraw.',8,41,1.1)
q9=p.comp('Q9',66,32);q11=p.comp('Q11',99,32)
p.wire(q9['2'],(68,45),(101,45),q11['2']);p.port('SRC',(82,45));p.port('PRE',q9['3']);p.port('BAT',q11['3'])
p.wire(q9['1'],(55,32),(55,20),(88,20),(88,32),q11['1']);p.port('RG',(72,20))
p.branch('R102',123,30,'RG','SRC');p.branch('C101',145,30,'RG','SRC')
u=p.comp('U14',27,77);q7=p.comp('Q7',66,78);q8=p.comp('Q8',100,78)
p.wire(q7['3'],(68,66),(102,66),q8['3']);p.port('DD',(83,66))
p.port('NEG',q7['2']);p.port('GND',q8['2']);p.port('NEG',b['2'])
p.branch('R100',14,100,'BAT','BS');p.branch('C100',37,100,'BS','NEG');p.branch('R101',60,100,'GND','VM')
p.branch('R104',85,100,'PRE','NEG');p.branch('R103',110,100,'RG','DRIVE');p.text('BQ29728 + Q7/Q8\nCell negative protection',8,59)
q=p.comp('Q10',137,77);p.port('PRE',q['1']);p.port('NEG',q['2']);p.port('SINK',q['3'])
a=p.comp('SW2',129,96);b=p.comp('SW3',146,96);p.wire(a['2'],b['1']);p.port('DRIVE',a['1']);p.port('SINK',b['2'])
p.text('SW2 / SW3 are PCB harness pads. P09 adds an off-board SW4 contact in series with SW2. See BUILD.md; not a PCB jumper.',8,109,1)
# Sheet 4 rails
p=page('Power rails','VIN → switched boost RAW → filtered AV; separate HEAT supply and MID reference. Rail names retain the E08 net names.')
u=p.comp('U4',55,40);l=p.comp('L1',58,24);d=p.comp('D1',88,24,'F')
p.wire(l['2'],(72,24),d['2']);p.wire(u['5'],(72,u['5'][1]),(72,24));p.port('LX',(72,24));p.port('VIN',l['1']);p.port('RAW',d['1'])
a=p.comp('R12',110,36,'V');b=p.comp('R13',110,53,'V');p.wire(a['2'],b['1']);p.port('RAW',a['1']);p.port('GND',b['2']);p.wire((110,45),(92,45),(92,u['2'][1]),u['2']);p.port('FB',(110,45))
a=p.comp('R26',72,61,'V');b=p.comp('C28',72,78,'V');p.wire(a['2'],b['1']);p.port('COMP',a['1']);p.port('GND',b['2'])
for r,x,net in [('C25',15,'VIN'),('C26',32,'VIN'),('C27',51,'SS'),('C23',131,'RAW'),('C24',149,'RAW')]:p.branch(r,x,55,net)
a=p.comp('R11',106,77);p.port('RAW',a['1']);p.port('AV',a['2']);p.branch('C10',124,82,'AV')
p.comp('U6',27,90);p.branch('C29',10,95,'VIN');p.branch('C30',48,95,'HEAT')
a=p.comp('R7',146,82,'V');b=p.comp('R8',146,100,'V');p.wire(a['2'],b['1']);p.port('AV',a['1']);p.port('MID',(146,91));p.port('GND',b['2']);p.branch('C9',128,101,'MID')
for r,x in [('TP7',70),('TP8',83),('TP9',96),('TP10',109),('TP11',122)]:p.comp(r,x,96)
for r,x in [('#FLG01',15),('#FLG02',35),('#FLG03',55)]:p.comp(r,x,105)
p.text('TP7 GND / TP8 HEAT / TP9 RAW / TP10 AV / TP11 MID. Names are node IDs, not measured voltages.',8,17,.95)
# Sheets 5/6 identical left-to-right audio architecture, original channel references.
for side,prefix,rr in [('Left audio','L',{'in':'C3','grid':'R30','tail':'R32','load':'R2','supply':'R4','tube':'U1','bypass':'C5','couple':'C8','bias':'R5','amp':'U3','dec':'C31','sumA':'R15','sumB':'R16','fa':'R40','ka':'R41','ca':'C40','cfa':'C50','fb':'R42','kb':'R43','cb':'C41','cfb':'C51','out':'C12','bleed':'R34','dis':'R38','outer':'R36','platecap':'C34','tpF':'TP1','tpP':'TP2','tpAC':'TP3'}),('Right audio','R',{'in':'C6','grid':'R31','tail':'R33','load':'R3','supply':'R14','tube':'U2','bypass':'C15','couple':'C7','bias':'R6','amp':'U5','dec':'C32','sumA':'R17','sumB':'R18','fa':'R44','ka':'R45','ca':'C42','cfa':'C52','fb':'R46','kb':'R47','cb':'C43','cfb':'C53','out':'C11','bleed':'R35','dis':'R39','outer':'R37','platecap':'C35','tpF':'TP4','tpP':'TP5','tpAC':'TP6'})]:
 p=page(side,'Input → volume → JAN6418 → two parallel OPA1688 sections → output capacitor → protection on sheet 8. Signal flows left to right.')
 if prefix=='L':p.comp('J1',24,72)
 c=p.comp(rr['in'],18,43);p.port(prefix+'IN',c['1'])
 v=p.comp('RV1',31,52,u=1 if prefix=='L' else 2);hi,wiper,lo=('1','2','3') if prefix=='L' else ('4','5','6');p.wire(c['2'],(31,43),v[hi]);p.port('GND',v[lo])
 g=p.comp(rr['grid'],44,52);p.wire(v[wiper],g['1']);t=p.comp(rr['tube'],62,52);p.wire(g['2'],t['4'])
 load=p.comp(rr['load'],62,32,'V');p.wire(load['2'],t['1']);p.wire(t['2'],(65,40),(62,40));p.port(prefix+'PL',(62,40))
 sup=p.comp(rr['supply'],48,22);p.port('RAW',sup['1']);p.wire(sup['2'],(62,22),load['1']);p.port(prefix+'B',(62,22));p.branch(rr['bypass'],79,27,prefix+'B')
 tail=p.comp(rr['tail'],60,66,'V');p.wire(t['3'],tail['1']);p.port('GND',tail['2']);p.port('HEAT',t['5'])
 c=p.comp(rr['couple'],80,52);p.wire((62,40),(73,40),(73,52),c['1']);p.port(prefix+'SIG',c['2'])
 p.branch(rr['bias'],89,70,prefix+'SIG','MID');p.branch(rr['platecap'],41,85,prefix+'PL')
 a=p.comp(rr['amp'],110,37,u=1);b=p.comp(rr['amp'],110,70,u=2)
 for pin in [a['3'],b['5']]:p.wire((97,pin[1]),pin)
 p.wire((97,35),(97,68));p.port(prefix+'SIG',(97,35))
 for amp,out,minus,feedback,groundR,groundC,fcap,sumref,y in [(a,'1','2','fa','ka','ca','cfa','sumA',37),(b,'7','6','fb','kb','cb','cfb','sumB',70)]:
  r=p.comp(rr[feedback],110,y+10,'F');cap=p.comp(rr[fcap],110,y+17,'F');sr=p.comp(rr[sumref],127,y)
  p.wire(amp[out],sr['1']);p.wire((120,y),(120,y+17),cap['1']);p.wire((120,y+10),r['1'])
  p.wire(amp[minus],(101,y+2),(101,y+17),cap['2']);p.wire((101,y+10),r['2'])
  gr=p.comp(rr[groundR],93,y+15,'V');gc=p.comp(rr[groundC],93,y+25,'V');p.wire((101,y+10),(93,y+10),gr['1']);p.wire(gr['2'],gc['1']);p.port('GND',gc['2'])
 p.wire((129,37),(136,37),(136,70),(129,70));p.port(prefix+'SUM',(136,52))
 oc=p.comp(rr['out'],146,52);p.wire((136,52),oc['1']);p.port(prefix+'AC',oc['2'])
 p.branch(rr['bleed'],145,78,prefix+'AC');p.branch(rr['dis'],145,98,prefix+'D')
 fb=p.comp(rr['outer'],72,92,'F');p.wire(oc['2'],(156,52),(156,104),(74,104),fb['1']);p.wire(fb['2'],(52,92),(52,52),t['4']);p.text('Outer feedback from the pre-relay AC node',52,106,1)
 p.comp(rr['amp'],22,89,u=3);p.branch(rr['dec'],10,91,'AV')
 for key,x in [('tpF',42),('tpP',55),('tpAC',68)]:p.comp(rr[key],x,104)
 p.text('JAN6418: grid 2 tied to plate. HEAT is shared; F− returns through the channel tail resistor. No new bias targets are implied.',8,17,.95)
# Sheet 7 monitoring
p=page('Fault sensing','DC and peak windows watch LAC/RAC before the relays. Open-collector outputs share PERMIT; no safety certification implied.')
for chip,refs,senseN,refN,y in [('U10',['R70','R71','R72','C63','R73','R74','C64','R75','R76','C65'],('LSNS','RSNS'),('HIGH','LOW'),29),('U13',['R90','R91','R92','C82','R93','R95','R94','R96','R98','R97'],('PKL','PKR'),('TOP','BOT'),77)]:
 a=p.comp(refs[0],17,y,'V');b=p.comp(refs[1],17,y+10,'V');c=p.comp(refs[2],17,y+20,'V');p.wire(a['2'],b['1']);p.wire(b['2'],c['1']);p.port('VIN',a['1']);p.port('GND',c['2']);p.port(refN[0],(17,y+5));p.port(refN[1],(17,y+15))
 for u,x,yy in [(1,81,y),(2,81,y+19),(3,128,y),(4,128,y+19)]:p.comp(chip,x,yy,u=u)
 for net,x in zip(senseN,[44,59]):
  idx=0 if x==44 else 1
  if chip=='U10':rs=[('R73','R74','C64'),('R75','R76','C65')][idx];p.branch(rs[0],x,y,'VIN',net);p.branch(rs[1],x,y+16,'LAC' if idx==0 else 'RAC',net);p.branch(rs[2],x,y+28,net)
  else:rs=[('R93','R95','R94'),('R96','R98','R97')][idx];p.branch(rs[0],x,y,'VIN',net);p.branch(rs[1],x,y+16,'LAC' if idx==0 else 'RAC',net);p.branch(rs[2],x,y+28,net)
 p.comp(chip,151,y+8,u=5);p.branch('C63' if chip=='U10' else 'C82',151,y+27,'VIN')
 pt=lambda ref,n:p.pins[(ref,str(n))][0]
 for ix in [0,1]:
  up,feed,down=([('R73','R74','C64'),('R75','R76','C65')] if chip=='U10' else [('R93','R95','R94'),('R96','R98','R97')])[ix]
  bx=50 if ix==0 else 65
  ends=[pt(up,2),pt(feed,2),pt(down,1)]
  for end in ends:p.wire(end,(bx,end[1]))
  p.wire((bx,min(e[1] for e in ends)),(bx,max(e[1] for e in ends)))
  trunk=68 if ix==0 else 115;offset=6 if ix==0 else 9;minus='4' if ix==0 else '8';plus='7' if ix==0 else '11'
  if ix==0:p.wire((bx,y+2),(bx+2,y+2),(bx+2,y+offset),(trunk,y+offset),(trunk,y+2),pt(chip,minus))
  else:p.wire((bx,y+2),(bx,y+offset),(trunk,y+offset),(trunk,y+2),pt(chip,minus))
  p.wire((trunk,y+2),(trunk,y+17),pt(chip,plus))
 p.segs=[(a,b) for a,b in p.segs if not any(end in p.ports and p.ports[end] in senseN for end in [a,b])]
 p.ports={point:net for point,net in p.ports.items() if net not in senseN}
 for n,bx in [('2',94),('1',94),('14',141),('13',141)]:
  end=pt(chip,n);p.wire(end,(bx,end[1]),(bx,y+24))
 p.wire((94,y+24),(141,y+24));p.port('PERMIT',(141,y+24))
p.text('U10: filtered DC window',8,19);p.text('U13: wider peak window',8,67)
# Sheet 8 relays and startup
p=page('Headphone isolation','LAC/RAC → K1 → K2 → J2. K1 discharges to LD/RD at rest; K2 opens the headphone path. Contacts shown unenergized.')
j=p.comp('J2',145,38);p.port('GND',j['S'])
for k,u,y,ac,iso,hp in [('K1',2,30,'LAC','LISO','LHP'),('K1',3,55,'RAC','RISO','RHP')]:
 a=p.comp(k,61,y,u=u);b=p.comp('K2',109,y+2,u=u);p.port(ac,a['11' if u==2 else '21']);p.wire(a['14' if u==2 else '24'],b['11' if u==2 else '21']);p.port(iso,(87,y+2));p.port('LD' if u==2 else 'RD',a['12' if u==2 else '22'])
 p.wire(b['14' if u==2 else '24'],(128,y+4),(128,j['T' if u==2 else 'R'][1]),j['T' if u==2 else 'R'])
for k,q,d,r,x,cl in [('K1','Q1','D3','R67',61,'CLAMP'),('K2','Q6','D4','R88',109,'CLAMP2')]:
 coil=p.comp(k,x,81,u=1);fet=p.comp(q,x-2,101);p.wire(coil['A2'],fet['3']);p.port('RAW',coil['A1']);p.port('GATE',fet['1']);p.port('GND',fet['2']);p.branch(r,x+18,79,cl,'RAW');di=p.comp(d,x+18,96,'V');p.port(cl,di['1']);p.wire(di['2'],(x+24,98),(x+24,91),(x,91),(x,97))
u=p.comp('U8',23,30);v=p.comp('U9',23,79)
for ref,x,y,top,bot in [('R60',10,48,'VIN','UV'),('R61',10,62,'UV','GND'),('R62',37,48,'VIN','PERMIT'),('R63',10,96,'RAW','HV'),('R64',10,104,'HV','GND'),('R65',37,93,'VIN','GATE'),('R66',37,104,'GATE','GND'),('C60',45,30,'VIN','GND'),('C61',45,73,'VIN','GND'),('C62',77,104,'DELAY','GND')]:p.branch(ref,x,y,top,bot)
p.text('U8 supply permission; U9 RAW supervision / start delay. GATE controls both relay coils.',73,69,1.1)
# Sheet 9 switched supply and fault latch
p=page('Power control and latch','SW1 commands power. U11 supervises SWRAW; U12 remembers an armed fault. Q2 is the switched SYS → VIN path.')
sw=p.comp('SW1',24,28);r=p.comp('R89',47,28);p.wire(sw['2'],r['1']);p.port('SYS',sw['1']);p.port('SWRAW',r['2'])
p.comp('U11',27,63);p.branch('R80',10,85,'SWRAW','CHECK');p.branch('R81',10,101,'CHECK');p.branch('R82',31,101,'GOOD','CHECK');p.branch('R83',52,85,'SWRAW','GOOD');p.branch('C80',52,103,'SWRAW')
a=p.comp('Q2',133,28);p.port('SYS',a['2']);p.port('VIN',a['3']);p.branch('R84',112,27,'SYS','PG')
p.comp('Q3',131,59);p.comp('Q4',131,96);p.branch('R85',112,58,'GOOD','RUN');p.branch('R86',112,89,'RUN')
p.comp('U12',79,38,u=1);p.comp('U12',79,75,u=2);p.comp('U12',79,103,u=3);p.branch('C81',98,104,'SWRAW')
p.comp('Q5',56,55);p.branch('R87',58,32,'SWRAW','FALL')
# Wire the latch as a readable logic chain instead of another label-only component register.
def P(ref,n):return p.pins[(ref,str(n))][0]
p.wire(P('R89',2),(63,28),(63,36.5),P('U12',2));p.wire((63,32.5),P('U12',4))
p.wire(P('R89',2),(58,28),P('R87',1));p.wire(P('R87',2),P('Q5',3))
p.wire(P('Q5',3),(64,51),(64,76.5),P('U12',11))
p.wire(P('U12',5),(91,36.5),(91,64),(66,64),(66,73.5),P('U12',12))
p.wire(P('U12',9),(97,73.5),(97,96),P('Q4',1))
p.wire(P('R80',2),P('R81',1));p.wire(P('U11',5),(14,61.5),(14,93),(10,93))
p.wire(P('R82',2),(20,103),(20,93),(10,93))
p.wire(P('U11',1),(41,61.5),(41,87),P('R83',2))
p.wire((41,61.5),(41,49),(79,49),P('U12',1));p.wire(P('R82',1),(41,99),(41,87))
p.wire(P('R85',2),(121,60),(121,59),P('Q3',1))
p.wire((121,60),(121,92),P('Q4',3));p.wire(P('R86',1),(121,87))
p.wire(P('Q3',3),(145,55),(145,39),(123,39),(123,28),P('Q2',1));p.wire(P('R84',2),(123,29),(123,28))
p.wire(P('R84',1),(112,20),(142,20),(142,32),P('Q2',2))
p.text('U12A arms; U12B latches LOCK after an armed falling GATE edge. Component/pin identity is preserved.',8,108,1)
for p in pages:p.finish()
# Every source component and unit must have been placed once; preserve all numbered pins.
expected={ref:set(meta[ref]) for ref in rows}
actual=defaultdict(set)
for p in pages:
 for ref,n in p.pins:actual[ref].add(n)
assert dict(actual)==expected,('Missing/extra pins',{r:expected[r]-actual[r] for r in expected if expected[r]!=actual[r]},set(actual)-set(expected))
rootid=uid('root');root='(kicad_sch(version 20211123)(generator eeschema)(uuid '+rootid+')(paper "A3")(title_block(title "JAN6418 Slim — circuit guide")(rev "E08 documentation D1")(company "Simao Lopes | AI-assisted redraw")(comment 1 "Documentation-only redraw; frozen E08 manufacturing project is unchanged."))(lib_symbols)'
index=Page(1,'JAN6418 Slim','Circuit guide | E08 two-layer prototype | Same electrical design, drawn for people.')
index.text('READ THE CIRCUIT',9,23,2)
index.text('Audio: J1 → RV1 → JAN6418 → parallel OPA1688 drivers → coupling capacitor → K1 / K2 → J2\nPower: USB-C / cell interface → SYS → switched VIN → RAW / AV and HEAT\nProtection: DC and peak windows → PERMIT → start delay / relay drive → fault latch',9,30,1.6)
index.text('How to use this drawing',9,52,1.8)
index.text('Each page has one job. Follow the green wires within a page; named ports connect between pages.\nLeft and right audio have their own pages. Multi-section ICs and relay contacts use the same reference\nwith unit letters; their supply sections are shown explicitly. NEG and GND are distinct nets.\nValues, footprints, reference designators, unused pins and pin-to-net assignments are preserved.',9,59,1.3)
index.text('BUILD STATUS',9,83,1.8)
index.text('PCB fabrication was reported submitted by the owner. This is not a tested hardware schematic.\nLeave F1 open; no battery, USB or headphones until independent protection / interlock review.\nThe P09 SW4 series contact is external wiring, not a component on the PCB netlist. See BUILD.md.\nManufacturing source: electronics/E08/. This drawing does not replace the submitted files.',9,90,1.25)
root+='\n'+'\n'.join(index.items)
for i,p in enumerate(pages):
 x,y=(100 if i<4 else 130),23+(i%4)*19
 root+=f'(sheet(at {mm(x)} {mm(y)})(size {mm(25)} {mm(10)})(stroke(width 0.2)(type default))(fill(color 0 0 0 0))(uuid {p.id})(property "Sheetname" {quote(str(p.num)+" · "+p.title)}(id 0)(at {mm(x)} {mm(y-1)} 0)(effects(font(size 1.2 1.2))(justify left bottom)))(property "Sheetfile" {quote(p.name+".kicad_sch")}(id 1)(at {mm(x)} {mm(y+11)} 0)(effects(font(size 1 1))(justify left top))))'
root+='(sheet_instances(path "/"(page "1"))'+''.join(f'(path "/{p.id}"(page {quote(p.num)}))' for p in pages)+')(symbol_instances'+''.join(instances)+'))'
(OUT/'Slim-readable.kicad_sch').write_text(root,encoding='utf8')
# Local symbol library makes this an editable drawing, not only an embedded-cache PDF.
(OUT/'READ.kicad_sym').write_text('(kicad_symbol_lib(version 20211014)(generator kicad_symbol_editor)'+''.join(v.replace('"READ:'+k+'"','"'+k+'"',1) for k,v in library.items())+')',encoding='utf8')
(OUT/'sym-lib-table').write_text('(sym_lib_table\n  (version 7)\n  (lib (name "READ") (type "KiCad") (uri "${KIPRJMOD}/READ.kicad_sym") (options "") (descr "E08 documentation symbols, original pin identities"))\n)\n')
print('Wrote',len(pages)+1,'sheets;',len(rows),'references;',sum(map(len,expected.values())),'pins. No manufacturing files written.')
