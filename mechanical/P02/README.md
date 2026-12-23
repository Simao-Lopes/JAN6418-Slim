# P02 · fit the E01 outline, without power

![Exploded view of printable meshes](exploded.png)

[Assembly STEP](P02-review.step) · [Parametric CAD](envelope.py) · [STLs](print/) · [Build status](../../BUILD.md)

148 × 64 × 30 mm shell, plus 1.6 mm above it for the removable cover plate. Knob and screw heads not included. Do not mix P01 shell parts with P02. The slots are real openings; the long side lines are cosmetic grooves.

## Print and dry-fit

1. Use millimetres, 100%, files as oriented. Start with a 0.4 mm nozzle, 0.2 mm layers and three walls as a trial; check bridging at ports, posts and grooves in the slicer. Any PLA here is for unpowered fit only. Print one each of `lower`, `upper`, `outline`, `door` and two `spacer`. Optionally print two [P01 plastic valve gauges](../print/valve-gauge.stl); never fit glass in these rigid supports.
2. Put the lower shell open side up, audio openings left, USB right and blocked bay towards you. Rest the green part in the diagram (outline, 142 × 52 × 1.6 mm) on the ledges. The thin tail goes behind the bay. Check that the plate does not rock or bind. No screws through the PCB.
3. Set both 27 mm spacers lengthwise on the wide part, centers 32 mm from its left edge and 13 and 39 mm from the far edge. Align the dummy collars with the two saddles on each spacer. Remove the gauges if they foul the lid. These loose parts test spacing, not vibration damping.
4. Turn over the upper shell, align ports and close by hand. For an optional fastening trial only, check the 2.44 mm clearance and 1.74 mm pilot on a scrap coupon first. Four M2 × 24 pan-head screws from underneath are candidates, not validated fasteners. Stop at any splitting, binding or panel bow. Seat the door ridge down. The door lifts out; it does not latch. Do not invert with loose parts. Leave the obstruction in the bay.
5. Log actual dimensions, seam gap, seated height, slot alignment, plug access, rocking and interference in [fit.csv](fit.csv). Photograph both ends with a ruler. No dimension is a measured print result yet.

## Digital checks and exclusions

Run `uv run mechanical/P02/envelope.py` from a disposable checkout. The script imports the KiCad board STEP, validates each solid, checks pairwise common volume and reopens the exported assembly. Five single-body watertight meshes; 22 STEP bodies, no positive intersections above 0.00001 mm³ in this model. Board-local (x,y) maps to (x−71,26−y) with underside z=6.6 mm. The exported bare substrate is 1.51 mm, not the finished nominal 1.60 mm; envelope bases use z=8.2 mm. Do not mistake the gap for a clearance allowance.

Only approximate jack, pot, USB, glass and ten radial capacitor volumes are included. Missing: remaining components including K1 and rear SMDs, solder tails, real plug bodies, nuts, switch, leads, fasteners, insulation and battery. No tolerance stack or insertion-path test. Before a functional shell: add vertical board restraint, captive hatch, compliant silicone bands and keepers, full harness and switch opening, pack insulation and retention. Verify lead strain, plug depth, impact, microphonics and temperatures. Do not remove the blocker to install a cell.
