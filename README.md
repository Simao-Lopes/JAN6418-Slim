# JAN6418 Slim

A portable stereo headphone amplifier built around **two horizontal JAN6418 valves**, one replaceable 18650 and USB-C charging. Designed by **Simão Lopes**, developed further with AI assistance.

![JAN6418 Slim design concept](docs/images/design-concept.png)
*Styling concept—not a photograph. [P09 CAD](docs/images/p09-closed.png).*

## Start here

| I want to… | Open |
|---|---|
| Understand the circuit | [Circuit guide](docs/circuit.md) · [Readable schematic PDF](docs/schematic/Slim-readable.pdf) |
| Build and inspect my prototype | [Build guide](BUILD.md) |
| Download PCB, case or parts files | [Downloads](Build-files/README.md) |
| Edit the design | [E08 KiCad project](electronics/E08/Slim-E08.kicad_pro) · [Readable KiCad schematic](docs/schematic/Slim-readable.kicad_pro) |

## Current design

- **PCB:** E08, two copper layers, 142 × 52 mm. E07 is the preserved four-layer alternative.
- **Enclosure:** Keep the P09 tray. [P10 print repair](mechanical/P10/README.md) replaces the fragile grilles and hatch with a matching upper shell and thicker slide. Test fit only.
- **Audio:** JAN6418 stages followed by parallel OPA1688 sections, coupling capacitors and two isolation relays.
- **Power:** designed for USB-C 5 V and a single 4.2 V-charge Li-ion 18650. Not every 18650 is compatible.

**Status:** PCB fabrication submission has been reported by the owner. The order and submitted fabrication files are unchanged by this documentation refactor. Hardware performance and powered-use safety are not yet validated. **Keep F1 open and do not connect USB, a cell or headphones pending independent review.** [Safety and remaining checks](SAFETY.md).

## Project records

[Board and enclosure images](docs/hardware.md) · [Engineering checks and simulations](electronics/E08/README.md) · [Documentation verification](docs/schematic/README.md) · [Earlier revisions](docs/archive/README.md)

Original [Tube Headphone project V3](https://github.com/Simao-Lopes/Audio-Designs/tree/b1a58ed8abb33e8a0f96f7c479387f917e9a7bc4/Tubes/Tube%20Headphone%20project%20V3) and creative direction by Simão Lopes. AI assisted with review, simulation, CAD and documentation; it is not independent engineering validation. [Credits and contribution notes](CONTRIBUTING.md).
