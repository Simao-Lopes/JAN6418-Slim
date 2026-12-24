"""E07: isolated high side. F1 assumed conducting. U14, U7, low side and audio not modeled."""
from engine import root,run,vec
import itertools,csv,numpy as np
parts={a['Ref']:a for a in csv.DictReader((root.parent/'circuit.csv').open())}
for ref,desc in {'Q9':'AO3401A RG SRC PRE','Q10':'AO3400A PRE NEG SINK','Q11':'AO3401A RG SRC BAT','C101':'10n RG SRC','R102':'47k RG SRC','R103':'10k RG DRIVE','R104':'100k PRE NEG','SW2':'A DRIVE LINK','SW3':'B LINK SINK','R22':'2k SET GND','R24':'68k TMR GND'}.items():
    row=parts[ref];val,*nets=desc.split();assert row['Value']==({'A':'Lid A NO','B':'Lid B NO'}.get(val,val)) and [p.split(':')[1] for p in row['Pin:net'].split()]==nets,ref
# Secondary-fuse screen, not a fuse-clearing macromodel. Charge retained on BAT.
assert parts['F1']['Pin:net']=='1:CELL 2:PRE'
baseline=list(csv.DictReader((root/'fuse_screen.csv').open()))
rows=[]
for pilot,gap,bias,vt,rs in itertools.product([0,.05,1,3],[.01,.1,1],[0,4.2],[.55,1.1],[.02,.25]):
    v=-4.2;lead=0;join=11+gap
    opening=11-lead
    deck=f'''Two opposed source-common P-FETs. Zero reed advance means both reeds stuck. Moving pilot independent.
Va a 0 4.2
Vb b 0 {v}
Vone one 0 pwl(0 1 11m 1 11.001m 0)
Vtwo two 0 pwl(0 0 {join}m 0 {join+.001}m 1)
Vlid lid 0 pwl(0 1 {opening}m 1 {opening+.001}m {int(not lead)} 22m {int(not lead)} 22.001m 1)
Cpre pre 0 1n
.options method=gear
Sa a cell one 0 CONTACT
Sb b cell two 0 CONTACT
Vlid2 lid2 0 pwl(0 1 {opening}m 1 {opening+.001}m {int(not lead)} 22m {int(not lead)} 22.001m 1)
Vpilot pilot 0 pwl(0 1 {11-pilot}m 1 {11.001-pilot}m {int(not pilot)} 22m {int(not pilot)} 22.001m 1)
Sp1 drive strip pilot 0 PILOTSW
Sp2 strip wire pilot 0 PILOTSW
.model PILOTSW SW(ron=.02 roff=1e10 vt=.5 vh=.01)
Slid wire joint lid 0 CONTACT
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
    current=abs(vec('vb#branch'));sel=t>=join/1000
    charge=np.sum(.5*(current[sel][1:]+current[sel][:-1])*np.diff(t[sel]))
    integral=np.sum(.5*(current[sel][1:]**2+current[sel][:-1]**2)*np.diff(t[sel]))
    final=vec('bat')[-1];gate=vec('common')[-1]-vec('rg')[-1]
    assert abs(gate)<.1,gate
    rows.append([pilot,gap,bias,vt,rs,max(current[sel]),max(current[t>(join+.01)/1000]),integral,gate])
assert len(rows)==96
assert max(a[6] for a in rows if a[0]>=1)<50e-6
assert max(a[5] for a in rows if a[0]==0)>20 # failed control remains visible
with (root/'timing.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow('pilot_ms gap_ms bias_V vt_V cell_ohm peak_A after10us_A I2t_A2s final_Vsg'.split());w.writerows(rows)
for advance in sorted(set(a[0] for a in rows)):
    for pause in sorted(set(a[1] for a in rows)):
        print(advance,pause,np.max([a[5:] for a in rows if a[:2]==[advance,pause]],axis=0))
