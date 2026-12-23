"""E03 separate power interface screen. Use same ngspice DLL as run.py. Not a charger or PCM model."""
from engine import run,vec,root
import csv,itertools,math

def data(path):
    with path.open() as f:return list(csv.DictReader(f))
nets={r['Ref']:r['Pin:net'] for r in data(root.parent/'circuit.csv')}
assert nets['BT1']=='1:CELL 2:GND' and nets['F1']=='1:CELL 2:BAT' and nets['TH1']=='1:TS 2:GND'
assert nets['U7'].startswith('1:TS 2:BAT 3:BAT ') and nets['C21']=='1:BAT 2:GND'
assert 'J4' not in nets
uv=data(root/'uv.csv');start=max(float(r['rise']) for r in uv);stop=max(float(r['fall']) for r in uv)
peak=max(float(r['system_avg_A']) for r in data(root/'power.csv'))
rows=[]
for v,r in itertools.product([3.2,3.4,3.6,3.7,3.8,4,4.2],[.05,.15,.3]):
    # Assumed cell + protection + holder + fuse + copper. F1 conducting in hypothetical fitted variant.
    deck=f'''E03 load step, battery only
Vcell oc 0 {v}
Rseries oc bat {r}
C21 bat 0 10u
Itest bat 0 pulse(0.001 {peak} 1m 10u 10u 2m 5m)
.end'''
    run('tran 2u 4m',deck=deck);t=vec('time');y=vec('bat');assert t[-1]>=.003999
    low=float(y.min());high=float(y[t<.0009].min());assert abs(low-(v-peak*r))<.001
    rows.append([v,r,peak,high,low,high-start,low-stop])
with (root/'bay.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow('OCV R_ohm load_A pre_V loaded_V max_start_margin_V max_hold_margin_V'.split());w.writerows(rows)
print('Port cases',len(rows),'optimistic; excludes BAT to SWRAW loss. Start, hold thresholds',start,stop)
for a in rows:
    if a[0] in (3.4,3.7,4.2) and a[1]==.15:print(a)
with (root/'thermistor.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['degC','R_beta_ohm','ideal_TS_V','nominal_window_only'])
    for c in range(-10,66):
        r=1e4*math.exp(3435*(1/(273.15+c)-1/298.15));ts=75e-6*r
        w.writerow([c,r,ts,.3<ts<2.1])
        if c in [0,25,45,50]:print(c,ts)
        if c==25:assert abs(ts-.75)<1e-6
