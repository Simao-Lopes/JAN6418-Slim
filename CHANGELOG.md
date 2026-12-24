# Changes

## E08 / P09 · documentation refactor

- Replaced stacked historical README/build/download/safety narratives with a short current entry point and dedicated guides. Preserved the previous text behind an archive index.
- Added a nine-page editable KiCad circuit redraw, vector PDF, circuit walkthrough and page previews. Signal flow, feedback, split amplifier sections, relay contacts and the latch chain are now drawn explicitly.
- Verified all 176 physical references, 479 numbered pins, component values/footprints and net connectivity against frozen E08. Fresh KiCad 10.0.8 ERC: zero violations under inherited rules.
- Added new images from the existing P09 STEP; separated styling concept from actual CAD and current rectangular E08 CAM views.
- Kept 637 tracked engineering/mechanical/packaged files unchanged from `dfe6113`. No PCB, Gerber, case plate, vendor session or order was changed.

## E02 / P03 · engineering preview

- Added amplifier UV cutoff, switched logic feed, armed fault memory, peak window and second series relay. No listening release.
- Replayed ERC, DRC, pin comparison, CAD, audio deck and 14 numeric tables from a clean archive.
- Added switch aperture, taller capacitor clearance, restrained cover, collar coupons and keyed plastic dummy. E01 and P02 preserved.

## E01 / P02 · engineering preview

- Added a routed L-board, component register, KiCad libraries, test scripts, review plots and assembly maps.
- Recomputed boost peak with the candidate inductor tolerance. Replayed the deck and 12 numeric result tables from a clean archive.
- Added a parametric shell and measured-outline fit gauges, build sequence and explicit power, protection and mechanical blockers. P01 preserved.

## v0.1.0 · 2026-12-23 · P01 unpowered fit study

- Preserved the original six-view Slim concept and offline viewer, with rebuildable source.
- Added separate editable CadQuery fit model, STEP assembly, seven STL meshes and a keyed dummy compartment.
- Added print sequence, fit log, mechanical checks and pinned electrical lineage. No powered hardware released.