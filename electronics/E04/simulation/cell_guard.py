"""E04: connectivity regression, first-trip model and generic slow ramp polarity experiment. No safety claims."""
from engine import root,run,vec
import csv,itertools
nets={r['Ref']:[p.split(':')[1] for p in r['Pin:net'].split()] for r in csv.DictReader((root.parent/'circuit.csv').open())}
expected={'BT1':'CELL NEG','F1':'CELL PRE','U14':'- CG DG NEG BS VM','R100':'BAT BS','C100':'BS NEG','R101':'GND VM','Q7':'DG NEG DD','Q8':'CG GND DD','Q9':'RG BAT PRE','Q10':'PRE BAT RG','R102':'RG NEG','TH1':'TS GND'}
for k,v in expected.items():assert nets[k]==v.split(),k
for net in ('NEG','CELL','PRE','DD','RG','DG','CG','VM','BS'):
    assert {k for k,v in nets.items() if net in v}=={k for k,v in expected.items() if net in v.split()}
# BQ29728 nominal Table 4; assume F1 closed, ignore delay variation, release, gate transients, and sense errors.
with (root/'trips.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow('cell_V current_A Rpair Vminus event delay_ms'.split())
    for v,i,r in itertools.product([2.6,3.8,4.35],[-2,-.493,.845,2,12],[.04,.064,.096,.15]):
        vm=i*r;events=[(1250,'OV')]*(v>=4.28)+[(144,'UV')]*(v<=2.8)+[(8,'OCC')]*(vm<=-.1)+[(8,'OCD')]*(vm>=.15)+[(.25,'SC')]*(vm>=.5)
        t,name=min(events,default=(0,'none'));w.writerow([v,i,r,vm,name,t])
# Study only the common-source Q9/Q10 polarity gate with NEG=0. Generic MOS, source-tied body. No U14/charger model.
with (root/'polarity.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow('cell_V prebias_V threshold_abs_V BAT_V RG_V cell_current_A peak_abs_A'.split())
    for v,bias,vt in itertools.product([-4.2,-3.0,3.0,3.7,4.2],[0,4.2],[.55,1.1]):
        deck=f'''E04 slow ramp polarity-only screen
Vcell cell 0 pwl(0 0 1m {v})
Crg rg 0 1n
Csys bat 0 10u
Rf cell pre 0.1
M9 pre rg bat bat PM w=1u l=1u
M10 rg pre bat bat PM w=1u l=1u
R102 rg 0 470k
Vbus sys 0 {bias}
Rbus sys bat {10 if bias else 1e9}
Rload bat 0 1k
.model PM PMOS(level=1 vto=-{vt} kp=5 is=1e-12)
.end'''
        run('tran 2u 8m',deck=deck);assert vec('time')[-1]>=.007999
        bat=vec('bat')[-1];gate=vec('rg')[-1];current=vec('vcell#branch')[-1];worst=max(abs(vec('vcell#branch')));w.writerow([v,bias,vt,bat,gate,current,worst]);print(v,bias,vt,bat,current,worst)
        if v==3 and bias:print('low cell prebiased:',vt,bat,gate,current)
print('First-trip matrix and slow ramp screen complete. No battery characterization or dynamic validation.')
rows=list(csv.DictReader((root/'polarity.csv').open()))
assert len(rows)==20
for a in rows:
    if float(a['cell_V'])<0: assert float(a['peak_abs_A'])<1e-5,a
    elif float(a['prebias_V'])==0:assert float(a['BAT_V'])>2.8,a
