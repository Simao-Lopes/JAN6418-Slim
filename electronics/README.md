# Electrical lineage · reference only

The electronics remain in the original repository so there is no second, ambiguous fabrication source. Fixed references below point to commit `b1a58ed8abb33e8a0f96f7c479387f917e9a7bc4` of Audio-Designs. **There is no Slim PCB or approved shopping list yet.**

- [V3 baseline audit](https://github.com/Simao-Lopes/Audio-Designs/tree/b1a58ed8abb33e8a0f96f7c479387f917e9a7bc4/Tubes/Tube%20Headphone%20project%20V3/Review-01-Baseline/) — legacy issues, not a build recommendation.
- [R03 circuit](https://github.com/Simao-Lopes/Audio-Designs/tree/b1a58ed8abb33e8a0f96f7c479387f917e9a7bc4/Tubes/Tube%20Headphone%20project%20V3/Corrective-03-Hybrid/) — tube bias and amplifier development.
- [R04 KiCad, pin register, protection correction and Portugal sourcing snapshot](https://github.com/Simao-Lopes/Audio-Designs/tree/b1a58ed8abb33e8a0f96f7c479387f917e9a7bc4/Tubes/Tube%20Headphone%20project%20V3/Corrective-04-Portable/) · [schematic](https://github.com/Simao-Lopes/Audio-Designs/blob/b1a58ed8abb33e8a0f96f7c479387f917e9a7bc4/Tubes/Tube%20Headphone%20project%20V3/Corrective-04-Portable/checks/schematic.pdf) · [simulation and replay scripts](https://github.com/Simao-Lopes/Audio-Designs/tree/b1a58ed8abb33e8a0f96f7c479387f917e9a7bc4/Tubes/Tube%20Headphone%20project%20V3/Corrective-04-Portable/simulation/). R04 uses the corrected 12 kΩ R71. Not a donor battery circuit for loose cells.

**Signal intent:** stereo line input → dual volume → JAN 6418 pair → OPA1688 current-sharing stages → AC coupling → monitored relay → headphones. USB-C is for power, not a DAC. R04 estimated 0.9985 V RMS per side into 32 Ω at 1 kHz, about 31 mW per channel and 0.887% proxy harmonic distortion. Approximate tube law, ideal supplies, no physical measurements. These are not Slim specifications. R04 abrupt-collapse stress reached 5.78 mJ into 32 Ω before contacts opened. A relay is not a guarantee of listening safety.

## Why the board needs a redesign

R04 measures 96 × 82 mm. P01 reserves a 58 × 48 mm front rectangle and an 80 × 25 mm tail: **4,784 mm² vs 7,872 mm²**, before keepouts. The valves, ports and cell partition constrain it further. The model tests packaging, not whether all parts fit. Do not scale copper or order R04 for this case.

## Gates before a powered prototype

- [ ] Verify actual tube lead forming, polarity and glass envelope against [Raytheon](https://frank.pocnet.net/sheets/084/c/CK6418.pdf). Test soft silicone collars and compliant retention; compare tap responses with dummy loads. [Oatley build background](https://diyaudioprojects.com/Tubes/6418-Tube-Preamp-Headphone-Kit/).
- [ ] Select real controls, cap heights, plugs, holder and fastening datums. Check exact MPN, Portugal stock, MOQ, VAT and landed cost. Keep owner-supplied valves separate. Do not order from historic stock snapshots.
- [ ] Resolve the [cell and output safety gates](../SAFETY.md). Prove fault response with instrumentation before listening.
- [ ] Perform a new placement study, routing, return-path and thermal review. Verify actual STEP bodies, clearance, mating, access, assembly order and tolerances. Retain bottom service instructions and accessible test points.
- [ ] Re-run KiCad ERC, filled-zone DRC and schematic parity under agreed fabrication rules. Re-simulate final netlist and power transients. Record real load, temperature, noise, distortion, channel balance, shutdown and microphonics tests separately.

**Status: Slim unrated.** No Slim fabrication package, certified safety claim or listening clearance.
