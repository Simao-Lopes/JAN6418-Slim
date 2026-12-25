# P10 · Replacement top and battery door

Keep the P09 lower tray and PCB screws. Use the P10 top and door together. No PCB changes.

1. Print the [test plate](../../Build-files/Slim-P10-test.3mf) first. Use millimetres, 100%, **supports off**, exterior faces on the bed as supplied. Import as separate parts. Check that the three bars touch the bed. Let the plate cool before lifting by the frame, not the bars.
2. Slide the sample into the short rail from the open end. Align the side notch with the round pocket at the stop. It should travel freely without spreading the walls and should not lift through the opening. If the first layer flares, correct elephant foot in the slicer and repeat the sample, not the whole case.
3. For a retention trial, press a **soft silicone cord, Ø4 × 6.9 mm**, into the blind pocket from inside the rail. No rigid pin or glue. The cord should compress as the door passes and settle into its notch. Check that it stays put through repeated cycles and holds the slide when tilted. Stop if it binds, escapes or allows the door to slide out. The cord is not printed.
4. Print the [repair plate](../../Build-files/Slim-P10-repair.3mf) with the same settings. Feed the plain end into the USB end of the empty upper shell, grip grooves facing out. Slide toward USB to remove. Repeat the checks over the full travel with an inert dummy only.

![First layer of both plates, shown at different scales](print-check.png)

## What changed

- The old window guards started 1.35 mm above the bed. Each new guard is flush outside, 2.4 mm wide and the full 2.6 mm roof depth.
- The 81.6 × 25.9 mm door has a 4.2 mm main section instead of 2.65 mm. Opposing 45° slopes replace the narrow flange and captive groove. Nominal horizontal gap is 0.5 mm per side at the widest section. No printed flex latch or staking peg.
- The SW4 target recess now models a plain 8 × 1.7 × 0.2 mm strip. The P09 attachment does not apply. Target retention, magnet alignment and SW2/SW3/SW4 opening sequence remain unverified. **Do not bypass the interlocks.** Leave contacts and magnets out for this trial, F1 open, USB disconnected and battery and tubes removed. Independent qualified review and hardware tests are required before powered use.

## Checks · mechanical prototype only

OrcaSlicer 2.4.0-beta, 0.4 mm nozzle, 0.2 mm layers: 42 layers for samples, 111 for replacements, no support paths. Both windows show all three bars on layer one. Inspect local bridges over openings in your printer preview. No physical print or retention-force measurement yet.

[CAD source](envelope.py) checks rigid slide travel and stop, nominal clashes and [STEP](P10-review.step) reimport (61 partial bodies). The flexible plug is checked separately, not simulated for deformation. [Plate generator](../../Build-files/plate10.py) reopens the meshes and 3MF files. From the repository root run `uv run mechanical/P10/envelope.py` then `uv run Build-files/plate10.py`.
