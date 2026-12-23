"""E05: connectivity regression, first-trip model and generic static and ramp polarity experiment. No safety claims."""
from engine import root,run,vec
import csv,itertools
nets={r['Ref']:[p.split(':')[1] for p in r['Pin:net'].split()] for r in csv.DictReader((root.parent/'circuit.csv').open())}
expected={'BT1':'CELL NEG','F1':'CELL PRE','U14':'- CG DG NEG BS VM','R100':'BAT BS','C100':'BS NEG','R101':'GND VM','Q7':'DG NEG DD','Q8':'CG GND DD','Q9':'RG BAT PRE','Q10':'PRE NEG RG','R102':'RG BAT','TH1':'TS GND'}
for k,v in expected.items():assert nets[k]==v.split(),k
for net in ('NEG','CELL','PRE','DD','RG','DG','CG','VM','BS'):
    assert {k for k,v in nets.items() if net in v}=={k for k,v in expected.items() if net in v.split()}
# BQ29728 nominal Table 4; assume F1 closed, ignore delay variation, release, gate transients, and sense errors.
with (root/'trips.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow('cell_V current_A Rpair Vminus event delay_ms'.split())
    for v,i,r in itertools.product([2.6,3.8,4.35],[-2,-.493,.845,2,12],[.04,.064,.096,.15]):
        vm=i*r;events=[(1250,'OV')]*(v>=4.28)+[(144,'UV')]*(v<=2.8)+[(8,'OCC')]*(vm<=-.1)+[(8,'OCD')]*(vm>=.15)+[(.25,'SC')]*(vm>=.5)
        t,name=min(events,default=(0,'none'));w.writerow([v,i,r,vm,name,t])
# Study only the cell-driven Q9/Q10 polarity gate with NEG=0. Generic MOS, source-tied body. No U14/charger model.
with (root/'polarity.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow('mode cell_V prebias_V threshold_abs_V BAT_V RG_V cell_current_A peak_abs_A'.split())
    for mode,v,bias,vt in itertools.product(["op","fast","slow"],[-4.2,-3.0,3.0,3.7,4.2],[0,4.2],[.55,1.1]):
        deck=f'''E05 isolated polarity-only screen
Vcell cell 0 pwl(0 0 1m {v})
Crg rg 0 1n
Csys bat 0 10u
Rf cell pre 0.1
M9 pre rg bat bat PM w=1u l=1u
M10 rg pre 0 0 NM w=1u l=1u
R102 rg bat 47k
Vbus sys 0 {bias}
Rbus sys bat {10 if bias else 1e9}
Rload bat 0 1k
.model NM NMOS(level=1 vto={vt} kp=5 is=1e-12)
.model PM PMOS(level=1 vto=-{vt} kp=5 is=1e-12)
.end'''
        if mode=='op':run('op',deck=deck.replace(f'pwl(0 0 1m {v})',str(v)))
        else:
            run('tran 2u 8m',deck=deck.replace('1m ', '1u ' if mode=='fast' else '1m '));assert vec('time')[-1]>=.007999
        bat=vec('bat')[-1];gate=vec('rg')[-1];current=vec('vcell#branch')[-1];worst=max(abs(vec('vcell#branch')));w.writerow([mode,v,bias,vt,bat,gate,current,worst]);print(v,bias,vt,bat,current,worst)
        if v==3 and bias:print('low cell prebiased:',vt,bat,gate,current)
print('First-trip matrix and polarity screen complete. No battery characterization or dynamic validation.')
rows=list(csv.DictReader((root/'polarity.csv').open()))
assert len(rows)==60
for a in rows:
    if float(a['cell_V'])<0: assert float(a['peak_abs_A'])<1e-5,a
    else:assert abs(float(a['BAT_V'])-float(a['cell_V']))<.1,a
# Contact opening, residual BAT, then second insertion. Keep NEG common.
# Generic switch + 100 mOhm lumped cell/source resistance. NOT an SOA model.
with (root/'recontact.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow('next_V bias_V gap_ms threshold_V residual_BAT_V peak_abs_A final_abs_A'.split())
    for v,bias,gap,vt in itertools.product([-4.2,3.0,4.2],[0,4.2],[.1,10,100],[.55,1.1]):
        deck=f"""E05 interruption stress
Va a 0 4.2
Vb b 0 {v}
Vone one 0 pwl(0 1 1m 1 1.001m 0)
Vtwo two 0 pwl(0 0 {1+gap}m 0 {1.001+gap}m 1)
Cpre pre 0 1n
.options method=gear
Sa a cell one 0 CONTACT
Sb b cell two 0 CONTACT
.model CONTACT SW(ron=.01 roff=1e10 vt=.5 vh=.01)
Crg rg 0 1n
Csys bat 0 10u
Rf cell pre 0.1
M9 pre rg bat bat PM w=1u l=1u
M10 rg pre 0 0 NM w=1u l=1u
R102 rg bat 47k
Vbus sys 0 {bias}
Rbus sys bat {10 if bias else 1e9}
Rload bat 0 1k
.model NM NMOS(level=1 vto={vt} kp=5 is=1e-12)
.model PM PMOS(level=1 vto=-{vt} kp=5 is=1e-12)
.end"""
        run(f'tran 2u {3+gap}m',deck=deck)
        t=vec('time');assert t[-1]>=(2.999+gap)*1e-3
        i=abs(vec('vb#branch'));w.writerow([v,bias,gap,vt,vec('bat')[t<=(1+gap)*1e-3][-1],max(i),i[-1]])
