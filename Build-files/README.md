# JAN6418 Slim · E07 board / P09 enclosure

Simão Lopes’s original JAN6418 headphone amplifier, developed further with AI assistance.

**Print for unpowered fit only. Do not order the board, assemble, charge or listen.** The [protection study](../electronics/E07/PILOT.md) shows the new physical break suppresses the stuck-reed fault only with sufficient opening time. Timing is not physically verified. Leave F1 open. No cell or USB. Earlier revisions below are historical, not alternatives.

|Purpose|Matching files|
|---|---|
|Fit trial|[Case](../Build-files/Slim-P09-case.3mf) · [Gauges](../Build-files/Slim-P09-gauges.3mf) · [Collars](../Build-files/Slim-P09-collars.3mf) · [Switch map and instructions](../mechanical/P09/)|
|JLCPCB pricing only|[Board ZIP](../Build-files/Slim-E07-bare-PCB.zip) · [SMT BOM](../Build-files/E07-JLC-quote/both-BOM.csv) · [CPL](../Build-files/E07-JLC-quote/both-CPL.csv) · [Exclusions and via fill](../Build-files/E07-JLC-quote/)|
|Engineering|[KiCad, checks and simulation](../electronics/E07/) · Nominal audio B; system not rated|

### E07 upload alternative · bare PCB only

