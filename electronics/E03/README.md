# E03 · JAN6418 Slim | One board, replaceable cell

**Engineering review · F1 OPEN · no power, charging, listening or fabrication release.** AI-assisted correction of Simão Lopes’s V3 via [E02](../E02/), preserved separately. The holder is part of the PCB, not a removable tray. Intended swap: power off, USB out, slide hatch toward USB and remove only the cell. No live swap.

[Project](Slim-E03.kicad_pro) · [Schematic PDF](checks/schematic.pdf) · [Layout](Slim-E03.kicad_pcb) · [BOM](BOM-review.csv) · [Pin map](circuit.csv) · [Placement](checks/placement.csv) · [Case](../../mechanical/P05/) · [CAM notes](../../Build-files/)

![Component side](checks/front.png)
![Rear, mirrored](checks/rear.png)

## What changed and what to check

| Problem | E03 correction | Evidence / remaining limit |
|---|---|---|
| E02 needs a wired pack, P04 has inert clips | Replace J4 with BT1 on a rectangular 142 × 52 mm PCB. BT1.1 positive toward USB → CELL → F1 → BAT → U7.2/.3; BT1.2 ground. | [Route audit](checks/routing.csv): CELL 5.28 mm × 0.8 mm, no via; BAT 33.081 mm minimum width 0.35 mm, one via. Check joint load and fit with [P05](../../mechanical/P05/). |
| Reversed or unsuitable cell | Polarized [Keystone 1043P](https://www.keyelco.com/product.cfm/product_id/13958), not 1043. Requires a compatible longer protected button-top 1S Li-ion cell, 4.2 V termination. | Mechanical polarization only. No onboard cell PCM or electronic reverse blocker. Verify the cell's own overcharge, discharge, short and current protection, and demonstrate **no reverse contact** with an inert instrumented dummy. Unknown storage cells not qualified. |
| Outdated family drawing | [Specific 1043P Rev D, p.1](https://www.tme.eu/Document/7870608ea036542555b33f4223c6d239/1043P.pdf) ECN17-005 supersedes catalog pitch. Used 72.22 mm, Ø1.32 plated, two Ø3.55 and one Ø2.39 nonplated. | PDF download blocked locally; extracted dimensional text and [family pattern](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/9029/Lithium-Ion-Battery_Holders.pdf) differ. Confirm actual terminal pitch, single locator offset, diagonal snap pegs and **positive end** against current drawing and sample. Do not bend pins or force fit. |
| Fault current | Backside F1 1206 series fuse provision. **DNP**; 2 A is a study value only. | No battery operation as supplied. Never bridge. Require exact DC interrupt rating versus prospective short current, ambient derating, inrush and clearing tests. F1 cannot protect the cell-side trace or substitute for a PCM. USB can still power SYS. |
| J4 temperature lead removed | TH1 [Semitec 103AT-2 Fig. 2](https://www.semitec-global.com/uploads/2022/01/P12-13-AT-Thermistor.pdf) 10 kΩ, 2.54 mm pitch to U7.1 TS and GND. No fixed bypass. | Not a validated thermal installation. Design and test captive insulated thermal contact to cell, not board air. Detached but electrically connected sensor can falsely permit charging. |

## Battery tests · conditional, not a powered prototype

[ngspice 46 port step](simulation/bay.py) · [21 cases](simulation/bay.csv) · [TS calculation](simulation/thermistor.csv) · [Supervisor corners](simulation/uv.csv)

F1 assumed conducting **only in the model**. 3.2–4.2 V, lumped 50/150/300 mΩ assumptions for source, contacts, protection, fuse and copper, nominal C21 10 µF, 1 mA to 845 mA stress step from the power budget. No closed-loop converter, charger or contact-bounce simulation. Compared BAT to SWRAW limits ignoring intervening loss, so margins are optimistic. At 150 mΩ, 4.2 V falls to 4.073 V, 3.7 V to 3.573 V. Worst modeled start threshold 3.719 V means some partly charged cells may not restart. At 3.4 V the loaded 3.273 V is below the high falling corner 3.340 V. Verify at SYS and SWRAW on a battery simulator before revising U11; do not lower cutoff to disguise voltage loss.

[TI BQ24074 Rev N §10.2.2.3](https://www.ti.com/lit/ds/symlink/bq24074.pdf): nominal 75 µA gives 0.750 V at 25 °C. Beta approximation gives 0.364 V at 45 °C, still inside nominal 0.3–2.1 V window. **Not sufficient for a cell restricted to 45 °C.** Require verified charge limits with tolerances, thermal lag and sensor faults, or independent tighter charge inhibition. No battery selected by diameter alone.

## Audio · B for nominal simulation only, complete product unrated

![Simulated response and tone](simulation/response.png)

|Per channel|1 kHz RMS|H2–H10 proxy|
|---|---:|---:|
|32 Ω|0.99846 V / 31.15 mW|0.890%|
|80 Ω|0.99848 V|0.859%|
|300 Ω|0.99849 V|0.844%|
|16 Ω stress only|about 0.50 V|0.463%|

E01 criteria retained: 32 Ω, 1 V RMS ±5%, proxy distortion below 1%, 20 Hz and 20 kHz within 0.5 dB of 1 kHz. Small signal −0.367/−0.010 dB at nominal 1500 µF. Full-volume tone uses 1200 µF, two 100 mΩ contacts per channel, two 1315 Ω coil loads, both detectors, 100 Ω sources and 1 nF cable. Total simulated RAW peak 110.37 mA at 20 Hz. Feedback reduced the modeled 1 kHz harmonics from 1.908% to 0.890% at similar output. Cost of protection vs E01: approximately 9.13 mA more average RAW current at 1 kHz and slightly higher distortion. The valve law is approximate. The 8.68 µV RMS noise estimate excludes valve noise, ringing, layout and switching pickup. Not measured THD+N.

[Tone](simulation/tone.csv) · [Response](simulation/response.csv) · [Feedback](simulation/feedback.csv) · [Bias](simulation/bias.csv) · [Sharing](simulation/sharing.csv) · [Noise](simulation/quality.csv) · [Cable](simulation/cables.csv) · [Loop crossings](simulation/loop.csv) · [Supply calculation](simulation/power.csv)

Ideal rails in audio SPICE; the control, charger and boost are not co-simulated semiconductor models. Estimated switch peak up to 1.4134 A with L1 at −30%, 75% assumed efficiency and 900 kHz. The [BQ24074 Rev N, Fig 7-2 and Table 7-2](https://www.ti.com/lit/ds/symlink/bq24074.pdf) pin 5 low / pin 6 high selects USB500, **not** R23-programmed input current. R22 sets nominal charge near 445 mA before regulation and load sharing. Only an appropriate dedicated 5 V supply is intended. Not USB data, PD or a USB compliance claim.

## Verification and release gates

KiCad 10.0.8: 161 symbols, 440 XML pins, 148 vias. [ERC](checks/erc.json), [saved DRC](checks/saved.json) and [refill DRC](checks/refill.json): zero reported violations, opens or parity errors under existing rules; ignored categories listed in JSON, not proof of fit or simulation model validity. [Top](checks/top.png) · [Bottom](checks/bottom.png) · [In1](checks/ground.png) · [In2](checks/inner.png) · [Front map](checks/assembly-F.png) · [Rear map](checks/assembly-B.png). BOM and position file are review aids, not PCBA instructions.

[Interlock](simulation/sequence.csv) and [fault energy](simulation/fault.csv) rerun. The 6 ms relay plus assumed 20 µs detector takes 6.773 mJ into 32 Ω at a sustained 6 V fault; [abrupt collapse](simulation/startup.csv) up to 5.739 mJ. Not safe limits. Retain [E02 cautions](../E02/) on U10/U13 negative inputs, GATE backfeed, RV1 and shared failure paths. Qualified independent lithium, thermal and protection review required. Before any live cell or headphones: verify unpowered pin mapping, fit and insulation; require current-limited simulator testing of UV, hot/cold and open/short TS, USB removal, reverse contact, contact loss and latch reset. Scope both 32 Ω dummy outputs through power cycles and fault release, compare with independently justified pulse limits. Reject sustained DC, chatter or excessive temperatures. No physical tests performed.

## Reproduction

From this directory, KiCad CLI, Python with NumPy/Matplotlib, ngspice 46 shared library, unmodified [OPA168x TI SBOM950](https://www.ti.com/lit/zip/SBOM950) as hash-checked by run.py. Not redistributed. The adapter handles PSpice syntax; 27 °C. Local fontconfig and spinit warnings occurred. Do not disable Python assertions.

```sh
kicad-cli sch erc --severity-all --exit-code-violations --format json -o erc.json Slim-E03.kicad_sch
kicad-cli sch export netlist --format kicadxml -o fresh.xml Slim-E03.kicad_sch
kicad-cli pcb drc --schematic-parity --severity-all --exit-code-violations --format json -o saved.json Slim-E03.kicad_pcb
kicad-cli pcb drc --schematic-parity --refill-zones --severity-all --exit-code-violations --format json -o refill.json Slim-E03.kicad_pcb
python -B simulation/run.py /path/to/ngspice.dll /path/to/OPA168x.LIB
python -B check.py fresh.xml
python -B simulation/interlock.py
python -B simulation/bay.py /path/to/ngspice.dll
python audit.py
```

[TI SN74HCS74 §5](https://www.ti.com/lit/ds/symlink/sn74hcs74.pdf) · [TI TPS3808E Table 5-1](https://www.ti.com/lit/ds/symlink/tps3808e.pdf) · [TI TLV1704 PW pin table](https://www.ti.com/lit/ds/symlink/tlv1704.pdf) · [AO3401A p.1](https://www.aosmd.com/sites/default/files/res/datasheets/AO3401A.pdf) · [Omron G6K](https://omronfs.omron.com/en_US/ecb/products/pdf/en-g6k.pdf) · [CK6418](https://frank.pocnet.net/sheets/084/c/CK6418.pdf) · [KiCad library license](https://www.kicad.org/libraries/license/). See [E01](../E01/) for retained circuit references, not its board files.