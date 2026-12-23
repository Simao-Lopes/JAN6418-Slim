"""E04 quasi-static corners + event simulation. Not a semiconductor or safety model."""
from protection import p,val,csv,itertools
nets={r['Ref']:[q.split(':')[1] for q in r['Pin:net'].split()] for r in csv.DictReader((p.parent/'circuit.csv').open())}
for ref,ns in {'SW1':'SYS CONTROL','R89':'CONTROL SWRAW','Q2':'PG SYS VIN','Q3':'RUN GND PG','Q4':'LOCK GND RUN','Q5':'GATE GND FALL','Q6':'GATE GND COIL2','U11':'GOOD GND SWRAW - CHECK SWRAW','U12':'GOOD SWRAW GATE SWRAW ARMED - GND - LOCK SWRAW FALL ARMED GOOD SWRAW','U13':'PERMIT PERMIT VIN PKL TOP BOT PKL PKR TOP BOT PKR GND PERMIT PERMIT','K2':'RAW - LISO LHP RHP RISO - COIL2'}.items():assert nets[ref]==ns.split(),ref
R=lambda i:val('R'+str(i))
assert [R(i) for i in [93,94,95]]==[R(i) for i in [96,97,98]]
def uv(k,ref,low):
 # CHECK=ref. GOOD low assumed 0 or 100 mV; high loaded by R82 and R85+R86.
 a,b,c,d,e,f=[R(i)*j for i,j in zip([80,81,82,83,85,86],k)]
 up=ref+a*(ref/b+(ref-low)/c)
 def margin(x):
  good=(x/d+ref/c)/(1/d+1/c+1/(e+f));return (x-ref)/a+(good-ref)/c-ref/b
 return up,-margin(0)/(margin(1)-margin(0))
nom=uv([1]*6,.405,0);print('SWRAW rise fall',nom)
rows=[]
for k in itertools.product(*[[(1-d),(1+d)] for d in [.001]*3+[.01]*3]):
 for ref,low in itertools.product([.405*.98,.405*1.02],[0,.1]):
  up,down=uv(k,ref,low);assert up-down>.2;rows.append((ref,low,*k,up,down))
with (p/'uv.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('ref VOL k80 k81 k82 k83 k85 k86 rise fall'.split());w.writerows(rows)
print('rise/fall ranges',[(min(x[i] for x in rows),max(x[i] for x in rows)) for i in (-2,-1)])
for supply in [3.15,4.4]:
 trips=[]
 for k in itertools.product([.999,1.001],repeat=6):
  a,b,c,d,e,f=[R(i)*j for i,j in zip(range(90,96),k)]
  for off in [-.005,.005]:
   for level in [c/(a+b+c),(b+c)/(a+b+c)]:
    trips.append(abs(((supply*level+off)*(1/d+1/e+1/f)-supply/d)*f))
 print('peak abs range',supply,min(trips),max(trips));assert min(trips)>2**.5 and max(trips)<6
# Settled steps longer than supervisor delays. A bad rail after arm falling while GOOD is true latches out.
good=arm=lock=gate=False
with (p/'sequence.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('step SWRAW qualified good armed lock enabled gate K1weld_isolated K2weld_isolated'.split())
 for event,v,ok,expected in [('off',0,0,0),('low',3.5,1,0),('warming',4,0,0),('play',4,1,1),('sag',3.5,1,1),('fault',3.5,0,0),('recovered',4,1,0),('reset',0,0,0),('play2',4,1,1),('cutoff',3,1,0),('bounce',3.5,1,0),('recharge',4,1,1)]:
  good=v>nom[int(good)];prev=gate
  if not good:arm=lock=False
  gate=bool(ok and good and not lock)
  if gate and not prev:arm=True
  if prev and not gate and good:lock=arm
  enabled=good and not lock
  assert gate==expected and (event!='recovered' or not enabled)
  # Series NO contacts after assumed settling; either one can be stuck closed.
  isolation=[not ((gate or w1) and (gate or w2)) for w1,w2 in [(1,0),(0,1)]]
  assert all(q!=gate for q in isolation)
  w.writerow([event,v,ok,good,arm,lock,enabled,gate,*isolation])
print('event checks passed; switch surge at 4.4 V (A)',4.4/(R(89)*.99))
