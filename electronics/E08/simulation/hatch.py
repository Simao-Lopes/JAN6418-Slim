"""E07: isolated high side. F1 assumed conducting. U14, U7, low side and audio not modeled."""
from engine import root,run,vec
import itertools,csv,numpy as np
parts={a['Ref']:a for a in csv.DictReader((root.parent/'circuit.csv').open())}
for ref,desc in {'Q9':'AO3401A RG SRC PRE','Q10':'AO3400A PRE NEG SINK','Q11':'AO3401A RG SRC BAT','C101':'10n RG SRC','R102':'47k RG SRC','R103':'10k RG DRIVE','R104':'100k PRE NEG','SW2':'A DRIVE LINK','SW3':'B LINK SINK','R22':'2k SET GND','R24':'68k TMR GND'}.items():
    row=parts[ref];val,*nets=desc.split();assert row['Value']==({'A':'Lid A NO','B':'Lid B NO'}.get(val,val)) and [p.split(':')[1] for p in row['Pin:net'].split()]==nets,ref
with (root/'capacity.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow('mAh ideal_CC_h_typ ideal_CC_h_slow timer_min_minus_slow_h C_rate_max'.split())
    for mah in [1500,2000,2500,2600,3000,3500,4000]:
        slow=mah/1000/(797/2020);w.writerow([mah,mah/445,slow,10*68*.99*36/3600-slow,975/1980*1000/mah])
rows=[]
for v,bias,vt,stuck,rs in itertools.product([-4.2,3,4.2],[0,4.2],[.55,1.1],[0,1,2],[.05,.1,.25]):
    deck=f'''Two opposed source-common P-FETs. Lid opens 10ms before contact loss.
Va a 0 4.2
Vb b 0 {v}
Vone one 0 pwl(0 1 11m 1 11.001m 0)
Vtwo two 0 pwl(0 0 12m 0 12.001m 1)
Vlid lid 0 pwl(0 1 1m 1 1.001m {int(stuck>=1)} 22m {int(stuck>=1)} 22.001m 1)
Cpre pre 0 1n
.options method=gear
Sa a cell one 0 CONTACT
Sb b cell two 0 CONTACT
Vlid2 lid2 0 pwl(0 1 1m 1 1.001m {int(stuck==2)} 22m {int(stuck==2)} 22.001m 1)
Slid drive joint lid 0 CONTACT
Slid2 joint sink lid2 0 CONTACT
.model CONTACT SW(ron=.01 roff=1e10 vt=.5 vh=.01)
Cgs rg common 10n
Cgd rg bat 100p
Cgd2 rg pre 100p
Csys bat 0 10u
Rf cell pre {rs}
M9 pre rg common common PM w=1u l=1u
M11 bat rg common common PM w=1u l=1u
M10 sink pre 0 0 NM w=1u l=1u
R102 rg common 47k
R103 rg drive 10k
R104 pre 0 100k
Vbus sys 0 {bias}
Rbus sys bat {10 if bias else 1e9}
Rload bat 0 1k
.model NM NMOS(level=1 vto={vt} kp=5 is=1e-12)
.model PM PMOS(level=1 vto=-{vt} kp=5 is=1e-12)
.end'''
    run('tran 2u 28m',deck=deck)
    t=vec('time');assert t[-1]>=.027999
    current=abs(vec('vb#branch'));sel=t>=.012
    charge=np.sum(.5*(current[sel][1:]+current[sel][:-1])*np.diff(t[sel]))
    rows.append([v,bias,vt,stuck,max(current[sel]),charge*1e6,max(current[t>.01201]),vec('bat')[-1],rs])
with (root/'hatch.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow('next_V bias_V vt_V stuck_closed peak_A abs_uC peak_after_10us_A final_BAT_V source_ohm'.split());w.writerows(rows)
for i in [0,1,2]:
    rev=[a for a in rows if a[0]<0 and a[3]==i];print('stuck',i,'reverse maxima',np.max(rev,axis=0))
print('forward max A',max(a[4] for a in rows if a[0]>0 and not a[3]))
for a in rows:
    if a[3]<2 and a[0]<0:assert a[6]<.0001,a
    if a[3]<2 and a[0]>0:assert abs(a[7]-a[0])<.1,a
