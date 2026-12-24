# E08 · SMT quote only

Use [two-layer Gerbers](../JAN6418E08-2L.zip) and [both-BOM](both-BOM.csv) + [both-CPL](both-CPL.csv) for 68 top and 73 bottom placements. **Two assembly sides, two copper layers.** Compare `top` for top-only assembly. `plus-USB` adds mixed-mount J3 for manual matching. Never mix pairs. No vendor pricing or stock confirmed.

`python prepare.py` regenerates from E08. [Review](Review.csv) and [exclusions](Excluded.csv). Paste-reference comparison against both-CPL: J3 on top and F1 underneath are the only extras in the unfiltered KiCad paste export. Suppress both for the standard quote stencil. Keep F1 open in every option. Verify catalog IDs, polarity, rotations, bottom mirroring, stencil and U7 thermal bores with the assembler. [Engineering limits](../../electronics/E08/) apply; not an assembly order.
