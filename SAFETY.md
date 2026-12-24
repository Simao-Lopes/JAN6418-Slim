# Safety and readiness

[Home](README.md) · [Build guide](BUILD.md)

**PCB fabrication is not powered-use approval.** The owner has reported submitting the PCB for fabrication. No physical board, assembled unit, battery, thermal behaviour or listening performance has been verified here.

## Current boundary

- Keep **F1 open**. Do not bridge it to try the amplifier.
- Keep **USB, a live cell and headphones disconnected**. F1 alone does not isolate USB power.
- Use inert gauges for enclosure trials. Rigid printed spacers are not live-glass supports.
- Do not use an unidentified or damaged stored cell, or assume compatibility from “18650” size alone.

## What still needs independent review

| Area | Remaining work |
|---|---|
| Battery access | Verify the P09 SW4 series contact, both reed circuits, actual break-before-terminal movement, bounce, wear and failure cases. The board netlist cannot validate the harness. |
| Residual charge and insertion | The [E07 fault study](electronics/E07/PILOT.md), which also applies to the unchanged E08 circuit, is a conditional improvement—not a proven safe bound. |
| Charging and cell protection | Verify cell chemistry/rating/condition, reverse insertion, bidirectional protection, NTC contact, charger operation and fault response. |
| Headphone isolation | Verify DC of both polarities, relay timing/contact faults, startup, brownout, shutdown and output transients with dummy loads. |
| Heat and mechanics | Inspect hidden solder joints, closed-case temperatures, insulation, holder forces, screws, glass support and retained magnets. |

A qualified independent electronics/lithium-safety reviewer is required before battery operation. Start engineering validation with a current-limited simulator, resistive loads and agreed stop limits. **Never inject faults with a live lithium cell.**

## What the repository checks establish

KiCad rules checks, netlist equivalence, simulations, CAD clearance checks and vendor Gerber import are separate pieces of evidence. None is a physical measurement, certification or production sign-off. [Engineering record](electronics/E08/README.md) · [Documentation-only redraw verification](docs/schematic/README.md).

These boundaries were retained during the documentation cleanup; they are not new changes to the manufactured PCB.
