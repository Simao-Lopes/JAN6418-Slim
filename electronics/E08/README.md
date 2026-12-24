# JAN6418 Slim · E08 | Two-layer prototype

Simão Lopes’s JAN6418 amplifier, refined with AI assistance. This revision changes the routing, not the circuit. [Board ZIP](../../Build-files/JAN6418E08-2L.zip) · [Schematic](checks/schematic.pdf) · [Quote inputs](../../Build-files/E08-JLC-quote/) · [P09 enclosure](../../mechanical/P09/)

**Bare PCB for unpowered inspection and fit.** F1 is intentionally absent. Do not bridge it, connect a cell, USB or headphones. The [E07 fault study](../E07/PILOT.md) still applies: the mechanical break must open early enough even with stuck reed contacts. SW4 in series with SW2 and the SW3 reed are part of the P09 harness, not verified by ERC. Independent qualified review and current-limited simulator testing of interlock timing, protection, charging, heat and output transients are required before live use. No assembly or production release.

## What changed

- Replaced both internal planes and inner routing with front/back tracks and stitched ground pours. KiCad reads two copper layers, 491 front and 548 back track segments, 204 vias (92 ground). No jumper additions. [Route lengths](checks/routing.csv)
- LX remains 6.786 mm wide-trace routing (0.50 mm width), FB 6.039 mm, both via-free. AV now uses no vias. VIN totals 248.341 mm across branches with 14 vias. Check rail drop, return continuity under load, boost noise, hum and channel separation on hardware; the lost internal ground planes matter.
- Compared with E07: all 479 net-to-pin assignments, BOM, placement and positions match. Same outline, mechanical cutouts, nonplated drills and plated drills except the 0.30 mm via group. P09 envelope check using [E08 STEP](checks/bare-board.step): 61 bodies reimported, no nominal intersections in the partial model. Not a physical tolerance check.

|Top CAM|Bottom CAM|
|---|---|
|![Top](checks/CAM-top.png)|![Bottom](checks/CAM-bottom.png)|

## Bare-board CAM review

Quote **2 layers, 142 × 52 mm, 1.6 mm FR-4, 1 oz copper**. Upload only the E08 ZIP. Reopened in Gerbonara: GTL/GBL only for copper, GTS/GBS masks, GTO/GBO legends, GM1 profile with four 2.4 mm mounting cutouts, PTH and NPTH drill files. Check 276 plated features including 10 slots, 5 nonplated drills, hole registration and all four routed circles in the vendor preview. No paste included. Local parser warned about G90 placement; no vendor acceptance implied. Stop if four layers appear.

**U7 BQ24074RGTR pad 17:** four 0.20 mm plated thermal holes are footprint drills, not ordinary vias. Bottom mask has no opening there. Confirm actual backside tenting with CAM, including these holes, before ordering; a mask drawing alone does not guarantee coverage. See [TI BQ24074, RGT land pattern and paste notes](https://www.ti.com/lit/ds/symlink/bq24074.pdf). No premium fill/cap assumed. If unsupported, hold for review. Review stencil windowing, solder loss, voids and charger temperature before approving assembly.

## Verification · nominal audio B, system unrated

KiCad 10.0.8: [ERC](checks/erc.json), [saved DRC](checks/saved.json) and [refilled DRC](checks/refill.json) clean under project rules, no opens or parity findings. Reports list ignored check classes. Run `python check.py` then `python audit.py` here for stored-data consistency, not a fresh KiCad run.

ngspice with TI [OPA168x](https://www.ti.com/product/OPA1688) model and approximate tube characteristic. Rerun `python simulation/run.py <ngspice.dll> <OPA168x.LIB>` with NumPy and Matplotlib. For 32 Ω, nominal 1500 µF response is −0.367 dB at 20 Hz and −0.010 dB at 20 kHz relative to 1 kHz. Separate [feedback comparison](simulation/feedback.csv): 0.9985 V RMS, 0.890% proxy THD with feedback vs 1.908% without. Meets the nominal 0.95–1.05 V, ±0.5 dB and <1% model targets. [Response sweep](simulation/response.csv) · [Noise estimates](simulation/quality.csv) · [Interlock](simulation/pilot.csv). Legacy supporting sweeps carried forward where unchanged. This is not a measurement, extracted PCB simulation or proof of battery safety.
