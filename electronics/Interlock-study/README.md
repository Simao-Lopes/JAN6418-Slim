# Cell isolation | experiment only, not implemented in E05 or P07

**No assembly release.** [E05 fault evidence](../E05/simulation/recontact.csv) · [Experiment](hatch.py) · [Results](hatch.csv)

Q9 can sustain PRE after cell removal. Trial two opposed P-channel FETs with common sources, a gate return to that junction, a 100 kΩ PRE discharge path and two independent normally open lid contacts in series in the Q10 gate-drive path. A closed hatch permits gate pull-down only with positive PRE. This requires new board and mechanical interfaces. The approved shell has no such switches. No changes to the released-for-review geometry.

ngspice 46, generic level-1 devices, 10 µF reservoir, contact model and gate capacitors as in the deck. Assumes isolation commanded 10 ms before contact loss, 1 ms gap, re-enable 10 ms after insertion. Not ordinary contact bounce. Sweep two gate thresholds, two bias sources, three next-cell voltages, three contact states. Peak and integral include capacitive current. These are comparison screens, not safe limits.

|Stuck switches|Worst reverse peak|Worst reverse magnitude after 10 µs|Absolute charge max|
|---|---:|---:|---:|
|0 or 1|0.270 A rounded up|42.22 µA|0.677 µC|
|2 or common actuator failure|21.71 A|1.85 A|111.09 µC|

Forward peak with both switches operating: 1.77 A. The 100 µA post-edge screening assertion is not a cell or semiconductor specification. **Reject common failure as unresolved.** A mis-seated cell can also bounce with lid closed. No manufacturer MOSFET SOA, low-side isolation, charger behavior, cell chemistry, contact wear, switch timing, thermal trip or mechanical validation here. Require independent physical prevention of reversed contact or demonstrated fault-tolerant isolation. Keep F1 open, no power or live cell testing. Independent lithium and hearing protection review required.

Run `python -B hatch.py /path/to/ngspice.dll` with NumPy and sibling E05 simulation adapter. The simulation does not modify KiCad or CAM. System rating: withheld.
