# P07 | Study 01, screw-mounted

[Style master](../../viewer/view0.png) · [Case](../../Build-files/Slim-P07-case.3mf) · [Unpowered gauges](../../Build-files/Slim-P07-gauges.3mf) · [STEP](P07-review.step) · [CAD](envelope.py)

![P07 shell](../P06/assembled.png)
![Tray, simplified interiors](../P06/mounts.png)

Images are the approved P06 styling and screw reference; P07 changes the lid detent. Fixtures, controls, glass, graphics, metal finish and cell are illustrative, not complete fitted models. Use dark slate filament and brass paint in the recessed lines for the Study 01 look. Knob, jack trim, legends and switch hardware are not printed on the plates. Unlike the 148 × 58 × 27 concept, this is **148 × 64 × 33.6 mm**, with a flat roof over tall components, flush sliding hatch, paired bridged openings and top power switch. The assembly render omits most components; the STEP contains selected clearance bodies.

### Plastic trial only

1. Import gauges at 100%, mm. Confirm hole centers and printer compensation before testing the empty 1043. No live cells or real glass. The plain dummy and holder block are size proxies only. Check both plates in slicer preview for roof and rail supports; avoid welded gaps. PETG trial, not thermally qualified. Use the separate spacer pair only as rigid tube stand-ins, not live valve mounts.
2. Seat the outline on rails and ribs. Trial four insulated M2 × 5 mm pan heads (maximum modeled head Ø4 × 1.6) with M2 tapped plastic bosses, Ø1.7 mm pilot. Test pilot and thread on scrap first; do not drive a machine screw into an untapped hole. Check depth before tightening, no board bending, burrs or exposed metal. These are separate from the shell fasteners. The rear screw is behind the holder in this view. Leave all four in place for cell changes.
3. Slide the grip toward USB. Check dummy access, grip, wrapper clearance, anti-rattle and sliding friction. Door retention under shock, detent life, pull ribbon, sensor capture, tube isolation, cable routing and tolerance stack remain physical design gates. No use in a pocket yet.
4. Rebuild `uv run mechanical/P07/envelope.py` then `uv run Build-files/plate07.py`. 48 partial STEP bodies reopened without nominal overlaps. Explicit shaft and door sweep checks, screw bores checked against E05 STEP, simplified head and protection packages included. All plates verified in lib3mf/trimesh and OrcaSlicer (5 case and 3 gauge and 4 collar objects). This is not a print or hardware fit test.

### Lid and tube supports

A slotted tongue and rounded nose engage a recess at the USB end. Nominal interference during travel is 0.30 mm. CAD checks seating, rigid slide envelope excluding the nose, interference outside the recess and sampled clearance with 0.40 mm nose displacement. Not a stress calculation. Clear supports and cycle with inert parts. Reject whitening, binding or a hatch that slides open when inverted.

Test a thin insulating ribbon under the middle of the plastic slug, folding the tails flat above it away from both contacts and tracks. Do not thread through a board hole or under the soldered holder. Retention and insulated TH1 contact need the actual holder.

[Flexible trial plate](../../Build-files/Slim-P07-collars.3mf): four split rings, 7.1 mm ID / 9 mm OD, 3.2 mm wide. Trial two per plastic tube proxy, not glass. Final heat-rated elastomer, positive retention, lead strain and microphonic decay require testing.
