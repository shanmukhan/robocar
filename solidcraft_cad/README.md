# Native Parametric SolidCraft CAD Models — Robotics Rover Suite

This directory contains complete, editable, feature-based **SolidCraft 0.64.0** mechanical CAD projects (`*.scprt` parametric parts, `*.scasm` kinematically constrained assemblies, native ISO A2/A3 2D engineering drawings, STEP/STL manufacturing exports, hardware-GPU technical views, and automated SMLib B-Rep/kinematic validation reports):

1. **Car 1 — Redesigned Semi-Open Modular 4WD N20 Rover (`01_Cute_N20_4WD/`)**:
   - Compact, rugged `174.0 × 143.0 × 94.5 mm` (`150 × 105 × 4 mm` preserved lower chassis, `104 mm` preserved wheelbase, `12.0 mm` flush ground clearance, `Ø50 × 16 mm` all-terrain wheels) semi-open modular 4WD platform (`22` parametric `.scprt` parts, `43` assembled B-Rep bodies, `96/96` sketches `dof = 0`).
   - Features configurable reinforced 12V N20 motor brackets, positive-lock 3 mm D-bore hubs, rear-extractable slide-out 3S battery drawer (`Battery_Drawer_Slide` slider joint), isolated right-bay 3S BMS plate, removable ESP32-C3 Mini carrier (rear USB-C + RF keep-out + cover `BOOT/RST` access), dual ventilated driver bays, rear KCD11 power switch bulkhead, vibration-isolated adjustable-tilt camera (`Camera_Tilt_Hinge` `-25°..+35°`), `26 mm`-pitch ultrasonic bracket (front + optional rear), removable `360°` LiDAR expansion plate, energy-absorbing front/rear bumpers, and protective side rails.
   - *(The original v1 Cute N20 SolidCraft baseline is preserved intact at `01_Cute_N20_4WD/baseline_v1_original/`, and a standalone mirror copy is also available at `03_SemiOpen_Modular_N20_Rover/`.)*
2. **Car 2 — Rugged 37D 4WD Rover (`02_Rugged_37D_Future_Proof/`)**:
   - Heavy-duty `360.0 × 322.0 × 190.0 mm` indoor/outdoor ROS 2 & 360° LiDAR SLAM 4WD rover (`18` parametric `.scprt` parts, `36` assembled B-Rep bodies).

---

## Opening & Editing in SolidCraft (macOS & Linux)

### On macOS (`/Applications/SolidCraft.app`)
```bash
# Car 1 — Redesigned Semi-Open Modular 4WD N20 Rover
open -a SolidCraft /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/01_Cute_N20_4WD/cute_rover_assembly.scasm

# (Or open modular_n20_rover_assembly.scasm — identical assembly)
open -a SolidCraft /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/01_Cute_N20_4WD/modular_n20_rover_assembly.scasm

# Car 2 — Rugged 37D 4WD Rover
open -a SolidCraft /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/02_Rugged_37D_Future_Proof/rugged_rover_assembly.scasm
```
*(Note: If you already had an older tab of `cute_rover_assembly.scasm` open in `SolidCraft.app`, close that tab without saving and re-open `cute_rover_assembly.scasm` so SolidCraft loads the updated files from disk.)*

### Interactive Features Inside SolidCraft
- **Exploded View:** **Exploded Views → Exploded Assembly** separates all replaceable modular sub-assemblies along coaxial/service axes.
- **Live Mechanisms (Car 1):** Drive or play `WheelRotation360` (`Axle_FL..RR`), `CameraTiltSweep` (`Camera_Tilt_Hinge` `-25°..+35°`), and `BatteryDrawerExtraction` (`Battery_Drawer_Slide` `0..+72 mm`).
- **2D Engineering Drawings (Car 1):** View the embedded ISO A2 **GA & Envelope Dimensions** sheet inside `cute_rover_assembly.scasm`, or inspect exported vector PDFs in `01_Cute_N20_4WD/drawings/`.
- **Edit Parametric Dimensions:** Open any `parts/*.scprt` file → **Modify → Change Parameters**.

---

## Reproducing the Parametric Builds & Automated Validation Suites

`sc_builder.py` automatically detects `/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli` on macOS (or `SOLIDCRAFT_CLI` on Linux):

```bash
python3 /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/build_car1_cute.py
python3 /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/build_car2_rugged.py
```
