# P04 · power-off, click-in cradle trial

[Six-part 3MF](../../Build-files/Slim-P04-cradle-trial.3mf) · [STEP](P04-review.step) · [Source](envelope.py)

![Plastic trial](exploded.png)

The brief is a **tool-free cell change with power off and USB disconnected**, not uninterrupted playback. Only the cell should come out, with no wire, plug or holder to handle. No standby battery or backup capacitor required. This is a plastic mechanism test, not an electrical holder. Keep the keying block intact. Do not insert a live cell or adapt the E02 pack input.

1. Print at 100% in mm. Check bed margins before slicing: the rightmost dummy edge is at X 178.5 mm. Rearrange for brims or excluded areas. PETG is a trial material for the flexures. Check roof and rail supports, the key notch and the thin flexure ramps. Keep supports out of sliding gaps where possible. No printed fit has been measured.
2. Before fitting the roof, try the gold plastic gauge in the two curved seats, notch facing the block. The test envelope is 65.5 × Ø18.5 mm before the flat, notch and lift fin. It does not specify which real cell to buy. Two ramps flex past its widest section. Lift by the fin. Stop if the tabs whiten, break or leave sharp marks. No force or cycle life has been verified.
3. With the shell closed, slide the grooved door out toward USB. Check removal and reinsertion without opening the amplifier. The rail lid slides fully out; there is no final lid detent. The orange spacers are tube gauge supports, not battery clips. The green outline in the illustration is optional and available as `print/outline.stl` separately.
4. Check seated rattle, effort, snagging, wear and whether the lid stays put. A real cell has no lift fin; a captive nonconductive pull strip is the intended replacement. Final design must keep spring contacts, sensor and all wiring captive inside the enclosure. No conductive contacts are in this print. Require exact protected-cell length, terminal geometry, polarity protection, temperature sensing, short and discharge protection and qualified independent lithium/thermal review before any powered revision.

Rebuild with `uv run mechanical/P04/envelope.py` then `uv run Build-files/cradle.py`. Checks: 33 STEP bodies with no modeled seated overlap, sliding door sweep and aperture clearance, sampled vertical lift with interference confined to the two snap ramps. No elastic deformation simulation. The 3MF passed strict lib3mf readback, trimesh comparison and OrcaSlicer manifold checks on six objects. This trial leaves P03 and E02 unchanged.
