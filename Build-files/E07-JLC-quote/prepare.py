"""Pricing inputs only. Python 3; run without -O. Never submits a job."""
from pathlib import Path
import csv, collections, zipfile
out=Path(__file__).resolve().parent
src=out.parents[1]/'electronics/E07'
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def save(name,header,rows):
    with (out/name).open('w',encoding='ascii',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(header);w.writerows(rows)
def indexed(file):
    rows=read(src/file);d={x['Ref']:x for x in rows};assert len(d)==len(rows);return d
pos=indexed('checks/positions.csv');pl=indexed('checks/placement.csv');ci=indexed('circuit.csv')
assert set(ci)==set(pl) and len(ci)==176
codes=dict(zip('BQ24074RGTR SRN6045TA-3R3Y 1N4148W AO3401A SN74HCS74PWR AO3400A'.split(),'C54313 C3221229 C84367 C15127 C2866652 C20917'.split()))
# Numbered surface pads on E07, duplicate thermal-pad numbers counted once.
pins={'SOT-23':3,'TSSOP-14':14,'SOT-23-6':6,'SOIC-8':8,'VQFN-16-1EP':17,'SOT-23-5':5,'TSSOP-8':8,'DSE6':6,'USB':16}
codes.update({'PMEG2010AEJ':'C552818','TPS61085PWR':'C13505','TLV75518PDBVR':'C2877863','TPS3808EG01DBVR':'C33144197'})
catalog={}
for entry in read(out/'Catalog.csv'):
    for designator in entry['References'].split(','):
        assert designator not in catalog
        catalog[designator]=entry
parts={};skip=[]
for row in read(src/'BOM-review.csv'):
    refs=row['References'].split();assert len(refs)==int(row['Qty'])
    for ref in refs:
        fp=row['Footprint'];v=row['Value'];spec=row['Selection constraints'];assert (ci[ref]['Value']==v or (ref.startswith('TP') and v=='test pad')) and pl[ref]['Footprint']==fp
        if ref=='F1' or ref.startswith('TP') or not (fp.startswith(('Package_','Resistor_SMD','Capacitor_SMD','Inductor_SMD','LED_SMD','Diode_SMD')) or ref in ('U14','J3')):
            skip.append([ref,v,'DNP - leave open' if ref=='F1' else 'PCB only' if ref.startswith('TP') else 'Lid contacts - bare pads for hand wiring only' if ref in ('SW2','SW3') else 'Not SMT']);continue
        p=pos[ref];a=pl[ref];x,y,angle=[float(p[k]) for k in ('PosX','PosY','Rot')];side=p['Side'].title()
        assert p['Val']==v and p['Package']==fp.split(':')[1] and side[0]==('T' if a['Side']=='F' else 'B')
        assert abs(x-164-float(a['X_mm']))<1e-5 and abs(y+47+float(a['Y_mm']))<1e-5 and abs(angle-float(a['Angle_deg']))%360<1e-5
        assert 164<x<306 and -99<y<-47
        pkg=p['Package'].split('_')[0];mpn=row['Candidate (not order approval)'];comment=mpn
        if pkg in ['C','R']:
            pkg=p['Package'].split('_')[1];comment=v+('F ' if ref[0]=='C' else ' ohm ')+spec.split(';')[0]
        if ref=='D2':pkg='0805';comment='Low current indicator LED - color TBD'
        if ref=='J3':comment='GCT USB4105 suffix TBD'
        if ref=='L1':pkg='SRN6045TA'
        if ref in ['D1','D3','D4']:pkg=p['Package'][2:]
        assert ref not in parts
        code=codes.get(mpn,'')
        if ref=='D1':comment='PMEG2010AEJ,115'
        if pkg=='0805' and spec=='1% 125 mW min':code={'10k':'C17414','100':'C17408','1k':'C17513'}.get(v,'')
        if pkg=='0805' and spec.startswith('X7R 25 V minimum'):code={'100n':'C1711','10n':'C1710'}.get(v,'')
        if pkg in ('0805','1206') and ref[0] in 'RC':comment=comment.split(' min')[0]+'; '+spec.split(';',1)[1].strip() if ';' in spec else comment
        if ref in catalog:
            entry=catalog.pop(ref)
            assert not code and entry['Requirement']==comment and entry['Package']==pkg,ref
            code=entry['Code']
            if ref=='D2':comment='APTD2012LCGCK green LED'
        assert ref=='J3' or (code.startswith('C') and code[1:].isdigit()),ref
        parts[ref]=((comment,pkg,code),[ref,f'{x:.6f}',f'{y:.6f}',side,f'{angle%360:.3f}'],pins.get(pkg,2),spec)
assert not catalog
assert set(parts).isdisjoint(x[0] for x in skip) and len(parts)+len(skip)==len(pl)
save('Excluded.csv',['Reference','Value','Reason'],skip+[['J3','USB4105','Mixed mount; only included in plus-USB']])
save('Review.csv',['Reference','Comment','Package','Part page','Restrictions'],[[r,k[0],k[1],'https://jlcpcb.com/partdetail/'+k[2] if k[2] else '',s] for r,(k,p,n,s) in parts.items()])
fees=[]
for tag in ['both','top','plus-USB']:
    groups=collections.defaultdict(list);cpl=[];joints=0
    for r,(key,p,n,spec) in parts.items():
        if (tag!='plus-USB' and r=='J3') or (tag=='top' and p[3]!='Top'):continue
        groups[key].append(r);cpl.append(p);joints+=n
    save(tag+'-BOM.csv',['Comment','Designator','Footprint','LCSC Part #'],[[c,','.join(rs),f,id] for (c,f,id),rs in groups.items()])
    save(tag+'-CPL.csv',['Designator','Mid X','Mid Y','Layer','Rotation'],cpl)
    refs=[r for row in read(out/(tag+'-BOM.csv')) for r in row['Designator'].split(',')];loc=[row['Designator'] for row in read(out/(tag+'-CPL.csv'))];assert sorted(refs)==sorted(loc) and len(loc)==len(set(loc)) and 'F1' not in loc
    top=sum(p[3]=='Top' for p in cpl);print(tag,top,len(cpl)-top,len(groups),joints,sum(bool(k[2]) for k in groups))
    for qty in [2,5]:
        single=tag=='top';setup,stencil=(25.56,8.21) if single else (51.12,16.42);loading=len(groups)*1.53;fixture=16.42;xr=qty*(1 if single else 2)*1.64;smt=qty*joints*.0016
        fees.append([tag,qty,top,len(cpl)-top,len(groups),joints,*[f'{x:.2f}' for x in (setup,stencil,loading,fixture,xr,smt,setup+stencil+loading+fixture+xr+smt)]])
save('Budget.csv',['Scope','Boards','Top','Bottom','Lines','SMT pads per board','Setup','Stencil','Loading','Fixture','Xray','SMT','Illustrative service USD only'],fees)
for row in fees:print(row)