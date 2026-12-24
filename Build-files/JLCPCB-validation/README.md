# JLCPCB live upload validation — E07 and E08

Verified 2026-12-24 UTC using the actual published archives, uploaded independently to https://jlcpcb.com/quote in fresh browser pages. No login, cart submission, purchase, or manufacturing approval. Archives were not modified.

|Archive|JLCPCB automatic recognition|Preview|Result|
|---|---|---|---|
|[JAN6418E08-2L.zip](../JAN6418E08-2L.zip)|2 layers, 52 × 142 mm|Front and back rendered|Upload/recognition PASS|
|[JAN6418E07.zip](../JAN6418E07.zip)|4 layers, 52 × 142 mm|Front and back rendered|Upload/recognition PASS|

The dimension inputs were 142 × 52 mm for both. Both reached a calculated price and an enabled Save to Cart button. We deliberately did not click it. No reproduction of the reported 96% stall in these runs. This does not establish why a previous attempt stalled.

## Evidence

- [E08 screenshot](E08-2L.png) / [page text](E08-2L.txt)
- [E07 screenshot](E07.png) / [page text](E07.txt)

Screenshots show the vendor-rendered previews, automatic layer detection, dimensions and quotation page. Displayed prices are transient default quotation settings, not an approved configuration, assembly quotation or landed cost.

## Exact tested files — SHA-256

```
4cd0efc133a9f74405732d85338371f1dadc954a3b3636df2cebbbe3eae92e0c  JAN6418E07.zip
c8f6fe3b6b94c06b047d1d720de0e7e1c1371e42159375811b439be659fdd598  JAN6418E08-2L.zip
```

## Raw-file inspection

Both ZIP CRC checks passed. Both are flat archives, with bare-board artwork and separate, nonempty metric decimal PTH/NPTH Excellon files. E07 has GTL, G1, G2, GBL copper; E08 has GTL and GBL only. E07 G1/G2 identify Copper,L2,Inr and Copper,L3,Inr, respectively, and FilePolarity,Positive. Both GM1 files identify Profile,NP. JLCPCB recognized them without extension changes. The exports use extended Gerber with no aperture macros; X2-style metadata is in comments. No need was demonstrated to rename inner layers, rename the outline, merge drills, or alter drill headers.

JLCPCB's [naming documentation](https://jlcpcb.com/help/article/suggested-naming-patterns) explicitly accepts GM1/GKO and detects G1/G2 for internal signal layers. Suggested G2L/G3L alternatives do not make the accepted G1/G2 pair defective.

## Boundaries

PASS means actual upload processing, automatic copper-layer count and dimension recognition, front/back preview rendering and quotation calculation. It is not factory engineering acceptance, a complete Gerber-viewer layer-by-layer DFM inspection, approval of assembly centroids/BOM, or electrical/safety certification. Existing U7 thermal-hole process confirmation and powered-use restrictions remain in the revision documentation. Prefer E08 for the economical two-layer prototype; E07 remains a separately preserved four-layer option.
