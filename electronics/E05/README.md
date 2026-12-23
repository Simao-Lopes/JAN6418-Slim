# E05 | Single bare-cell interface and screw mounts

**Engineering sample only. F1 DNP. No fabrication, battery, USB power or headphone clearance.** AI-assisted correction of Simão Lopes’s V3 via [E04](../E04/). The new PCB assumes **no protection in the cell**. No separate board. The design target is one identified rechargeable 4.2 V Li-ion cell, not arbitrary 18650 chemistry or salvaged cells.

[KiCad](Slim-E05.kicad_pro) · [PCB](Slim-E05.kicad_pcb) · [Schematic](checks/schematic.pdf) · [BOM](BOM-review.csv) · [Pin map](circuit.csv) · [Routes](checks/routing.csv) · [P07](../../mechanical/P07/) · [CAM](../../Build-files/)

![Front](checks/front.png)
![Rear](checks/rear.png)

## Change record

* BT1 remains [Keystone 1043](https://www.keyelco.com/product.cfm/product_id/919). [Drawing](https://www.keyelco.com/product-pdf.cfm?p=919). The previous drill template is a **provisional** family pattern, not a confirmed match. Confirm 72.22 mm terminal pitch, polarity, locating peg, retention fit and actual flat-top spring travel with the empty holder on the P07 gauge before committing to PCB manufacture. The 65.5 × Ø18.5 dummy is a clearance trial only.
* BT1 positive → F1 → PRE → Q9 → BAT → U7. F1 stays **open** until interrupt capacity, trace fault energy, normal pulse survival and exact cell ratings are independently established. Never bridge. The 2 A text is provisional. No fuse protects the exposed contacts or upstream copper. Insulate the cell from fasteners and enclosure hardware.
* Only Q10 and R102 changed in circuit.csv versus E04. Rerouted, keeping mounts and outline. Corrected U4 and U12 datasheet links. Q9 stays P-channel. Q10 now AO3400A (gate PRE, source NEG, drain RG). R102 from RG to BAT at 47 kΩ replaces 470 kΩ to NEG. This pulls Q9 off when Q10 is off. Positive PRE drives Q10 without having to exceed BAT. Bias cost about 89 µA at 4.2 V. Q9 can sustain PRE after contact loss.
* [1043 Rev J](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7159/1043.PDF) supports pitch and polarity but shows 15.74 mm between peg rows versus 16 mm here. Small locator x +35.8 versus +36.11 if centered on terminal leaves about 0.10 mm nominal radial margin on that axis. Manufacturer drawing is now Rev K. Check the actual lot before freezing drills.
* BT1 negative is **NEG, not GND**. Q7 and Q8 [AO3400A](https://www.aosmd.com/res/data_sheets/AO3400A.pdf) share drains DD. U14 BQ29728DSET controls discharge/charge independently. R100/C100 filter BS, R101 senses system return via VM. [TI SLUSBU9I §4, §5, Fig 9-1, DSE0006A](https://www.ti.com/lit/ds/symlink/bq2970.pdf). VSS to NEG only. No grounded meter or case connection across the pair. The new PMOS sits inside the voltage measurement path: its drop affects trips. Validate no bypass, initialization and recovery in hardware. No vendor co-simulation of the protector.
* Four Ø2.4 mm routed circles at (18,3), (22,49), (58,49), (132,27) mm from upper left. These match the P07 floor bosses. Three ribs under the bay; one shifted after a detected collision with Q8. Mounting uses insulating hardware, not chassis grounding.

## Test report · power section remains unrated

[Trip screen](simulation/trips.csv) · [Polarity](simulation/polarity.csv) · [Model](simulation/cell_guard.py) · [Sag](simulation/bay.csv) · [TS](simulation/thermistor.csv)

* First-event calculation, not measured interruption: nominal 4.280 V/1.25 s OV, 2.8 V/144 ms UV, −100/+150 mV charge/discharge overcurrent for 8 ms, 500 mV short for 250 µs. Swept 40–150 mΩ for Q7/Q8 together. Actual current limits vary with gate drive, temperature, trace resistance, IC tolerances and delay. Prove coordination, including deeply depleted cell refusal, before use.
* **First connection:** 60 generic ngspice cases, DC and 1 µs / 1 ms ramps, two thresholds, zero or 4.2 V bias. Reverse below 10 µA; correct polarity settled within 100 mV including the previous 3 V latch-off case. Fast positive inrush reached 23.32 A in this simplified 0.1 Ω / 10 µF fixture.
* **Residual charge: isolation not demonstrated.** [36 interruption runs](simulation/recontact.csv) after 4.2 V operation, gaps of 0.1/10/100 ms. With maintained bias and 100 ms open, a reversed second contact gave a modeled 31.84 A peak at 0.55 V threshold. This deliberately extreme reversal is not ordinary contact bounce. Magnitude depends on ideal switch edges, body diodes and capacitance. Initial solver stalled; retest used Gear and 1 nF PRE capacitance. No charger, U14 state, wiring inductance or real fuse model. No safe wait time established. Require mechanically prevented reverse contact or independent isolation verified off before contact, then test with a protected source emulator. Never reverse a real cell.
* Port sweep assumes conducting fuse and 0.15/0.25/0.40 Ω total series paths, not measured values. At 3.7 V open circuit and 0.25 Ω, 845 mA stress gave 3.489 V. Upper startup corner 3.719 V means some cells may not restart. Actual BAT-to-SWRAW loss is omitted. No runtime guarantee.
* Retained [103AT-2](https://www.semitec-global.com/uploads/2022/01/P12-13-AT-Thermistor.pdf) and U7 TS. At 45 °C approximate 0.364 V still permits charging nominally. A cell limited to 45 °C needs a tighter independent inhibit. Require actual cell datasheet, temperature limits, insulated captive coupling, lag, detached-sensor and discharge thermal tests. No cell qualification or physical measurements yet.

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

KiCad 10.0.8: 170 symbols, 466 XML pins, 154 vias. [ERC](checks/erc.json), [saved DRC](checks/saved.json) and [refill DRC](checks/refill.json): zero reported violations, opens or parity errors under existing rules; ignored categories listed in JSON, not proof of fit or simulation model validity. [Top](checks/top.png) · [Bottom](checks/bottom.png) · [In1](checks/ground.png) · [In2](checks/inner.png) · [Front map](checks/assembly-F.png) · [Rear map](checks/assembly-B.png). BOM and position file are review aids, not PCBA instructions.

[Interlock](simulation/sequence.csv) and [fault energy](simulation/fault.csv) rerun. The 6 ms relay plus assumed 20 µs detector takes 6.773 mJ into 32 Ω at a sustained 6 V fault; [abrupt collapse](simulation/startup.csv) up to 5.739 mJ. Not safe limits. Retain [E02 cautions](../E02/) on U10/U13 negative inputs, GATE backfeed, RV1 and shared failure paths. Qualified independent lithium, thermal and protection review required. Before any live cell or headphones: verify unpowered pin mapping, fit and insulation; require current-limited simulator testing of UV, hot/cold and open/short TS, USB removal, reverse contact, contact loss and latch reset. Scope both 32 Ω dummy outputs through power cycles and fault release, compare with independently justified pulse limits. Reject sustained DC, chatter or excessive temperatures. No physical tests performed.

## Reproduction

From this directory, KiCad CLI, Python with NumPy/Matplotlib, ngspice 46 shared library, unmodified [OPA168x TI SBOM950](https://www.ti.com/lit/zip/SBOM950) as hash-checked by run.py. Not redistributed. The adapter handles PSpice syntax; 27 °C. Local fontconfig and spinit warnings occurred. Do not disable Python assertions.

```sh
kicad-cli sch erc --severity-all --exit-code-violations --format json -o erc.json Slim-E05.kicad_sch
kicad-cli sch export netlist --format kicadxml -o fresh.xml Slim-E05.kicad_sch
kicad-cli pcb drc --schematic-parity --severity-all --exit-code-violations --format json -o saved.json Slim-E05.kicad_pcb
kicad-cli pcb drc --schematic-parity --refill-zones --severity-all --exit-code-violations --format json -o refill.json Slim-E05.kicad_pcb
python -B simulation/run.py /path/to/ngspice.dll /path/to/OPA168x.LIB
python -B check.py fresh.xml
python -B simulation/interlock.py
python -B simulation/bay.py /path/to/ngspice.dll
python -B simulation/cell_guard.py /path/to/ngspice.dll
python audit.py
```

[TI SN74HCS74 §5](https://www.ti.com/lit/ds/symlink/sn74hcs74.pdf) · [TI TPS3808E Table 5-1](https://www.ti.com/lit/ds/symlink/tps3808e.pdf) · [TI TLV1704 PW pin table](https://www.ti.com/lit/ds/symlink/tlv1704.pdf) · [AO3401A p.1](https://www.aosmd.com/sites/default/files/res/datasheets/AO3401A.pdf) · [Omron G6K](https://omronfs.omron.com/en_US/ecb/products/pdf/en-g6k.pdf) · [CK6418](https://frank.pocnet.net/sheets/084/c/CK6418.pdf) · [KiCad library license](https://www.kicad.org/libraries/license/). See [E01](../E01/) for retained circuit references, not its board files.
