# Build guide

**Before printing:** [P10 replacement upper and door](mechanical/P10/README.md) address the P09 print failures. Keep the P09 tray. The P09 latch and contact assembly below do not apply to P10. Unpowered fit only.

[Home](README.md) · [Downloads](Build-files/README.md) · [Circuit](docs/circuit.md)

This guide applies to the **E08 board and P09 enclosure**. Check the revision printed on the delivered PCB against the ZIP used for your order. E07 is a four-layer alternative; do not mix revision-specific assembly files.

## 1. Gather the matching files

- [Readable schematic](docs/schematic/Slim-readable.pdf).
- [E08 BOM and selection constraints](electronics/E08/BOM-review.csv). This is a review BOM, not a fully qualified shopping list.
- [Front copper/mask/legend](electronics/E08/checks/CAM-top.png) and [back](electronics/E08/checks/CAM-bottom.png).
- [P09 case](Build-files/Slim-P09-case.3mf), [fit gauges](Build-files/Slim-P09-gauges.3mf) and [collar trial](Build-files/Slim-P09-collars.3mf).

The SMT BOM/CPL files are **pricing inputs**, not assembly sign-off. Check exactly what your order includes before hand assembly. Neither the order contents nor the populated parts have been inspected here.

## 2. Inspect the bare board

Keep USB, the battery, glass valves and headphones disconnected. **Do not populate or bridge F1.**

- Inspect the outline, four routed mounting holes, plated slots, USB footprint and holder bores against the current CAM images.
- Inspect fine-pitch copper, mask registration and U7's exposed-pad thermal holes. Check the actual manufacturing treatment before planning reflow; the redraw does not change it.
- Use a meter for shorts and continuity against the schematic. `NEG` and `GND` are different nets; never bridge them because both look like returns.

## 3. Check the plastic fit

Print at **100% scale in millimetres**, using the supplied orientations. These are generic 3MF files, not printer presets or G-code. Inspect supports, roof, slots, rails, fastener holes and fit gaps in the slicer. Test with inert gauges first; use neither a live cell nor glass in rigid stand-ins.

The board screws to four tray bosses. The commercial holder is soldered to the PCB and supported underneath; only the cell is intended to be removed during a normal swap. The flexible collar file is a sizing trial, not qualification of a material for hot glass.

![P09 exploded CAD](docs/images/p09-exploded.png)
*Existing STEP assembly with display-only exploded offsets and partial component envelopes—not a physical fit test.*

Use the [P09 mechanical guide](mechanical/P09/README.md) for screw details, supports and the exact fixed wiring. In particular:

- `SW2` and `SW3` are PCB harness connections, not fitted lid switches.
- P09 requires an additional **off-board SW4 contact in series with SW2**. Do not jumper these pads.
- The contacts, magnets, insulation, strain relief and opening sequence must be checked as an assembled mechanism.

## 4. Before electrical assembly and power

The circuit is not cleared for live-cell or listening tests. The remaining interlock, residual-charge, lithium protection and thermal issues are documented in [Safety](SAFETY.md) and the [fault study](electronics/E07/PILOT.md). A fabricated board does not resolve them.

Have a qualified reviewer establish the assembly population, current limits, test points and stop conditions before a powered bench session. Initial electrical work needs a current-limited battery simulator and dummy loads—not a lithium cell or headphones. Do not fault-test using stored cells.

Record physical observations in [bench.csv](bench.csv). Simulated plots are not measured specifications.
