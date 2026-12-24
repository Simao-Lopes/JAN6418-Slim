# How the circuit works

[Home](../README.md) · **[Open the full schematic PDF](schematic/Slim-readable.pdf)** · [Editable KiCad drawing](schematic/Slim-readable.kicad_pro)

The original drawing placed almost every component in a label-connected register. This redraw shows the signal flow, feedback loops, supply sections and relay contacts, split into pages you can read separately. It is the **same E08 circuit**, not a new electrical revision.

## Start with the audio

![Left channel schematic](images/left-audio.png)
*Page 5. Open the PDF to zoom without losing detail. Page 6 shows the matching right channel.*

1. **Input and volume.** J1 receives stereo line audio. C3/C6 couple it to the two gangs of RV1. The wipers feed the valve grids through R30/R31.
2. **Valve stage.** U1/U2 are the JAN6418s. The screen grid is tied to the plate. Each plate has a load and a separately bypassed feed; the filament return uses R32/R33. The shared `HEAT` rail is not the voltage directly across each filament.
3. **Driver.** C8/C7 feed the OPA1688 inputs. R5/R6 reference them to `MID`. Each channel uses both op-amp sections, with separate feedback and 2.2 Ω output-sharing resistors.
4. **Output and feedback.** C12/C11 remove the driver DC bias. R36/R37 return feedback from `LAC`/`RAC` to the corresponding valve grid. These are **pre-relay** nodes, not the headphone jack.
5. **Isolation.** K1 either discharges the output through R38/R39 or passes it to K2. K2 adds a second series break before J2. The drawing shows contacts in their unenergized state.

This explains topology, not verified performance or safe fault energy.

## Power in plain language

- **USB-C → U7:** BQ24074 charger/power path. R20/R21 identify the USB-C sink; R22/R23/R24 configure charging/input limit/timer. `BAT` and `SYS` are different nodes.
- **Cell → protection → BAT:** the fixed holder, F1 position, back-to-back MOSFETs, BQ29728 and the lid harness form the cell interface. F1 remains open under the existing engineering hold.
- **SYS → switched VIN:** SW1, the supervisor and latch control Q2. Switching the amplifier off is not equivalent to disconnecting USB charging power.
- **VIN → U4 → RAW:** the boost converter feeds the valve circuitry and relay supply. R11/C10 filter the driver rail `AV`.
- **VIN → U6 → HEAT:** a separate regulator supplies the filaments. R7/R8/C9 form `MID` for the audio drivers.
- **Fault sensing → PERMIT/GATE:** U10/U13 monitor the outputs, U8/U9 supervise startup/rails and U12 remembers an armed fault. These circuits still need physical validation.

## Page map

| PDF page | Subject | Main references |
|---|---|---|
| 1 | Overview and navigation | Signal flow and drawing conventions |
| 2 | USB and charger | J3, U7, charge indicator, current/timer settings |
| 3 | Cell interface | BT1, F1, U14, Q7–Q11, SW2/SW3 pads |
| 4 | Power rails | U4, L1, D1, U6, AV/MID filtering, rail test pads |
| 5 | Left audio | J1, RV1A, U1, U3A/B/C, C12 and feedback |
| 6 | Right audio | RV1B, U2, U5A/B/C, C11 and feedback |
| 7 | Fault sensing | U10/U13 DC and peak windows |
| 8 | Headphone isolation | U8/U9, relay coils and K1/K2 contacts, J2 |
| 9 | Power control and latch | SW1, U11/U12, Q2–Q5 |

## Drawing conventions

- Wires show local connections; matching named ports connect across pages. A junction dot means a connection.
- `NEG` is the cell-side negative terminal. **It is not the protected system ground `GND`.**
- Unit letters split a physical part into readable sections. For example, U3A/U3B are the two amplifiers in U3; U3C shows the power pins. K1A is the coil; K1B/K1C are its two contacts.
- Cross marks denote intentionally unused pins. Values use KiCad notation: `2R2` = 2.2 Ω, `4.7u` = 4.7 µF.
- P09's external SW4 series contact belongs to the [mechanical/harness instructions](../mechanical/P09/README.md), not the PCB netlist. It must not be mistaken for an omitted board part.

[Verification and redraw source](schematic/README.md) · [Original E08 engineering project](../electronics/E08/) · [Safety](../SAFETY.md)
