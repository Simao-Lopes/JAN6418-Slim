> Historical documentation before the readability refactor. Do not use this as the current build guide.

# JAN6418 Slim · E08 two-layer PCB / P09 enclosure

Simão Lopes’s original JAN6418 headphone amplifier, developed further with AI assistance.

**[Download the two-layer bare PCB ZIP](../../Build-files/JAN6418E08-2L.zip)** · [KiCad, CAM checks and simulation](../../electronics/E08) · [SMT pricing files](../../Build-files/E08-JLC-quote)

142 × 52 mm, 1.6 mm FR-4, 1 oz proposed. Check the four mounting cutouts and confirm U7 backside tenting with the fabricator. E07 is four-layer; do not use its files for E08.

**Unpowered prototype only.** Leave F1 open; no battery, USB or headphones. Interlock timing and lithium protection still require independent review. [Fault study](../../electronics/E07/PILOT.md)

[Case](../../Build-files/Slim-P09-case.3mf) · [Gauges](../../Build-files/Slim-P09-gauges.3mf) · [Collars](../../Build-files/Slim-P09-collars.3mf) · [Switch map](../../mechanical/P09) · [Archived E07](../../electronics/E07)

## Archive

**E06 review only. No assembly release.** [Current design and faults](../../electronics/E06). P07 lacks switch hardware.

## Previous revisions

# Safety boundary

E05/P07 is an **unpowered fit study**, not a released lithium product. Keep F1 open. No USB, live cells, real valves in plastic gauges or headphones. F1 does not isolate USB. Do not use unidentified storage cells. Require qualified independent lithium and thermal review and [all E05 gates](../../electronics/E05) before powered use.


[Older revision E03](../../electronics/E03) · [P05](../../mechanical/P05) — protected-cell study only.

## Earlier revisions

P01, P02 and P03 are inert shape studies. Neither E01 nor E02 is approved for fabrication, powering, charging or listening. [Open issues and bench prerequisites](../../BUILD.md). Use only the printed gauges, with no energy source. Keep all loose pieces away from children. Do not fit glass in the rigid printed saddles. No real holder, contacts, strain relief, latches, validated thermal material or electrical insulation system is provided.

E02, like E01, expects a keyed protected pack with a temperature sensor. An unknown stored 18650 is not that pack. Never adapt any bay to charge a loose cell or bypass its mechanical blocker. A future design requires known cell chemistry, ratings and condition, qualified contacts, reverse-insertion protection, short/overcurrent and over/undervoltage protection, positive retention, temperature sensing at the cell, charger and shutdown verification. Qualified independent Li-ion and thermal review is required before battery use.

Use a current-limited battery simulator and dummy loads for future qualified engineering validation. Resolve relay timing, both polarities of DC, contact failure, abrupt rail collapse, repeated faults and insertion transients before any headphone testing. Do not fault-test with a live lithium cell. No fabrication or listening approval is implied by these files.