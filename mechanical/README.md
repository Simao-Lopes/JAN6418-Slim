# P01 • first print and assembly

**Unpowered, tabletop fit check. No battery, USB cable, live electronics or glass.** Use only printed substitutes. These parts rest together; the lid, knob and hatch do not lock. Do not invert the assembly.

![Exploded P01, lid displaced for visibility](exploded.png)

## Materials and setup

Use one spool of PLA for an inexpensive indoor trial. Optional: charcoal tray and cover, bronze knob, contrasting gauges. Bring calipers, painter’s tape and a deburring tool. No glue, springs, fasteners, hardware or soldering required. Start with a calibrated 0.4 mm nozzle, 0.20 mm layers, three walls, four top/bottom layers and 15–20% infill. These are suggested starting settings, **not print-tested profiles**. Use filament-specific temperatures. Preview bridges, first-layer expansion and the thin board gauge in your slicer. Keep all pieces at 100%, units mm. Print separately or arrange on the bed without changing orientation. No universal G-code.

| File | Qty | Bed orientation as exported | Check |
|---|---:|---|---|
|[tray](print/tray.stl)|1|Floor down|Open top, five supports, front bores clear. Check bridging above ports.|
|[lid](print/lid.stl)|1|Outside face down|Registration tabs upward; the two window rows should stay clear.|
|[hatch](print/hatch.stl)|1|Grip face down|Clear shallow grooves and check lip.|
|[knob](print/knob.stl)|1|Round face down|Pin points up.|
|[board gauge](print/board-gauge.stl)|1|Saddles up|138 × 48 mm outer limits. Not a PCB template.|
|[valve gauge](print/valve-gauge.stl)|2|Flat face down|In assembly turn flat side up. Collars are rigid stand-ins.|
|[bay gauge](print/bay-gauge.stl)|1|Notch toward bed|Inspect the 6.4 mm bridge. Not a battery holder.|

**Quick first pass:** print only tray and lid to judge the silhouette. Use removable tape for temporary retention. If parts bind, remove brim or elephant foot and measure before changing dimensions. Do not force the tabs.

## Dry assembly

1. Set the tray with its three front bores to your left and the partitioned bay nearest you. Insert the knob pin from outside through the centre bore. The flanking bores represent input and output positions, not approved jack cutouts.
2. Lower the wide end of the board gauge behind the front panel. The narrow arm runs along the far wall. Centre on the posts; check that it sits flat without rocking. There is no fastener retention yet.
3. Lay both valve gauges along the long axis, flat side up. Each collar rests in a saddle. Neither gauge should lift the lid. These dimensions do not approve a glass fit or demonstrate damping.
4. Put the lid on with its eight window slots over the gauges. Fit the notched bay dummy through the opening, notch over the central blocker. Leave the blocker intact. A tape tab on the dummy can simulate a removal ribbon.
5. Place the loose hatch with grip grooves up. Check that the flange overlaps the opening and that you can remove it with the main lid in place. Tape loosely for a hand-feel check. Remove parts in reverse order.

## Record before changing CAD

Measure the shell, hatch reveal and lid seating at all corners. Check whether fingers can turn the knob with two **inert plug bodies** beside it. Look through the guards from normal viewing angles. Can the dummy come out without disturbing the tube area? Record printer, material, settings, dimensions and photos in [fit-log.csv](fit-log.csv). The next iteration needs positive retention, actual connector drawings, saddle isolation, tolerances and real PCB clearance.

## Rebuild and verify

From the repository root with [uv](https://docs.astral.sh/uv/) installed: `uv run mechanical/fit.py`. This overwrites generated STL, STEP and validation CSV. Python 3.12 and direct dependencies are declared in the script. Dimensions are coupled: edit related features together, not just the envelope constants. [Validation](validation.csv) checks a single watertight volume per mesh, nominal pairwise solid intersections and STEP solid count after reimport. It cannot verify insertion paths, printing tolerances, flex, service life or electrical safety.
