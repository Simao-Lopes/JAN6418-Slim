# E07 • pricing study only — DO NOT ORDER

These files describe the **unresolved E07 board**, including switch pads, not the physical lid contacts. F1 intentionally open. No assembly, charging or power clearance. No submission made.

For budget comparison only, use the [E07 board](../Slim-E07-bare-PCB.zip) with exactly one matching pair. [Board process requirements](../README.md) include special filled/capped U7 holes. Rebuild with `python prepare.py`.

|Standard service scope|BOM|CPL|2 boards|5 boards|
|---|---|---|---:|---:|
|68 top + 73 bottom SMT|[both](both-BOM.csv)|[both](both-CPL.csv)|$182.01|$193.68|
|68 top only, bottom left to builder including U14|[top](top-BOM.csv)|[top](top-CPL.csv)|$101.45|$107.20|
|Both plus mixed USB J3, shell stakes not priced|[plus USB](plus-USB-BOM.csv)|[plus USB](plus-USB-CPL.csv)|$183.59|$195.34|

**USD service model only, not a quote.** [Breakdown](Budget.csv) uses [published JLCPCB fees](https://jlcpcb.com/help/article/pcb-assembly-price): one feeder per distinct line, two fixtures, one X-ray per fitted U7/U14, SMT joints estimated by numbered surface pads. Excludes PCBs, components, attrition, special processes, manual labor, optional fees, handling, packing, shipping and Portuguese taxes. Actual charges and eligible services depend on part matching and panelization.

[Excluded](Excluded.csv) · [Part review and source links](Review.csv). All 59 requirement lines in the two-sided BOM now have candidate IDs. [Catalog additions](Catalog.csv) lists the 44 new matches against the linked JLCPCB pages in Review.csv. The optional mixed-mount J3 is outside this scope and still unmatched. Do not auto-substitute. Two MLCC codes recur because audio and supply positions retain separate constraints; the service estimate still counts each line separately. Confirm effective capacitance, distortion, timing and pulse ratings before accepting matches. Specifically verify the TI DSE drawing on U14 against the local footprint and D2 polarity against the actual LED. Stock unconfirmed. Verify passives against restrictions, exact manufacturer, pinout, footprints, pulse and temperature limits. [BOM rules](https://jlcpcb.com/help/article/bill-of-materials-for-pcb-assembly) · [CPL rules](https://jlcpcb.com/help/article/pick-place-file-for-pcb-assembly). Coordinates in mm retain KiCad absolute Gerber convention (negative Y), native rotations normalized to 0–360. Verified designator sets and coordinate offsets against placement.csv. Vendor centroid, pin 1, diode orientation, bottom mirroring, paste and rotations are not approved. Regenerate everything for any board change; do not reuse E07 coordinates.

### Design review, not factory instructions

The 141 references in both-CPL match their KiCad paste layers by side. Exported paste also carries F1 and J3: suppress both for this scope. Do not send an unfiltered stencil. F1 is not a jumper; do not bridge it. SW2/SW3 are hand-wire pads without paste. All 141 two-sided SMT placements have catalog candidates, not stock confirmation. Tolerance, low leakage and distortion requirements retained separately in grouping. No substitution of BQ29700 for BQ29728. Confirm orderable U14 suffix, pickup centers, rotations and actual vendor preview before release.

[Shop capabilities](https://jlcpcb.com/features/4-layer-pcb) • proposed FR4 1.6 mm 142 × 52 mm single board, GTL/G1/G2/GBL, 1 oz outer, 0.5 oz inner, ENIG, mask and legends both sides. Four routed Ø2.4 mm GM1 screw cutouts in addition to five NPTH. Ten plated G85 slots. Require explicit resin fill, planarization and copper cap of U7 thermal bores: PTH T1 Ø0.20 mm, component-drill tagged, absolute mm X 288.41 and 289.59 crossed with Y −55.41 and −56.59. Keep leads and slots open. Confirm treatment and stackup with fabricator. Gerbonara reopening: nine graphics, 233 plated features and five NPTH. Viewed front/rear in Chromium; G90 placement and RoundRect parameter warnings, no paste in bare-board ZIP by design. Not a vendor acceptance test.
