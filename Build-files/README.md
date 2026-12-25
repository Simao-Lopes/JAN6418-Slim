# Downloads

[Home](../README.md) · [Build guide](../BUILD.md) · [Schematic PDF](../docs/schematic/Slim-readable.pdf)

## Case repair · P10

[Print samples first](Slim-P10-test.3mf) → [Upper + door](Slim-P10-repair.3mf) · [Instructions](../mechanical/P10/README.md). Reuse the P09 tray. Unpowered fit only.

## E08 board / original P09 set

| File | Purpose |
|---|---|
| [JAN6418E08-2L.zip](JAN6418E08-2L.zip) | **Two-layer bare PCB**: copper, masks, legends, profile and PTH/NPTH drills. |
| [E08 KiCad project](../electronics/E08/Slim-E08.kicad_pro) | Original engineering project; keep its local libraries alongside it. |
| [Readable circuit PDF](../docs/schematic/Slim-readable.pdf) | Human-readable nine-page redraw of the same E08 circuit. |
| [E08 BOM](../electronics/E08/BOM-review.csv) | Component values, footprints and selection constraints. |
| [SMT quote files](E08-JLC-quote/README.md) | Matched BOM/CPL pairs for pricing only. |
| [Slim-P09-case.3mf](Slim-P09-case.3mf) | Five case-plate objects, including two rigid trial spacers. |
| [Slim-P09-gauges.3mf](Slim-P09-gauges.3mf) | Three inert fit gauges. |
| [Slim-P09-collars.3mf](Slim-P09-collars.3mf) | Four collar sizing trials; separate material/qualification needed. |

PCB baseline: **142 × 52 mm, 1.6 mm FR-4, two copper layers**. Proposed outer copper is 1 oz. The actual order settings are not recorded here. No ZIP, PCB, 3MF or order was changed during the repository refactor.

Before assembly, confirm the treatment of U7's four 0.20 mm exposed-pad thermal holes against the existing [engineering notes](../electronics/E08/README.md) and the fabrication actually received. Do not apply a blanket fill/closure instruction to ordinary lead bores or slots.

3MF: import at 100%, millimetres, retain supplied orientation and inspect supports in your slicer. [P09 assembly and wiring details](../mechanical/P09/README.md).

## Preserved alternative

[JAN6418E07.zip](JAN6418E07.zip) is the **four-layer E07** package—not the economical two-layer version. Its matching files remain in [electronics/E07](../electronics/E07/). Both ZIPs previously passed the live vendor import; [saved evidence](JLCPCB-validation/README.md). No new vendor interaction was performed for this refactor.

[Older revisions](../docs/archive/README.md) are historical, not interchangeable build options. [Safety boundary](../SAFETY.md): leave F1 open and keep all energy sources and headphones disconnected pending independent review.
