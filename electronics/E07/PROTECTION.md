# E07 / P08 · Why the fuse is not a reverse-insertion fix

**Failed common-fault screen. No release.** E07 copper is unchanged. The [P08 lid](../../mechanical/P08/) now has physical seats for the two contacts. Both can still be defeated by one magnetic field. Do not rely on two reeds as independent protection. No measurements were made.

[ngspice 46 deck generator](simulation/fuse_screen.py) · [108 cases](simulation/fuse_screen.csv) · [Pin map](circuit.csv) · [Earlier contact study](simulation/hatch.csv)

Worst reverse results by column, after reconnecting a −4.2 V source in simulation only:

|Opening before removal|Peak at source|Peak after first 10 µs|Integrated I²t, A²s|
|---|---:|---:|---:|
|Both stuck|21.94 A|2.50 A|0.001353|
|50 µs|0.329 A|42.2 µA|1.83e−9|
|1 ms|0.271 A|42.3 µA|1.25e−9|

The 50 µs case is not a minimum safe opening time. Generic MOS thresholds 0.55/1.1 V, 20/100/250 mΩ source, 10 mΩ contact, 30 mΩ fuse, retained 4.2 V through 10 Ω, 10 µF reservoir, 1 ms gap, incoming −4.2/3/4.2 V. Integrates incoming source current from 12 to 28 ms, including displacement current. The earlier 24.68 A result used different series resistance. Neither is a measured peak or worst-case bound. No U7/U14 dynamics, low-side isolation, wiring inductance, contact chatter, thermal or fuse arc model. Reproduce from E07 with NumPy and `python simulation/fuse_screen.py PATH_TO_NGSPICE_DLL`.

Candidate only: [SCHURTER USF 1206, 3413.0119.22](https://www.schurter.com/en/datasheet/typ_USF_1206.pdf), 2 A, table p.4. The largest reverse integral is below 0.6% of the typical 0.23 A²s melting figure at 8× rated current. This comparison cannot predict clearing. **Leave F1 open; never bridge it.** USB can power SYS separately.

## Release blockers, in order

1. Prevent reverse contact independently of the lid or replace the isolation circuit with a validated bidirectional solution. Check residual BAT bias, stuck contacts, bounce, FET SOA and short interruption with protected laboratory emulators, not a reversed cell. Qualify F1 against prospective fault current and normal startup.
2. Verify BT1 terminal polarity, peg spacing, support and switch travel with real parts and a nonconductive gauge. Validate TH1 coupling, hot/cold charge inhibit, timeout, U14 trip/recovery and residual drain through R104 and gate bias. Require independent lithium safety review.
3. Scope startup, collapse and sustained faults into dummy loads on both channels. The modeled 5.739 mJ collapse event is not a hearing safety criterion. Require qualified review before headphone use.
4. Recheck any changed board and regenerate CAM; confirm U7 filled/capped vias, stencil exclusions, pin 1, polarity, rotations and actual vendor preview. [Quote files](../../Build-files/E07-JLC-quote/) are not assembly approval.
