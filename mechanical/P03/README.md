# P03 · E02 mechanical rehearsal

**Print plastic parts only. No cells, energized boards or glass.** The bay contains a deliberate obstruction. Do not remove it. A protected-pack cradle is not approved by this model.

![Exploded mesh view, small collars omitted](exploded.png)

[Assembly STEP](P03-review.step) · [Print files](print/) · [Parametric CAD](envelope.py) · [Log a trial](../P02/fit.csv) · [Electrical reference](../../electronics/E02/)

## Print tray

|File|Copies|Use|
|---|---:|---|
|lower, upper, door|1 each|Shell, roof with edge stops and removable two-screw hatch|
|outline|1|L-shaped board stand-in; no live electronics|
|key|1|Flat-bottom, notched dummy for the blocked bay|
|spacer|2|Reversible-edge mock cradle, relieved end faces USB|
|collar|4 optional|Split-ring size coupon, preferably flexible, for a 7 mm plastic rod only|

Start with 100% in mm, 0.4 mm nozzle and 0.2 mm layers. Inspect supports in the slicer, especially the upside-down roof with a raised spine, apertures, relieved spacer and underside notch of the dummy. Trial print before finishing. The 148 × 64 × 30 mm shell rises to 34.2 mm locally above C11/C12; the grip and port locations are unchanged. Hatch top z=31.6 mm. No ornamental knob included.

## Dry assembly

1. Audio end left, USB right and blocked bay near you. Rest the L gauge on its edge seats, narrow arm extending to the right behind the bay. Check the tray is flat. Top stops are intended to leave 0.45 mm vertical play, not to clamp parts. Check seating with feeler gauges; do not force closure.
2. Center spacers 32 mm from the audio edge, 13 and 39 mm from the far PCB edge, with the undercuts towards USB to clear R34. Use two 32 × Ø7 mm smooth plastic rods with rings at ±11 mm about their centers or two [P01 gauges](../print/valve-gauge.stl) **without** extra collars. Ring bore 7.1 mm, OD 9 mm, width 3.2 mm; only a sizing study. The printed split rings cannot establish glass fit, retention or damping. For final development use nonconductive compliant silicone against the measured tube bodies, soft upper restraints, no force on seals and a vibration test. Remove loose gauges before inversion.
3. Set the key on its flat over the obstruction. Test hatch removal and real finger access. It represents the upper size range of the proposed protected pack, not a harness or terminals. The 45 mm nominal pack leads, bend space, removal strap, retention and separation from solder tails still need a sample fit with a non-energized replica. No pack wiring is authorized.
4. Check the [EG1201A drawing P040011 C](https://configured-product-images.s3.amazonaws.com/2D/specs/EG1201A.pdf) against a print. Control centered at (38,24.5) from shell center, +X towards USB and +Y away from bay. Slot 11.8 × 6.3, two Ø2.2 holes on 15.5 pitch, adjusted from the drawing for print trials. Check travel, screw access and lug insulation. The STEP shows a conservative central body and slider travel, not flanges, harness or mounting hardware.
5. Close by hand. Trial fasteners only after an offcut test: four M2 × 24 pan-head screws from below, two M2 × 6 through the hatch ears into 1.72 mm pilot holes. Check for breakthrough, splitting, screw length, stress whitening and seam gaps. Keep fasteners out of the bay. These are not verified retention loads.

## What the CAD checks cover

Run `uv run mechanical/P03/envelope.py` in a disposable copy. The script imports the bare E02 STEP, validates solids, checks pairwise intersections, exports seven single-body watertight meshes and reopens the 33-body STEP. Local board XY maps to (x−71,26−y); underside z=6.6. KiCad substrate export is thinner than the nominal 1.60 mm finished board; top envelopes use z=8.2. The exported mock solids model K1/K2, J4, SW1, R34, switch, pots/jacks, USB, radials, glass gauges and collars. No positive volume conflicts above 0.00001 mm³ among those bodies. This does not cover every SMD, bottom-side solder, wire bends, tolerances, vibration, drop loads, access paths or temperature. Verify separately before converting this into a functional shell.
