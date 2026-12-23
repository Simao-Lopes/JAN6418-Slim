# E02 · JAN 6418 Slim | Power and fault-control revision

**HOLD · no fabrication, charging, power or listening clearance.** AI-assisted corrective derivative of Simão Lopes’s [V3 via E01](../E01/). E01 and P02 remain intact. This is a separate engineering candidate, not an upgrade kit for populated boards.

[Build record](../../BUILD.md) · [KiCad project](Slim-E02.kicad_pro) · [Schematic PDF](checks/schematic.pdf) · [PCB](Slim-E02.kicad_pcb) · [Pin register](circuit.csv) · [BOM](BOM-review.csv) · [Portugal sourcing](SOURCING.md) · [P03](../../mechanical/P03/)

![Front silk and openings](checks/front.png)
![Rear service side viewed from below](checks/rear.png)

## What changed and why

|E01 issue|E02 change|Verification and limit|
|---|---|---|
|Muting did not stop amplifier discharge|U11 supervises SWRAW. R80/81 set threshold; R82 feeds GOOD back. Q3 pulls Q2 gate down to power VIN from SYS. R84 turns Q2 off when inhibited.|[256 corners](simulation/uv.csv). Nominal 3.639 V rising, 3.269 V falling at SWRAW, not cell voltage. May refuse to start on a partly discharged pack. U7 and control current remain; not deep storage or pack protection.|
|SW1 previously carried full amplifier current|SW1 now switches only SYS to CONTROL. R89 100 Ω limits charging of C80/C81. Q2 carries the load.|44.45 mA initial screen at 4.4 V and −1% R89. Check pulse stress, brownout, inrush and PMOS reverse paths. Never use the P03 control switch with E01.|
|Repeated reconnection after faults|U12 first half arms on rising GATE. Q5 inverts falling GATE to clock the second half. LOCK via Q4 pulls RUN down.|[State test](simulation/sequence.csv) checks loss after arm, no restart on ordinary recovery, off/on and UV. **GOOD low also clears both halves**: a supply interruption, including UV, can rearm. This is not a permanent manual-reset interlock. Confirm edge order, gate levels and ramps with real devices.|
|Slow DC averaging delayed large trips|U13 adds a parallel, unfiltered window. R93–98 give VIN/2 + output/6, R90–92 give VIN/2 ± 0.109375 VIN. Either polarity can sink PERMIT. U10 remains for smaller faults.|Nominal peak trip ±0.65625 VIN. With ±0.1% and assumed ±5 mV offset, smallest modeled magnitude at 3.15 V was 2.017 V, above 1 V RMS sine peaks. Check music crest factor, EMI and nuisance latch.|
|Welded K1 NO contact could defeat mute|K1 now feeds LISO/RISO into K2 commons; K2 NO goes to J2. K2 NCs deliberately unused. Q6, D4 and R88 drive and clamp its separate coil.|Either healthy series contact interrupts a single stuck NO after release in the logic model. Shared GATE and supply are common failure points. Independent drivers do not imply independent safety systems. Extra coil increases draw.|

### Fault energy is still the limiting result

[Fault sweep](simulation/fault.csv) · [Startup and loss](simulation/startup.csv) · [20 Hz margin](simulation/bass.csv) · [Model](simulation/protection.py) · [Interlock](simulation/interlock.py)

At 4.4 V VIN a sustained ±6 V step across 32 Ω with 6 ms contact release was 11.996 mJ in E01. With a **hypothetical 20 µs detector-to-coil delay** it is 6.773 mJ in E02 (43.5% lower). This is an assumption, not a measured reaction time or guaranteed upper bound. The relay alone at 6 ms accounts for 6.75 mJ. The separate forced rail collapse still reaches 5.739 mJ; it does not depend on waiting for the DC filter. Small DC faults below both windows can persist. Do not infer hearing safety. Establish permissible pulse limits independently and compare both jack channels with resistive loads on a scope. If release is too slow, the next topology must interrupt electronically or hold the audio supply until open; another divider change cannot remove mechanical delay.

The UV screen sweeps ±2% assumed threshold, 0/100 mV low level, ±0.1% divider and ±1% loading resistors, not vendor-guaranteed limits. Rising 3.549–3.719 V; falling 3.198–3.340 V. Excludes intrinsic hysteresis, leakage, R89 drop, thermal drift, cell impedance, rail timing and chatter. Switch-off while VIN remains charged can feed logic inputs through GATE: check injection current and discharge path. Test simultaneous charge/playback, reverse connection, TS faults and low battery independently. Never perform fault tests using lithium cells.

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

