# E05 • pricing study only — DO NOT ORDER

These files describe the **unresolved E05 board**, not the [experimental interlock](../../electronics/Interlock-study/). F1 intentionally open. No assembly, charging or power clearance. No submission made.

For budget comparison only, use the [E05 board](../Slim-E05-bare-PCB.zip) with exactly one matching pair. [Board process requirements](../README.md) include special filled/capped U7 holes. Rebuild with `python prepare.py`.

|Standard service scope|BOM|CPL|2 boards|5 boards|
|---|---|---|---:|---:|
|68 top + 69 bottom SMT|[both](both-BOM.csv)|[both](both-CPL.csv)|$177.39|$189.02|
|68 top only, bottom left to builder including U14|[top](top-BOM.csv)|[top](top-CPL.csv)|$98.39|$104.14|
|Both plus mixed USB J3, shell stakes not priced|[plus USB](plus-USB-BOM.csv)|[plus USB](plus-USB-CPL.csv)|$178.97|$190.67|

**USD service model only, not a quote.** [Breakdown](Budget.csv) uses [published JLCPCB fees](https://jlcpcb.com/help/article/pcb-assembly-price): one feeder per distinct line, two fixtures, one X-ray per fitted U7/U14, SMT joints estimated by numbered surface pads. Excludes PCBs, components, attrition, special processes, manual labor, optional fees, handling, packing, shipping and Portuguese taxes. Actual charges and eligible services depend on part matching and panelization.

[Excluded](Excluded.csv) · [Part review and source links](Review.csv). Only six lines of the two-sided BOM have candidate catalog IDs; blanks require manual matching, not automatic substitutions. Stock unconfirmed. Verify passives against restrictions, exact manufacturer, pinout, footprints, pulse and temperature limits. [BOM rules](https://jlcpcb.com/help/article/bill-of-materials-for-pcb-assembly) · [CPL rules](https://jlcpcb.com/help/article/pick-place-file-for-pcb-assembly). Coordinates in mm retain KiCad absolute Gerber convention (negative Y), native rotations normalized to 0–360. Verified designator sets and coordinate offsets against placement.csv. Vendor centroid, pin 1, diode orientation, bottom mirroring, paste and rotations are not approved. Regenerate everything from the next board; do not reuse E05 coordinates.
