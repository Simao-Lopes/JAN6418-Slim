"""E07: isolated high side. F1 assumed conducting. U14, U7, low side and audio not modeled."""
from engine import root,run,vec
import itertools,csv,numpy as np
parts={a['Ref']:a for a in csv.DictReader((root.parent/'circuit.csv').open())}
for ref,desc in {'Q9':'AO3401A RG SRC PRE','Q10':'AO3400A PRE NEG SINK','Q11':'AO3401A RG SRC BAT','C101':'10n RG SRC','R102':'47k RG SRC','R103':'10k RG DRIVE','R104':'100k PRE NEG','SW2':'A DRIVE LINK','SW3':'B LINK SINK','R22':'2k SET GND','R24':'68k TMR GND'}.items():
    row=parts[ref];val,*nets=desc.split();assert row['Value']==({'A':'Lid A NO','B':'Lid B NO'}.get(val,val)) and [p.split(':')[1] for p in row['Pin:net'].split()]==nets,ref
# Secondary-fuse screen, not a fuse-clearing macromodel. Charge retained on BAT.
assert parts['F1']['Pin:net']=='1:CELL 2:PRE'
rows=[]
for v,vt,lead,rs in itertools.product([-4.2,3,4.2],[.55,1.1],[0,.05,.25,1,3,10],[.02,.1,.25]):
    bias=4.2
    opening=11-lead
    deck=f'''Two opposed source-common P-FETs. Variable lid advance. Zero represents stuck contacts.
Va a 0 4.2
Vb b 0 {v}
Vone one 0 pwl(0 1 11m 1 11.001m 0)
Vtwo two 0 pwl(0 0 12m 0 12.001m 1)
Vlid lid 0 pwl(0 1 {opening}m 1 {opening+.001}m {int(not lead)} 22m {int(not lead)} 22.001m 1)
Cpre pre 0 1n
.options method=gear
Sa a cell one 0 CONTACT
Sb b cell two 0 CONTACT
Vlid2 lid2 0 pwl(0 1 {opening}m 1 {opening+.001}m {int(not lead)} 22m {int(not lead)} 22.001m 1)
Slid drive joint lid 0 CONTACT
Slid2 joint sink lid2 0 CONTACT
.model CONTACT SW(ron=.01 roff=1e10 vt=.5 vh=.01)
Cgs rg common 10n
Cgd rg bat 100p
Cgd2 rg pre 100p
Csys bat 0 10u
Rsource cell fused {rs}
Rf fused pre .03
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
    integral=np.sum(.5*(current[sel][1:]**2+current[sel][:-1]**2)*np.diff(t[sel]))
    rows.append([v,vt,lead,rs,max(current[sel]),max(current[t>.01201]),charge*1e6,integral,integral/.23])
with (root/'fuse_screen.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow('next_V vt_V advance_ms cell_ohm peak_A after10us_A abs_uC I2t_A2s ratio_to_typ_melt'.split());w.writerows(rows)
for lead in sorted(set(a[2] for a in rows)):
    print(lead,np.max([a[4:] for a in rows if a[2]==lead and a[0]<0],axis=0))
