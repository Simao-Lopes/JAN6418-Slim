> Historical documentation before the readability refactor. Do not use this as the current build guide.

# JAN6418 Slim · E08 two-layer PCB / P09 enclosure

Simão Lopes’s original JAN6418 headphone amplifier, developed further with AI assistance.

**[Download the two-layer bare PCB ZIP](../../Build-files/JAN6418E08-2L.zip)** · [KiCad, CAM checks and simulation](../../electronics/E08) · [SMT pricing files](../../Build-files/E08-JLC-quote)

**JLCPCB live upload verified for both E08 (2 layers) and E07 (4 layers):** correct dimensions and rendered previews. [Screenshots and exact-file checksums](../../Build-files/JLCPCB-validation). This verifies import, not manufacturing or powered-use approval.

142 × 52 mm, 1.6 mm FR-4, 1 oz proposed. Check the four mounting cutouts and confirm U7 backside tenting with the fabricator. E07 is four-layer; do not use its files for E08.

**Unpowered prototype only.** Leave F1 open; no battery, USB or headphones. Interlock timing and lithium protection still require independent review. [Fault study](../../electronics/E07/PILOT.md)

[Case](../../Build-files/Slim-P09-case.3mf) · [Gauges](../../Build-files/Slim-P09-gauges.3mf) · [Collars](../../Build-files/Slim-P09-collars.3mf) · [Switch map](../../mechanical/P09) · [Archived E07](../../electronics/E07)

## Archive

# JAN6418 Slim · E06 engineering review

**Not for manufacture, assembly, power or charging.** On-board interlock circuit, unaltered PCB mounts. The P07 plastic trial lacks the required switch hardware. [E06 changes and simulation](../../electronics/E06) · [Assembly pricing only](../../Build-files/E06-JLC-quote)

## Archive · E05 and earlier


**E05 / P07 · one PCB, one fixed holder, tool-free battery access**

**Assembly blocked.** [Battery isolation experiment](../../electronics/Interlock-study) · [E05 assembly cost model only](../../Build-files/E05-JLC-quote). The experimental circuit is not in the fabrication files.

Simão Lopes’s original JAN6418 design, developed further with AI assistance. The two valves stay horizontal. The rectangular board carries the Keystone 1043 with onboard cell protection circuitry behind the sliding lid. No battery cable or removable carrier.

[Flexible collar trial](../../Build-files/Slim-P07-collars.3mf) · [Case 3MF](../../Build-files/Slim-P07-case.3mf) · [Print the pin gauge first](../../Build-files/Slim-P07-gauges.3mf) · [PCB ZIP for DFM only](../../Build-files/Slim-E05-bare-PCB.zip) · [Shop notes](../../Build-files) · [KiCad & test report](../../electronics/E05) · [Assembly trial](../../mechanical/P07)

**Unpowered fit trial only.** **Residual charge can cause a high reverse insertion pulse in simulation.** F1 intentionally open. No board order, battery, charging or listening clearance. Nominal audio simulation B; system unrated. Requires cell-specific, thermal, fault and physical validation.

![P06 style reference](../../mechanical/P06/assembled.png)


[Older revision E03](../../electronics/E03) · [P05](../../mechanical/P05) — protected-cell study only.

## Archive · E02 wired pack and P03 case

**[Build files and fabrication notes](../../Build-files)** · [E02 bare-board ZIP](../../Build-files/Slim-E02-bare-PCB.zip) · [P03 case 3MF](../../Build-files/Slim-P03-case.3mf) · [Optional fit gauges](../../Build-files/Slim-P03-gauges.3mf)

**A portable stereo headphone amplifier built around two horizontal JAN 6418 valves.**

**E02 / P03 · engineering preview.** Power cutoff, fault latch, two series relays and a shell with a switch opening. The plastic fit kit is the only build released for trial. **Do not order, energize or connect headphones.**

