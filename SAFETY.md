# JAN6418 Slim · E07 board / P09 enclosure

Simão Lopes’s original JAN6418 headphone amplifier, developed further with AI assistance.

**Print for unpowered fit only. Do not order the board, assemble, charge or listen.** The [protection study](electronics/E07/PILOT.md) shows the new physical break suppresses the stuck-reed fault only with sufficient opening time. Timing is not physically verified. Leave F1 open. No cell or USB. Earlier revisions below are historical, not alternatives.

|Purpose|Matching files|
|---|---|
|Fit trial|[Case](Build-files/Slim-P09-case.3mf) · [Gauges](Build-files/Slim-P09-gauges.3mf) · [Collars](Build-files/Slim-P09-collars.3mf) · [Switch map and instructions](mechanical/P09/)|
|JLCPCB pricing only|[Board ZIP](Build-files/Slim-E07-bare-PCB.zip) · [SMT BOM](Build-files/E07-JLC-quote/both-BOM.csv) · [CPL](Build-files/E07-JLC-quote/both-CPL.csv) · [Exclusions and via fill](Build-files/E07-JLC-quote/)|
|Engineering|[KiCad, checks and simulation](electronics/E07/) · Nominal audio B; system not rated|

## Archive

**E06 review only. No assembly release.** [Current design and faults](electronics/E06/). P07 lacks switch hardware.

## Previous revisions

# Safety boundary

E05/P07 is an **unpowered fit study**, not a released lithium product. Keep F1 open. No USB, live cells, real valves in plastic gauges or headphones. F1 does not isolate USB. Do not use unidentified storage cells. Require qualified independent lithium and thermal review and [all E05 gates](electronics/E05/) before powered use.


[Older revision E03](electronics/E03/) · [P05](mechanical/P05/) — protected-cell study only.

## Earlier revisions

P01, P02 and P03 are inert shape studies. Neither E01 nor E02 is approved for fabrication, powering, charging or listening. [Open issues and bench prerequisites](BUILD.md). Use only the printed gauges, with no energy source. Keep all loose pieces away from children. Do not fit glass in the rigid printed saddles. No real holder, contacts, strain relief, latches, validated thermal material or electrical insulation system is provided.

E02, like E01, expects a keyed protected pack with a temperature sensor. An unknown stored 18650 is not that pack. Never adapt any bay to charge a loose cell or bypass its mechanical blocker. A future design requires known cell chemistry, ratings and condition, qualified contacts, reverse-insertion protection, short/overcurrent and over/undervoltage protection, positive retention, temperature sensing at the cell, charger and shutdown verification. Qualified independent Li-ion and thermal review is required before battery use.

Use a current-limited battery simulator and dummy loads for future qualified engineering validation. Resolve relay timing, both polarities of DC, contact failure, abrupt rail collapse, repeated faults and insertion transients before any headphone testing. Do not fault-test with a live lithium cell. No fabrication or listening approval is implied by these files.