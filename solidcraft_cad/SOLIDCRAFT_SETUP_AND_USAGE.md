# SolidCraft Setup & Usage Reference (macOS & Linux)

Quick reference for launching and inspecting the native parametric **SolidCraft 0.64.0** CAD models on macOS (`/Applications/SolidCraft.app`) and Ubuntu Linux.

---

## 1. Opening the Rover Designs on macOS

SolidCraft is installed at `/Applications/SolidCraft.app` (CLI binary: `/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli`).

### From macOS Terminal
```bash
# Car 1 — Redesigned Semi-Open Modular 4WD N20 Rover (174.0 x 143.0 x 94.5 mm, 43 bodies)
open -a SolidCraft /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/01_Cute_N20_4WD/cute_rover_assembly.scasm

# Car 1 — Original v1 Cute N20 Baseline (preserved backup)
open -a SolidCraft /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/01_Cute_N20_4WD/baseline_v1_original/cute_rover_assembly.scasm

# Car 2 — Rugged 37D 4WD Rover (360.0 x 322.0 x 190.0 mm, 36 bodies)
open -a SolidCraft /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/02_Rugged_37D_Future_Proof/rugged_rover_assembly.scasm
```

### From Inside SolidCraft.app
1. Launch **SolidCraft** (`Cmd + Space` → `SolidCraft`).
2. *(If an older copy of `cute_rover_assembly.scasm` is already open in a tab, close that tab with `Cmd + W` without saving so SolidCraft reloads the updated parts and assembly from disk.)*
3. Press **`Cmd + O`** (**File → Open**) and choose:
   - `solidcraft_cad/01_Cute_N20_4WD/cute_rover_assembly.scasm` (or `modular_n20_rover_assembly.scasm`, or any part in `01_Cute_N20_4WD/parts/*.scprt`)
   - `solidcraft_cad/02_Rugged_37D_Future_Proof/rugged_rover_assembly.scasm` (or any part in `02_Rugged_37D_Future_Proof/parts/*.scprt`)

---

## 2. Quick Things to Inspect in Car 1 (`01_Cute_N20_4WD`)

- **Exploded View:** Go to **Exploded Views → Exploded Assembly** to toggle separation of all 11 replaceable modular assemblies.
- **Dimensioned 2D Engineering Drawing:** Switch to the embedded **GA & Envelope Dimensions** sheet (or open `01_Cute_N20_4WD/drawings/modular_n20_rover_GA_drawing.pdf`).
- **Kinematic Joints & Motion Studies:**
  - `Axle_FL..RR` (`revolute` wheel joints + left/right skid-steer `motion_link`s; motion study `WheelRotation360`)
  - `Camera_Tilt_Hinge` (`revolute` adjustable camera bracket `-25°..+35°`; motion study `CameraTiltSweep`)
  - `Battery_Drawer_Slide` (`slider` rear-extractable 3S battery sled `0..+72 mm`; motion study `BatteryDrawerExtraction`)
- **Edit Parametric Dimensions:** Open any `parts/*.scprt` file and go to **Modify → Change Parameters** (`CHASSIS_L`, `CHASSIS_W`, `WHEELBASE`, `WHEEL_D`, `N20_GBOX_L`, `N20_CAN_L`, `BATT_CAV_L`, `BATT_CAV_W`, `BMS_PH_L`, `C3_PCB_L`, `US_PITCH`, `SLOT_R_OUT`, etc.).

---

## 3. Rebuilding & Re-Validating from Python Scripts

```bash
python3 /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/build_car1_cute.py
python3 /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/build_car2_rugged.py
```

### Related Engineering Specifications (Car 1 Redesign)
- `solidcraft_cad/01_Cute_N20_4WD/COMPONENT_MOUNTING_SPECIFICATION.md`
- `solidcraft_cad/01_Cute_N20_4WD/ENGINEERING_CHANGES_REPORT.md`
- `solidcraft_cad/01_Cute_N20_4WD/KNOWN_LIMITATIONS_AND_PENDING_DIMENSIONS.md`
