# /// script
# requires-python = ">=3.12"
# dependencies = ["sexpdata", "pymupdf", "pillow"]
# ///
"""Rebuild and verify documentation only. Never contacts a fabricator or changes PCB/CAM."""
from pathlib import Path
import argparse,os,shutil,subprocess,sys,xml.etree.ElementTree as ET
import pymupdf
from PIL import Image,ImageOps
HERE=Path(__file__).parent
p=argparse.ArgumentParser();p.add_argument('--kicad',default=shutil.which('kicad-cli'));p.add_argument('--kicad-config');a=p.parse_args()
if not a.kicad:
 candidates=list(Path('C:/Program Files/KiCad').glob('*/bin/kicad-cli.exe'))
 if candidates:a.kicad=str(sorted(candidates)[-1])
if not a.kicad:p.error('KiCad CLI not found: pass --kicad /path/to/kicad-cli')
env=dict(os.environ)
if a.kicad_config:env['KICAD_CONFIG_HOME']=a.kicad_config
# Portable KiCad can resolve its own bundled symbols/footprints without global edits.
share=Path(a.kicad).resolve().parent.parent/'share/kicad'
if share.exists():
 env['KICAD10_SYMBOL_DIR']=str(share/'symbols');env['KICAD10_FOOTPRINT_DIR']=str(share/'footprints')
subprocess.run([sys.executable,str(HERE/'build.py')],check=True)
sch=HERE/'Slim-readable.kicad_sch'
for args in [
 ['sch','export','netlist','--format','kicadxml','-o',str(HERE/'readable.net.xml'),str(sch)],
 ['sch','erc','--format','json','--severity-all','--exit-code-violations','-o',str(HERE/'erc.json'),str(sch)],
 ['sch','export','pdf','--drawing-sheet',str(HERE/'readable.kicad_wks'),'-o',str(HERE/'Slim-readable.pdf'),str(sch)]]:
 subprocess.run([a.kicad,*args],env=env,check=True)
# Remove machine-specific source/library paths from the published report, not any electrical data.
t=ET.parse(HERE/'readable.net.xml');t.find('./design/source').text='Slim-readable.kicad_sch'
for el in t.findall('.//libraries/library/uri'):el.text='${KIPRJMOD}/READ.kicad_sym'
t.write(HERE/'readable.net.xml',encoding='utf-8',xml_declaration=True)
subprocess.run([sys.executable,str(HERE/'verify.py')],check=True)
doc=pymupdf.open(HERE/'Slim-readable.pdf');assert len(doc)==9
images=[]
for i,page in enumerate(doc):
 pix=page.get_pixmap(matrix=pymupdf.Matrix(1.7,1.7));im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
 im.save(HERE/f'page-{i+1:02d}.png')
 if i==4:im.save(HERE.parent/'images/left-audio.png')
 im.thumbnail((500,355));images.append(im)
contact=Image.new('RGB',(1500,1065),'#f4f3ed')
for i,im in enumerate(images):contact.paste(im,((i%3)*500,(i//3)*355))
contact.save(HERE.parent/'images/schematic-pages.png')
print('PASS: 9 PDF pages and previews rendered, ERC clean under project rules, electrical equivalence verified.')
