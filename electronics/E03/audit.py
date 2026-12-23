"""Read-only package consistency screen. No Python dependencies. Not ERC/DRC or a bench test."""
import csv
import json
from pathlib import Path
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Run without -O')


def table(path):
    with (root/path).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


circuit = table('circuit.csv')
assert len(circuit) == 161
refs = {x['Ref']: x['Value'] for x in circuit}
placed = table('checks/placement.csv')
assert len(placed) == len(refs) and {x['Ref']: x['Value'] for x in placed} == refs
xml = ET.parse(root/'checks/net.xml')
assert {c.get('ref'): c.findtext('value') for c in xml.findall('./components/comp')} == refs
seen = set()
for row in table('BOM-review.csv'):
    group = row['References'].split()
    assert len(set(group)) == len(group) == int(row['Qty'])
    for key in group:
        assert key not in seen and key in refs
        assert key.startswith('TP') or row['Value'] == refs[key]
        assert row['Footprint'] == next(x['Provisional footprint'] for x in circuit if x['Ref']==key)
        seen.add(key)
assert seen == set(refs)
for name in ['saved', 'refill']:
    report = json.loads((root/f'checks/{name}.json').read_text())
    assert report['source']=='Slim-E03.kicad_pcb'
    assert not any(report[k] for k in ['violations','unconnected_items','schematic_parity'])
erc = json.loads((root/'checks/erc.json').read_text())
assert erc['source']=='Slim-E03.kicad_sch' and not any(s['violations'] for s in erc['sheets'])
tone = [r for r in table('simulation/tone.csv') if r['ohm']=='32' and r['Hz']=='1000']
assert len(tone)==2
for t in tone:
    assert all(.95 < float(t[k]) < 1.05 for k in ('rms_L','rms_R')) and float(t['proxy_THD_pct']) < 1
ac = next(r for r in table('simulation/response.csv') if (r['ohm'],r['uF'],r['tube_scale'])==('32','1500','1'))
assert all(abs(float(ac[k]))<.5 for k in ('dB20','dB20k'))
fault = table('simulation/fault.csv')
for pol in ('6','-6'):
    sample = [x for x in fault if x['sustained_step_V']==pol]
    assert len(sample)==6 and all(float(x['load_mJ_32R'])<float(x['E01_mJ']) for x in sample)
print('PASS: stored reports, XML, BOM, placement, nominal 32 ohm screen and both large-fault comparisons.')
print('HOLD: neither fault comparison is a safety limit. No live hardware or new KiCad run in this script.')
