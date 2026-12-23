# P05 · slide hatch and PCB-mounted cradle

[Case 3MF](../../Build-files/Slim-P05-case.3mf) · [Gauge 3MF](../../Build-files/Slim-P05-gauges.3mf) · [STEP](P05-review.step) · [Parametric CAD](envelope.py) · [E03](../../electronics/E03/)

![Exploded fit model, not populated hardware](exploded.png)

**Plastic fit trial only.** Dark holder block and gold cylinder show clearance envelopes, not electrical hardware. Do not fit a live cell or glass. In the intended build the purchased 1043P stays soldered on the green board. Only the cell leaves through the roof. Do not print a working contact assembly.

1. Import in mm at 100%, keep the objects separate. Use e.g. PETG for an inert trial. Inspect roof bridges, rails, spine and cylindrical gauge supports in slicer preview; clear supports without sanding away the retaining lips. No printer profile or G-code included.
2. Print the **gauge plate first**. Verify 142 × 52 × 1.6 mm board gauge and 72.22 mm terminal centers. Try an empty 1043P against the five holes with its positive contact toward the engraved plus, USB end. Check for FDM shrinkage independently. Stop on any mismatch. The simplified block can stand in for the holder, not certify its springs. Use the Ø19 × 70 mm plastic cylinder only for opening clearance, not as the specified cell or forced into real springs.
3. Seat the outline on the lower rails and three ribs under BT1. Check end pin and underside F1 space. The two spacers mark horizontal valve positions. Check all mating surfaces and control openings. Slide the grooved door out toward USB and lift the dummy vertically. Verify clearance, insertion effort and wear. A thin captive nonconductive pull ribbon, final door retention, insulated TH1 coupling and silicone tube restraint still need sample fit. The rails alone do not lock the lid.
4. From repository root run `uv run mechanical/P05/envelope.py` and `uv run Build-files/plate05.py`. Nominal 35 STEP bodies, no modeled seated interference; door travel, shaft and support relief checked. Simplified envelopes exclude spring travel, contact force, lead forming, switch harness and full tolerance stack. Both plates reopened by lib3mf and trimesh. OrcaSlicer reported manifold meshes. No print or thermal test performed.
