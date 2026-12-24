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

# E05 / P07 build record

Start with the [unpowered 1:1 pin and enclosure trial](../../mechanical/P07). See [current PCB, BOM and safety gates](../../electronics/E05) and [downloads](../../Build-files). The E02 wiring and pack procedure below does **not** apply to E05. Do not populate F1, charge, power or listen.


[Older revision E03](../../electronics/E03) · [P05](../../mechanical/P05) — protected-cell study only.

## Archive · E02 / P03

**Only the plastic fit model is ready to try. Do not order the PCB, populate, energize, charge or connect headphones.** This is a staged engineering build record. A clean rules check is not a functional, lithium or hearing-safety test.

## Start now

- [Print the inert P03 kit](../../mechanical/P03/README.md). Check how the long board, front panel, two horizontal tubes and side bay fit. Never put a loose 18650 in this shell.
- Open [Slim-E02](../../electronics/E02/Slim-E02.kicad_pro) in KiCad 10.0.8, or read the [schematic PDF](../../electronics/E02/checks/schematic.pdf). Keep the adjacent local libraries. See [electrical report, simulations and reproduction commands](../../electronics/E02/README.md).
- [BOM](../../electronics/E02/BOM-review.csv) groups 159 references into 66 lines including 11 printed test pads. [Circuit register](../../electronics/E02/circuit.csv) gives every pad net. [Front](../../electronics/E02/checks/assembly-F.png) and [back](../../electronics/E02/checks/assembly-B.png) reference drawings are viewed from their own side. They are not polarity guides. Do not send placements to an assembler without reviewing rotations, origins and tape orientation.

## Before ordering: unresolved design items

|Item|Required evidence or design change|
|---|---|
|Output protection|New K2 and peak detector reduce one modeled 6 V fault from 12 to 6.77 mJ but do not establish safe limits. Forced collapse still reaches 5.74 mJ. Verify both channels with resistive loads, both contacts, both fault polarities, interruption timing and power-cycle resets. See [model and limits](../../electronics/E02).|
|Power|Validate Q2 inrush and backfeed, U11 trip and restart, LOCK after armed fault, low-cell residual drain, boost loop, USB protection, TS limits and closed-case temperature. SW1 off does not isolate charging.|
|Pack|Only a reviewed protected single-cell pack with actual NTC curve and numbered mating drawing. J4 pin 1 BAT+, 2 TS, 3 GND. No loose cells, no hot swapping; P03 bay intentionally obstructed. Verify lead reach, retention, insulation and removal. Independent lithium and thermal review required.|
|Panel control|Use the [E02-only harness definition](../../electronics/E02/SOURCING.md). Check continuity unpowered, insulation, switch access and strain relief with samples.|
|Fit and procurement|Resolve every TBD and verify component heights, tolerance and price to Portugal. Check underside, valve damping and retention, plug and shaft depth on real samples.|
|PCB process|Confirm stack, drills, corner milling, U7 thermal via and stencil process. E01 plots are incompatible. [E02 CAM and P03 plates](../../Build-files) are available. Confirm drill and slot interpretation, U7 fill/cap and shop DFM before ordering.|

## Assembly sequence for a future qualified prototype

1. Independently cross-check all footprints with 1:1 drawings and samples. J1 source and J2 phones: sleeve ground, tip left, ring right. [Alps RK09712200HA drawing](https://tech.alpsalpine.com/cms.media/product_catalog_rv_01_rk097_en_d953249ce7.pdf): check both gangs with a meter **before soldering**. At CCW, wipers 2/5 must approach ground pads 3/6; at CW they must approach 1/4. Revise copper if reversed. Verify shaft, thread and knob engagement.
2. Plan two-sided paste and reflow with the assembler. Inspect U7 exposed pad, pin 1, ground and USB fine pitch under magnification and use inspection appropriate to hidden joints. Check rear U8–U13, Q1, R71 = 12 kΩ and diode orientation. D1 cathode RAW, D2 cathode CHG, [D3](https://www.diodes.com/datasheet/download/1N4148W.pdf) cathode CLAMP, D4 cathode CLAMP2. Do not infer polarity from color on the maps.
3. Fit through-hole parts only after checking fit. Radial capacitor pad 1 positive; C12 positive LSUM, C11 positive RSUM, negatives LAC/RAC respectively, not ground. Check K1 A1 RAW, A2 COIL, 11–12 and 21–22 closed at rest, 11–14 and 21–24 open. Check K2 A1 RAW, A2 COIL2 and the same contact states. K1 NO goes to K2 common, not directly to J2. Check rails for shorts and all accessible metal for isolation. Leave glass and pack out.
4. After independent review, a qualified bench setup needs a current-limited battery simulator, dummy filaments, resistive stereo loads, DMM, oscilloscope, signal source, analyzer and temperature probes. No actual pack, headphones or live-cell fault injection. Record limits and abort criteria before powering. Stop on excess current, heat, oscillation, overshoot, chatter or lost isolation.
5. DC checks: TP7 common; TP9 RAW ≈12 V, TP10 AV slightly lower, TP11 MID ≈6 V, TP8 HEAT ≈1.8 V. With 125 Ω dummy filaments between pins 5 and 3 of each valve location, measure TP8 to TP1 and separately TP8 to TP4: ≈1.24 V each, not 1.8 V. No bias trim. Check cold surge independently. TP2/5 are plates; TP3/6 are pre-relay, not protected jack outputs.
6. Only after rail checks and verified support geometry: power down and discharge. Check the lead-one dot and datasheet, support glass horizontally without stressing seals and use compliant restraints. Compare plate bias with the model; check ringing by controlled mechanical excitation. Inspect enclosure clearances with all parts present.
7. On dummy loads capture before K1, between K1/K2 and at J2 during startup, repeated cycling, source removal, insertion, both fault polarities, brownout and recovery. Sweep audio level and frequency into 32/80/300 Ω, including capacitive leads. Measure DC, gain tracking, THD+N, noise, stability, clipping and temperatures in the closed case. Record traces in the [test log](../../bench.csv). Battery and listening tests remain separate independent review decisions.