If the original stalls, try [JAN6418E07.zip](JAN6418E07.zip) alone. Fresh KiCad 10.0.8 export with aperture macros disabled and short Protel names. Same board, absolute origin and drill commands. No paste or assembly files. Gerbonara detected nine graphics and 233 plated / five nonplated drill features; G90 placement warning and expected absent paste. Front and back reviewed in Chromium, not GerbView or vendor CAM. Check 142 × 52 mm, GTL/G1/G2/GBL, four circular GM1 cutouts and ten plated slots. [U7 fill and cap requirements](E07-JLC-quote/#design-review-not-factory-instructions) unchanged. No vendor upload or power approval.

## Archive

# E06 · review only

[DFM ZIP](Slim-E06-bare-PCB.zip) · [Quote inputs](E06-JLC-quote/) · [Test record](../electronics/E06/). No order. Four layers, same process and U7 via fill requirements as E05 below. Gerbonara imported 9 graphic layers, 233 plated features and 5 NPTH with G90 header warnings. Four routed screw circles on GM1. Do not mix revisions. P07 lacks SW2/SW3.

## Archive

# Slim · E05 / P07

[Board ZIP](Slim-E05-bare-PCB.zip) · [Flexible collar trial](Slim-P07-collars.3mf) · [Case 3MF](Slim-P07-case.3mf) · [Gauge 3MF](Slim-P07-gauges.3mf) · [Test report](../electronics/E05/) · [Fit instructions](../mechanical/P07/)

**Quote / DFM only.** Do not order or power. F1 open. Use the E05 ZIP alone for board review, not E02 or E03. Single rectangular 142 × 52 mm, proposed FR-4 1.6 mm, four layers GTL / G1 / G2 / GBL, 1 oz outer and 0.5 oz inner, ENIG, mask and silk both sides. GM1 outline centerline **including four Ø2.4 mm nonplated internal routed screw cutouts, additional to the five NPTH drills**, separate absolute metric PTH and NPTH. No paste or assembly order. Confirm shop stack and tolerances.

CAM: preserve ten plated G85 slots and five NPTH (two USB, three holder). Four Ø0.20 mm plated thermal holes in U7 exposed pad, PTH tool T1 tagged component drills, require explicit resin fill, planarization and copper cap. Confirm POFV with fabricator; never fill ordinary leads. KiCad 10.0.8 export, doubled CR normalized, ZIP CRC checked. Gerbonara imported nine graphic layers, 226 plated features and five NPTH, with G90 header-position warnings. Confirm drill alignment in shop preview. No submission made.


[Older revision E03](../electronics/E03/) · [P05](../mechanical/P05/) — protected-cell study only.

## Archive · older revisions, not interchangeable

**[P04 click-in cradle trial](Slim-P04-cradle-trial.3mf)** · [Instructions](../mechanical/P04/). Tool-free sliding door and snap seats for a keyed plastic dummy only. Not a powered battery holder. P03 remains available below.

Use **Download raw file** on GitHub. Do not send the whole repository or the E01 plots. E02 and P03 correspond to source commit `259875d`. No board or case geometry changed in this packaging step.

| File | Destination | What it contains |
|---|---|---|
| [Slim-E02-bare-PCB.zip](Slim-E02-bare-PCB.zip) | JLCPCB / PCBWay PCB quote and DFM | One bare board, four copper layers, two masks, two legends, profile and separate plated and non-plated Excellon drills. No stencil or assembly. |
| [Slim-P03-case.3mf](Slim-P03-case.3mf) | Slicer | Lower, upper, hatch, two horizontal dummy saddles |
| [Slim-P03-gauges.3mf](Slim-P03-gauges.3mf) | Optional second plate | PCB outline, notched dummy pack and four collar sizing samples |

## Bare PCB settings and note for CAM

Upload the **ZIP unchanged** for a prototype quote only. Suggested settings: single design, FR-4, four layers, 1.60 mm finished thickness, 1 oz outer / 0.5 oz inner proposed, ENIG, green mask and white silk both sides. Confirm the shop's layer stack, inner corner radius and through-hole process. Do not accept two layers or panelization as separate designs. [JLCPCB capabilities](https://jlcpcb.com/capabilities/pcb-capabilities) · [Filled and capped vias](https://jlcpcb.com/help/article/via-in-pad-pofv-guide).

> L-shaped 142 × 52 mm bounding box; 62 mm full-width section then 80 × 28 mm tail. Layer order GTL, G1, G2, GBL. GM1 is the routed centerline. Metric absolute drills. Preserve all ten plated G85 slots (four 0.60 mm USB shell slots and six 1.00 mm audio jack slots), and two Ø0.65 mm nonplated USB locating holes. **Four Ø0.20 mm plated thermal holes inside U7 exposed pad require resin fill, planarization and copper cap (POFV)**. They are tool T1 in the plated file, marked ComponentDrill, NOT regular open component holes. Centers X 288.41/289.59, Y −55.41/−56.59 mm in file coordinates. Confirm explicit handling; do not close ordinary component bores or slots. Contact designer before modifying the data.

Check the preview against both images. Stop if the holes are misregistered, slots are missing, the layer order is wrong or the shop cannot confirm U7 treatment. Four-layer POFV may cost extra. No files have been submitted or approved by a board shop.

![Top reconstructed from CAM](top.png)
![Bottom reconstructed from CAM](bottom.png)

KiCad 10.0.8 fresh export matched all 11 archived files except timestamp comments. Saved/refilled DRC with schematic parity: no reported violations, opens or mismatches under project rules. Gerbonara read nine artwork layers, 219 plated features including slots and two NPTH. G90 placement and RoundRect parameter warnings occurred. Paste omitted intentionally. GerbView loaded the layer list but its canvas capture was blank; images here are Gerbonara previews, not vendor CAM proof. Independent CAM confirmation remains required.

## Case plate

Generic 3MF, millimetres, no printer/material preset or G-code. Five separate objects fit within 180 × 180 mm nominal; check actual bed exclusions and brim. Import as separate objects, retain orientation and scale at 100%. Upper exterior faces down: **enable supports under the roof surrounding the raised spine** and inspect the first layers, slots and screw holes. Trial 0.4 mm nozzle / 0.20 mm layers. For the optional plate, print the collars separately if using flexible material. [Assembly and trial hardware](../mechanical/P03/README.md).

`uv run Build-files/plate.py` rebuilds from the P03 STLs and checks spacing, units, geometry and volume after reimport. lib3mf strict read passed; OrcaSlicer 2.4.0-beta reported all five case objects and six gauges manifold. Not physically printed. This is the **unpowered fit case**; its bay deliberately blocks a real cell. No live battery, glass or energized electronics.

**Release status:** formatted for CAM intake and fit printing, not a production or listening release. Resolve [power-loss and pack tests](../BUILD.md), actual connector fit and independent lithium/thermal review before powered use.