# JAN6418 Slim

**A portable stereo headphone amplifier built around two horizontal JAN 6418 valves.**

**E01 / P02 · engineering preview.** The routed PCB, simulation and matching outline model are here. Print only the inert mechanical study. **Do not fabricate or power the electronics.** Protection, battery and enclosure checks remain open.

[Build record](BUILD.md) · [Circuit and simulation report](electronics/E01/) · [Printable P02 kit](mechanical/P02/) · [Schematic PDF](electronics/E01/checks/schematic.pdf) · [BOM review](electronics/E01/BOM-review.csv) · [Safety](SAFETY.md)

![P02 exploded dimensional model](mechanical/P02/exploded.png)

The 142 × 52 mm L-shaped board keeps the audio connectors at the wide end and USB power at the opposite end. The 148 × 64 × 30 mm shell tests that new outline. The board in the illustration is a printed gauge, not a populated assembly.

![E01 board front](electronics/E01/checks/plot-top.png)

## Archive · P01 styling concept and original fit kit

[Print the fit model](mechanical/README.md) · [Download P01](https://github.com/Simao-Lopes/JAN6418-Slim/releases/tag/v0.1.0) · [Explore in 3D](viewer/Slim.html) · [Engineering record](electronics/README.md) · [Report a fit issue](https://github.com/Simao-Lopes/JAN6418-Slim/issues/new)

![Industrial design concept: charcoal shell, slotted windows and brass control](viewer/view0.png)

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
3. Print the [tray and lid](mechanical/print/) at 100% in mm. Follow the [assembly guide](mechanical/README.md) for the other six pieces. No electronic purchases required.
4. Check comfort, plug spacing, slot alignment and hatch access. Record observations in the [fit log](mechanical/fit-log.csv).

| Concept • interior | Concept • isolation |
|---|---|
|![Interior](viewer/view1.png)|![Valve cradle](viewer/view3.png)|

### What you actually print

![Exploded illustration generated from the P01 STL meshes](mechanical/exploded.png)

The viewer is the styling target. The print omits electronics, labels, latches and trim; its hatch lifts off rather than sliding. The [STEP assembly](mechanical/P01.step) is authoritative for P01. No physical print or listening test has been claimed.

## Origin and AI disclosure

**Original design and creative direction: Simão Lopes.** Built with AI assistance to nurture and refine Simão’s original [Tube Headphone project V3](https://github.com/Simao-Lopes/Audio-Designs/tree/b1a58ed8abb33e8a0f96f7c479387f917e9a7bc4/Tubes/Tube%20Headphone%20project%20V3). AI assisted with circuit review, simulation scripts, industrial design visualisation, parametric CAD and documentation. Simão set the design brief and selected the Slim direction. Generated work is not independent engineering validation.

[Development and attribution](CONTRIBUTING.md) · [Changes](CHANGELOG.md) · [Safety](SAFETY.md)