# Parts for one E02 · Portugal, 2026-12-23

**Engineering selection, not an order list.** [Reference BOM with lookup links](BOM-review.csv) · [pin register](circuit.csv). Use the 6418s already owned. A search link is not a verified order code. Keep all TBD rows open until the exact package, ratings and price are checked. No purchases made.

## Sourcing checks

Displayed stock at retrieval and EUR net each at the single-piece tier where confirmed. Not reserved. Taxes, lithium delivery, MOQ beyond displayed tiers and shipping not established. No delivered subtotal. No approved drop-ins unless explicitly noted.

|Ref × fitted|Candidate / product page|Stock|Net each|Decision|
|---|---|---:|---:|---|
|U3/U5 ×2|[OPA1688IDR, TME PT](https://www.tme.eu/pt/details/opa1688idr/amplificadores-operacionais-smd/texas-instruments/)|2157|unconfirmed|TME first; second fetch timed out. [DigiKey](https://www.digikey.pt/en/products/detail/texas-instruments/OPA1688IDR/5481842) showed zero, not the smaller DRG package.|
|U6 ×1|[TLV75518PDBVR, TME PT](https://www.tme.eu/pt/details/tlv75518pdbvr/estabilizadores-de-tensao-nao-ajustaveis-ldo/texas-instruments/)|1127|0.37|Same basket as op-amps. DigiKey showed zero.|
|U4 ×1|[TPS61085PWR](https://www.digikey.pt/en/products/detail/texas-instruments/TPS61085PWR/1880908)|3330|2.66|Active; verify compensation|
|L1 ×1|[SRN6045TA-3R3Y](https://www.digikey.pt/en/products/detail/bourns-inc/SRN6045TA-3R3Y/6155103)|18049|0.43|Active; [±30%](https://bourns.com/docs/Product-Datasheets/SRN6045TA.pdf)|
|U10/U13 ×2|[TLV1704AIPWR](https://www.digikey.pt/en/products/detail/texas-instruments/TLV1704AIPWR/5012683)|20628|3.11|Active; open collector|
|U12 ×1|[SN74HCS74PWR](https://www.digikey.pt/en/products/detail/texas-instruments/SN74HCS74PWR/11310636)|13004|0.41|Schmitt inputs required|
|RV1 ×1|[RK09712200HA](https://www.digikey.pt/en/products/detail/alps-alpine/RK09712200HA/21721576)|142|4.36|Active, lower stock; verify taper and rotation before board order|
|C11/12 ×2|[EEU-FM1C152](https://www.digikey.pt/en/products/detail/panasonic-industry/EEU-FM1C152/613729)|19550|1.35|Ø12.5 × 22 max, pitch 5; **P03 spine required**|
|C9/10 ×2|[EEU-FM1E221](https://www.digikey.pt/en/products/detail/panasonic-industry/EEU-FM1E221/613744)|25908|0.53|Ø8 × 13 max; check lead dimensions|
|C5/15/40–43 ×6|[EEU-FR1E101](https://www.digikey.pt/en/products/detail/panasonic-industry/EEU-FR1E101/2433547)|16675|0.44|Active; 25 V, Ø6.3 × 12.7 max, pitch 2.5. Reject discontinued UPJ1C101MED and wrong-pitch EEU-FR1C101.|
|SW1 header ×1|[B2B-PH-K-S](https://www.digikey.pt/en/products/detail/jst-sales-america-inc/B2B-PH-K-S/926611)|252302|0.11|Active; 2 mm PH, not XH|
|External control ×1|[EG1201A](https://digikey.pt/en/products/detail/e-switch/EG1201A/101723)|2214|0.77|200 mA DC, logic feed only|

[Previous sourcing notes](../E01/#portugal--sourcing-snapshot-2026-12-23) are historical only. E02 needs **two** G6K-2P-Y DC12 and **three** TPS3808EG01DBVR, one BQ24074RGTR and two SJ1-3513N. Reconfirm those quantities. Do not mix supervisor suffixes, jack pinouts or relay variants. Recheck Q1/Q3–6 AO3400A, [Q2 AO3401A](https://www.digikey.pt/en/products/detail/alpha-omega-semiconductor-inc/AO3401A/1855773), USB4105-GF-A, J4, D1–4, harness and pack; incomplete or blocked listings are not evidence of stock. For resistors consolidate 0805 1% and 0.1% separately; do not relax R40–47 or the detectors. Select C0G for compensation and feedback. Confirm biased capacitance on X7R parts, especially RAW output filters, timing and detectors; nominal value alone is not sufficient. Pulse-check R11, R38/39, R67/88 and R89.

## Switch harness • E02 only

[EG1201A drawing P040011 C](https://configured-product-images.s3.amazonaws.com/2D/specs/EG1201A.pdf) · [JST PH](https://www.jst-mfg.com/product/pdf/eng/ePH.pdf). Candidate mating parts: one PHR-2 housing, two SPH-002T-P0.5S contacts and two insulated 26 AWG flexible conductors. Verify crimp barrel, insulation, plating and pull force or use matching precrimped leads. Measure route in P03 before cutting; allow a service loop outside the switch travel, charger, vent and pack bay. The panel switch belongs to the lid and the header to the PCB.

|Header|Panel lug|Unpowered check on disconnected harness|
|---|---|---|
|SW1.1 SYS|2 common|Continuity to common only with the unused throw open|
|SW1.2 CONTROL|1 selected throw|Continuity to 1; across the connector closed at ON and open at OFF|
|No wire|3|Insulate individually; never bridge to ground|

Check actual switch position with the meter before labeling. Insulate solder lugs separately. Use the case cutout as a gauge and trial two M2 fasteners with insulating clearance; verify length and hardware before use. SW1 is **not** a battery isolator. Never connect this switch to E01's main current path.

## Battery and mechanical extras

Only the [BAK protected 18650CA-1S-3J candidate](https://www.farnell.com/datasheets/1806910.pdf) is represented dimensionally, not approved for charging. [JST XH](https://www.jst.com/wp-content/uploads/2025/06/eXH.pdf) board cavity assignment: 1 BAT+, 2 TS, 3 GND. An XHP-3 housing and wire colors do not prove cavity order or temperature limits. Require a numbered mating view, sensor curve and independent cell/charger review. No loose-cell conversion or direct soldering. P03 remains blocked. [Case hardware and mock parts](../../mechanical/P03/). Final knob, compliant retainers, wire strain relief, hatch safety and thermal material remain sample-dependent.
