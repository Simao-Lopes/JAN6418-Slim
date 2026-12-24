# P08 · E07 hatch fit trial

[Case](../../Build-files/Slim-P08-case.3mf) · [Gauges](../../Build-files/Slim-P08-gauges.3mf) · [Flexible collars](../../Build-files/Slim-P08-collars.3mf) · [STEP](P08-review.step) · [CAD](envelope.py) · [Electrical limits](../../electronics/E07/PROTECTION.md)

**Unpowered only.** Same slotted shell, four board fasteners, sliding detent and fixed PCB holder. Use the P08 upper and door together. P07 lacks the seats. This is a fit experiment, not a safety interlock qualification.

![Rail positions](rail-map.svg)

|Fixed part|Axis center X,Y,Z|Moving part, hatch closed|Center X,Y,Z|
|---|---|---|---|
|SW2|18, −26.35, 28|M2|18, −24.85, 32|
|SW3|38, −2.65, 28|M3|38, −4.15, 32|

XY origin at board center, Z from case underside. Both axes parallel to X. Two [Littelfuse MDSR-7-10-15](https://www.littelfuse.com/products/sensors/fluid-level-position-sensors/reed-switches/mdsr-7/mdsr-7-10-15) normally open reeds, 10–15 AT; nominal glass Ø1.8 × 12.7. Two [S-02-04-N](https://www.supermagnete.de/eng/data_sheet_S-02-04-N.pdf) axial Ø2 × 4 magnets. Fit from below, support the leads without stressing the glass. Insulate splices and strain-relieve each pair. Require fully captive, insulated magnets recessed flush or deeper: reject loose parts, breakthrough, exposed metal or rubbing. Small magnets pose ingestion and shorting hazards. Keep away from children. Do not insert magnets during printing.

First use the printed gauges. For a separate unpowered switch fixture, meter each isolated pair while sliding and lifting the door. Require both closed only when secured, each open before the gauge can move, no reclosure anywhere during removal, and no response to the wrong magnet. Reject a single failure. Check wear, shake, misalignment and external fields. A meter cannot resolve bounce; capture both contacts and first possible terminal movement on a scope before considering this design. Neither travel timing nor magnetic field strength follows from CAD. Final wiring, potting thickness, shell fasteners and TH1 retention are not qualified.

E07 rear pad map: SW2.1 DRIVE → SW2.2 LINK; SW3.1 LINK → SW3.2 SINK. Each switch has its own pair back to its footprint. No jumpers, no wiring on the cell. Keep clear of bosses and the moving door; wire paths are not modeled.

### Plastic trial only

1. Import gauges at 100%, mm. Confirm hole centers and printer compensation before testing the empty 1043. No live cells or real glass. The plain dummy and holder block are size proxies only. Check both plates in slicer preview for roof and rail supports; avoid welded gaps. PETG trial, not thermally qualified. Use the separate spacer pair only as rigid tube stand-ins, not live valve mounts.
2. Seat the outline on rails and ribs. Trial four insulated M2 × 5 mm pan heads (maximum modeled head Ø4 × 1.6) with M2 tapped plastic bosses, Ø1.7 mm pilot. Test pilot and thread on scrap first; do not drive a machine screw into an untapped hole. Check depth before tightening, no board bending, burrs or exposed metal. These are separate from the shell fasteners. Leave all four in place for cell changes.
3. Slide the grip toward USB. Check dummy access, grip, wrapper clearance, anti-rattle and sliding friction. Door retention under shock, detent life, pull ribbon, sensor capture, tube isolation, cable routing and tolerance stack remain physical design gates. No use in a pocket yet.
4. Rebuild `uv run mechanical/P08/envelope.py` then `uv run Build-files/plate08.py`. 58 partial STEP bodies reopened without nominal overlaps. Explicit shaft and door sweep checks, screw bores checked against E07 STEP, simplified head and protection packages included. All plates verified in lib3mf/trimesh and OrcaSlicer (5 case and 3 gauge and 4 collar objects). This is not a print or hardware fit test.

### Lid and tube supports

A slotted tongue and rounded nose engage a recess at the USB end. Nominal interference during travel is 0.30 mm. CAD checks seating, rigid slide envelope excluding the nose, interference outside the recess and sampled clearance with 0.40 mm nose displacement. Not a stress calculation. Clear supports and cycle with inert parts. Reject whitening, binding or a hatch that slides open when inverted.

Test a thin insulating ribbon under the middle of the plastic slug, folding the tails flat above it away from both contacts and tracks. Do not thread through a board hole or under the soldered holder. Retention and insulated TH1 contact need the actual holder.

[Flexible trial plate](../../Build-files/Slim-P08-collars.3mf): four split rings, 7.1 mm ID / 9 mm OD, 3.2 mm wide. Trial two per plastic tube proxy, not glass. Final heat-rated elastomer, positive retention, lead strain and microphonic decay require testing.