[Build record](../../BUILD.md) · [Engineering report](../../electronics/E02) · [Portugal sourcing](../../electronics/E02/SOURCING.md) · [P03 print kit](../../mechanical/P03) · [Schematic PDF](../../electronics/E02/checks/schematic.pdf) · [Safety](../../SAFETY.md)

![P03 plastic fit model](../../mechanical/P03/exploded.png)

The 142 × 52 mm L-shaped board keeps the audio controls at one end and USB power at the other. The 148 × 64 mm shell has a raised central section for the output capacitors. Green and gold parts in the illustration are inert gauges. The original viewer below shows the styling concept, not production hardware.

![E02 front legend and pad openings](../../electronics/E02/checks/front.png)

[Previous electronics E01](../../electronics/E01) · [Earlier fit model P02](../../mechanical/P02) — not interchangeable with E02/P03.

## Archive · P01 styling concept and original fit kit

[Print the fit model](../../mechanical/README.md) · [Download P01](https://github.com/Simao-Lopes/JAN6418-Slim/releases/tag/v0.1.0) · [Explore in 3D](../../viewer/Slim.html) · [Engineering record](../../electronics/README.md) · [Report a fit issue](https://github.com/Simao-Lopes/JAN6418-Slim/issues/new)

![Industrial design concept: charcoal shell, slotted windows and brass control](../../viewer/view0.png)

> **P01 is an unpowered fit prototype.** You can print and assemble it today. It contains plastic stand-ins, not a working circuit. Do not put a battery, glass valves or electronics in this print. The earlier square R04 board does not fit.

### P01 design brief

A volume control between two audio jacks. Two valves lying flat where you can see them. One accessible battery bay, instead of a second storey under the board. The challenge is to keep all three without routing a switching converter beside a sensitive valve grid.

| Design intent | Current evidence |
|---|---|
| 148 × 58 × 27 mm shell | Printable CAD; the mock knob adds 10 mm length and the hatch adds 1.4 mm height |
| Two guarded JAN 6418s | Printed gauges with integral collar shapes; silicone suspension still to test |
| Single L-shaped PCB | Physical outline gauge, not a routed board |
| Removable 18650 and USB-C power | Service-access mockup only; loose-cell electrical design not released |
| Ordinary wired headphones | 32 Ω primary design load; predecessor simulation only |

### Reproduce P01

1. Download **JAN6418-Slim-P01.zip** from the [prerelease](https://github.com/Simao-Lopes/JAN6418-Slim/releases/tag/v0.1.0). No CAD software needed to print.
2. Open `viewer/Slim.html` locally in a WebGL browser. Drag to orbit and scroll to zoom. GitHub displays source, not the live viewer.
3. Print the [tray and lid](../../mechanical/print) at 100% in mm. Follow the [assembly guide](../../mechanical/README.md) for the other six pieces. No electronic purchases required.
4. Check comfort, plug spacing, slot alignment and hatch access. Record observations in the [fit log](../../mechanical/fit-log.csv).

| Concept • interior | Concept • isolation |
|---|---|
|![Interior](../../viewer/view1.png)|![Valve cradle](../../viewer/view3.png)|

### What you actually print

![Exploded illustration generated from the P01 STL meshes](../../mechanical/exploded.png)

The viewer is the styling target. The print omits electronics, labels, latches and trim; its hatch lifts off rather than sliding. The [STEP assembly](../../mechanical/P01.step) is authoritative for P01. No physical print or listening test has been claimed.

## Origin and AI disclosure

**Original design and creative direction: Simão Lopes.** Built with AI assistance to nurture and refine Simão’s original [Tube Headphone project V3](https://github.com/Simao-Lopes/Audio-Designs/tree/b1a58ed8abb33e8a0f96f7c479387f917e9a7bc4/Tubes/Tube%20Headphone%20project%20V3). AI assisted with circuit review, simulation scripts, industrial design visualisation, parametric CAD and documentation. Simão set the design brief and selected the Slim direction. Generated work is not independent engineering validation.

[Development and attribution](../../CONTRIBUTING.md) · [Changes](../../CHANGELOG.md) · [Safety](../../SAFETY.md)