Ideal rails in audio SPICE; the control, charger and boost are not co-simulated semiconductor models. Estimated switch peak up to 1.4134 A with L1 at −30%, 75% assumed efficiency and 900 kHz. The [BQ24074 Rev N, Fig 7-2 and Table 7-2](https://www.ti.com/lit/ds/symlink/bq24074.pdf) pin 5 low / pin 6 high selects USB500, **not** R23-programmed input current. R22 sets nominal charge near 445 mA before regulation and load sharing. Only an appropriate dedicated 5 V supply is intended. Not USB data, PD or a USB compliance claim. One protected 1S pack with matched NTC only after qualified review. Do not adapt loose cells.

## Layout evidence

142 × 52 mm L-outline, 28 mm tail. 159 references including test pads, 437 unique XML pins. [Placement](checks/placement.csv) local top-left +Y down; [machine export](checks/positions.csv) absolute, not approved for assembly. [Front map](checks/assembly-F.png) · [Rear map](checks/assembly-B.png) · [F.Cu](checks/top.png) · [In1 GND](checks/ground.png) · [In2](checks/inner.png) · [B.Cu](checks/bottom.png) · [Route lengths](checks/routing.csv). 148 vias including 64 ground versus 104 total on E01. LX 6.786 mm, FB 6.039 mm, both grids 9.789 mm and four local feedback runs under 9 mm, all via-free. In1 is the main reference. Inspect return paths across In2 routes, long GATE/PERMIT, CHECK pickup and the VIN tree under load. Rear is dense: use the maps, not just silk. Confirm all underside clearances, internal corner milling, U7 thermal via process, stackup and paste at the selected shop. Never fabricate E02 from E01 plots.

KiCad 10.0.8: [ERC](checks/erc.json), [saved DRC](checks/saved.json), [refilled DRC](checks/refill.json): zero reported violations, opens or parity mismatches. Read `ignored_checks`, including courtyard categories. No new exclusions. SWRAW power flag documents the path through SW1 and R89, not a supply. Visual review is distinct from automated checks. [Bare PCB ZIP and print plates](../../Build-files/) are available for prototype review. No physical tests or production approval.

## Reproduce in a disposable copy

Run `python audit.py` first for a read-only consistency check of the archive. The clean archive replay regenerated the audio deck and 14 result CSVs with identical content after line-ending normalization. Hardware gate: during power loss, capture U10/U13 inputs relative to their collapsing supply and check absolute limits and clamp current. The peak divider may see a negative voltage when VIN disappears first. No detector model here covers that failure.

From this directory, KiCad CLI, Python with NumPy/Matplotlib, ngspice 46 shared library, unmodified [OPA168x TI SBOM950](https://www.ti.com/lit/zip/SBOM950) as hash-checked by run.py. Not redistributed. The adapter handles PSpice syntax; 27 °C. Local fontconfig and spinit warnings occurred. Do not disable Python assertions.

```sh
kicad-cli sch erc --severity-all --exit-code-violations --format json -o erc.json Slim-E02.kicad_sch
kicad-cli sch export netlist --format kicadxml -o fresh.xml Slim-E02.kicad_sch
kicad-cli pcb drc --schematic-parity --severity-all --exit-code-violations --format json -o saved.json Slim-E02.kicad_pcb
kicad-cli pcb drc --schematic-parity --refill-zones --severity-all --exit-code-violations --format json -o refill.json Slim-E02.kicad_pcb
python -B simulation/run.py /path/to/ngspice.dll /path/to/OPA168x.LIB
python -B check.py fresh.xml
python -B simulation/interlock.py
```

[TI SN74HCS74 §5](https://www.ti.com/lit/ds/symlink/sn74hcs74.pdf) · [TI TPS3808E Table 5-1](https://www.ti.com/lit/ds/symlink/tps3808e.pdf) · [TI TLV1704 PW pin table](https://www.ti.com/lit/ds/symlink/tlv1704.pdf) · [AO3401A p.1](https://www.aosmd.com/sites/default/files/res/datasheets/AO3401A.pdf) · [Omron G6K](https://omronfs.omron.com/en_US/ecb/products/pdf/en-g6k.pdf) · [CK6418](https://frank.pocnet.net/sheets/084/c/CK6418.pdf) · [KiCad library license](https://www.kicad.org/libraries/license/). See [E01](../E01/) for retained circuit references, not its board files.
