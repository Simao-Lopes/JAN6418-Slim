# E07 + P09 · Dual stuck-reed correction

**Result: conditional pass in simulation for the original failure. Hold fabrication and power.** [P08 baseline](PROTECTION.md) · [P09 mechanical implementation and wiring](../../mechanical/P09/)

Rather than ask F1 to clear a short pulse, the sliding lid removes a conductor from the Q9/Q11 drive circuit. With SW4 open, R102 pulls RG back to SRC even when both magnetic contacts stay closed. Once a reversed source is present Q10 should remain off when SW4 closes. This corrects the harness, not the PCB netlist. SW4 is not modeled by the board ERC. F1 is still **open in the review BOM**, modeled conducting with 30 mΩ here. Never bridge it.

|Reversed source; both reeds stuck|Peak source current|Maximum after 10 µs|
|---|---:|---:|
|P08, 1 ms swap gap|21.94 A|2.50 A|
|P09, pilot opens 1 ms early, same gap|0.271 A|42.3 µA|
|P09, 1 ms early, 10 µs gap|0.520 A|42.1 µA|
|P09, only 50 µs early, 10 µs gap|16.89 A|3.44 A|
|P09, all contacts stuck, 10 µs gap|22.45 A|2.49 A|

Column maxima, not necessarily the same run. In the matched stuck-reed case the peak fell by a factor of 81. The 108-case [replay](simulation/pilot.csv) uses the original sweep with a separate 20 mΩ per contact switch pair. Zero reed lead means both stuck; SW4 then opens 1 ms before removal. All correct-polarity cases ended with modeled VSG >2.2 V, not a guarantee of RDS(on). The [96 timing cases](simulation/timing.csv) keep both reeds stuck, varying gap, pilot advance, retained bias, source resistance and MOS threshold. Zero pilot advance means stuck, not instantaneous switching. The 1 and 3 ms lead groups stayed below the 50 µA post-transient screening threshold. A late break can still fail badly.

For centered straight extraction of the 65.5 mm dummy, the door edge at −9.4 must travel 7.15 mm to reach the end at −2.25. Even allowing 0.991 mm plunger extension leaves 6.159 mm before this edge is uncovered. That is **not** a bound on electrical separation: sliding inside the holder, contact bounce, impact, access by a tool or flex can invalidate it. Verify the 3 ms mechanical target with an instrumented dummy. No inference of safety for a missing door, loose target, simultaneous bypass, or closed-lid contact fault.

From E07 run `python simulation/pilot.py PATH_TO_NGSPICE_DLL` then `python simulation/timing.py PATH_TO_NGSPICE_DLL` with NumPy and ngspice 46. [Pilot](simulation/pilot.py) · [Timing](simulation/timing.py). Same generic high-side limitations as the [baseline](PROTECTION.md); no charger, low-side protector, inductive, SOA or fuse clearing model. Missing spinit warning did not abort runs. KiCad 10.0.8 rerun on unchanged E07: ERC, saved and refilled DRC, unconnected and parity all zero; Fontconfig warning. Audio classification unchanged, nominal B only. System unrated.

Before release require qualified independent lithium and headphone safety review, actual harness timing and fault instrumentation with protected emulators, fuse coordination, U14 isolation, TH1 retention/charge inhibit, thermal validation, headphone dummy-load transients and assembly checks listed in the baseline. No physical tests, no reverse-cell experiments and no authorization to build.
