# P09 · A physical break before battery access

[Case](../../Build-files/Slim-P09-case.3mf) · [Gauges](../../Build-files/Slim-P09-gauges.3mf) · [Collars](../../Build-files/Slim-P09-collars.3mf) · [Assembly STEP](P09-review.step) · [CAD](envelope.py) · [Fault comparison](../../electronics/E07/PILOT.md)

**Unpowered fit trial only.** Use P09 upper and door as a pair. The holder, tray supports, screw pattern, slots and external dimensions stay in place. The E07 PCB already brings both ends of each switch circuit to pads. SW4 is a new off-board contact **in series** with the SW2 reed, not a jumper or power contact. No extra board. No leads on the removable cell.

![Top view, SW4 on the left edge](rail-map.svg)

### Hand-fit delta and pin map

* Two [Mill-Max 0906-0-15-20-76-14-11-0](https://www.mill-max.com/products/datasheet/0906-0-15-20-76-14-11-0), datasheet p.2, round Ø1.067 plungers pointing +X. Seat in Ø2.08 bores with insulating retention, body/tail datum X −12.58, Y −17 and −12, Z 31.75. Gauge free height before locking the bodies. Keep adhesive out of plungers. The CAD uses conservative barrel envelopes; tails exit into underside recesses. Check wire clearance with shell closed.
* One custom hard-gold-over-nickel copper-alloy target, 8 × 1.7 × 0.20 mm, Ø1.12 centered hole. Deburr. Locate over the printed Ø0.92 stud at Y −14.5, Z 31.85. Flush face X −9.60. Bond against rotation and retain mechanically by staking on a fixture; trial head envelope Ø1.44 × 0.43. CAD shows the pre-stake stud. Reject any loose or cracked part, exposed sharp edge, short to a pin barrel or target remaining on the pins. Verify small features on a test print; do not rely on glue alone.
* Rear **SW2.1 DRIVE → pin at −17 → sliding target → pin at −12 → reed A → SW2.2 LINK**. Separately **SW3.1 LINK → reed B → SW3.2 SINK**. Insulate and strain-relieve every splice. The link between footprints is already copper. Fixed wiring only; no door wires. Keep away from moving parts. Do not mount the P08 harness unchanged.
* Free reach 3.480, working span 2.98, nominal compression 0.50 mm vs rated 0.508 and maximum 0.991. Require both pins to release within 1 mm of opening. Verify closure force against the printed detent, including shock and wear. Check no binding after staking; 0.05 mm nominal stop gap is not a printer tolerance. Reject a lid that cannot stay shut or bottoms a pin.

### Retained reed assemblies

|Fixed part|Axis center X,Y,Z|Moving part, hatch closed|Center X,Y,Z|
|---|---|---|---|
|SW2|18, −26.35, 28|M2|18, −24.85, 32|
|SW3|38, −2.65, 28|M3|38, −4.15, 32|

XY origin at board center, Z from case underside. Both axes parallel to X. Two [Littelfuse MDSR-7-10-15](https://www.littelfuse.com/products/sensors/fluid-level-position-sensors/reed-switches/mdsr-7/mdsr-7-10-15) normally open reeds, 10–15 AT; nominal glass Ø1.8 × 12.7. Two [S-02-04-N](https://www.supermagnete.de/eng/data_sheet_S-02-04-N.pdf) axial Ø2 × 4 magnets. Fit from below, support the leads without stressing the glass. Insulate splices and strain-relieve each pair. Require fully captive, insulated magnets recessed flush or deeper: reject loose parts, breakthrough, exposed metal or rubbing. Small magnets pose ingestion and shorting hazards. Keep away from children. Do not insert magnets during printing.

First use the printed gauges. For a separate unpowered switch fixture, meter each isolated pair while sliding and lifting the door. Require both closed only when secured, each open before the gauge can move, no reclosure anywhere during removal, and no response to the wrong magnet. Reject a single failure. Check wear, shake, misalignment and external fields. A meter cannot resolve bounce; capture both contacts and first possible terminal movement on a scope before considering this design. Neither travel timing nor magnetic field strength follows from CAD. Final wiring, potting thickness, shell fasteners and TH1 retention are not qualified.

Also monitor SW4 independently. With an inert dummy, require the last SW4 bounce to end at least 3 ms before either terminal can separate and no reclosure until the dummy is fully seated. Check the fastest opening as well as lifting, twisting and partial closure. This is a proposed test margin, not a measured guarantee. See the fault report.

### Plastic trial only

1. Import gauges at 100%, mm. Confirm hole centers and printer compensation before testing the empty 1043. No live cells or real glass. The plain dummy and holder block are size proxies only. Check both plates in slicer preview for roof and rail supports; avoid welded gaps. PETG trial, not thermally qualified. Use the separate spacer pair only as rigid tube stand-ins, not live valve mounts.
2. Seat the outline on rails and ribs. Trial four insulated M2 × 5 mm pan heads (maximum modeled head Ø4 × 1.6) with M2 tapped plastic bosses, Ø1.7 mm pilot. Test pilot and thread on scrap first; do not drive a machine screw into an untapped hole. Check depth before tightening, no board bending, burrs or exposed metal. These are separate from the shell fasteners. Leave all four in place for cell changes.
3. Slide the grip toward USB. Check dummy access, grip, wrapper clearance, anti-rattle and sliding friction. Door retention under shock, detent life, pull ribbon, sensor capture, tube isolation, cable routing and tolerance stack remain physical design gates. No use in a pocket yet.
4. Rebuild `uv run mechanical/P09/envelope.py` then `uv run Build-files/plate09.py`. 61 partial STEP bodies reopened without nominal overlaps. Explicit shaft and door sweep checks, screw bores checked against E07 STEP, simplified head and protection packages included. All plates verified in lib3mf/trimesh and OrcaSlicer (5 case and 3 gauge and 4 collar objects). This is not a print or hardware fit test.

### Lid and tube supports

A slotted tongue and rounded nose engage a recess at the USB end. Nominal interference during travel is 0.30 mm. CAD checks seating, rigid slide envelope excluding the nose, interference outside the recess and sampled clearance with 0.40 mm nose displacement. Not a stress calculation. Clear supports and cycle with inert parts. Reject whitening, binding or a hatch that slides open when inverted.

Test a thin insulating ribbon under the middle of the plastic slug, folding the tails flat above it away from both contacts and tracks. Do not thread through a board hole or under the soldered holder. Retention and insulated TH1 contact need the actual holder.

[Flexible trial plate](../../Build-files/Slim-P09-collars.3mf): four split rings, 7.1 mm ID / 9 mm OD, 3.2 mm wide. Trial two per plastic tube proxy, not glass. Final heat-rated elastomer, positive retention, lead strain and microphonic decay require testing.