# Semi-Open Modular 4WD N20 Robotic Rover — Native SolidCraft CAD Project

Complete, editable, manufacturable **SolidCraft 0.64.0** mechanical redesign (`*.scprt` parametric parts, `*.scasm` kinematically constrained assembly, native ISO A2/A3 2D engineering drawings, STEP/STL exports, and 10 hardware-GPU technical views).

- **Preserved Original Baseline:** Lower chassis `150.0 × 105.0 × 4.0 mm` and wheelbase `104.0 mm` (`X = ±52.0 mm`) preserved intact; all original repository files in `01_Cute_N20_4WD/`, `02_Rugged_37D_Future_Proof/`, and `solidcraft_cad/01_*` / `02_*` remain untouched.
- **Overall Rover Envelope:** `174.0 × 143.0 × 94.5 mm` (`80.5 mm` height with modular LiDAR deck removed), **`12.0 mm` flush static ground clearance**, `127.0 mm` track width, `Ø50.0 × 16.0 mm` all-terrain wheels.

---

## Opening in SolidCraft on macOS

### From Terminal
```bash
open -a SolidCraft /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/03_SemiOpen_Modular_N20_Rover/modular_n20_rover_assembly.scasm
```

### Interactive Features Inside SolidCraft
1. **Exploded View:** **Exploded Views → Exploded Assembly** separates all 11 replaceable modular sub-assemblies along coaxial/service vectors.
2. **Live Kinematic Mechanisms (Joints Browser & Motion Studies):**
   - `Axle_FL..RR` + skid-steer `motion_link`s (`WheelRotation360` study)
   - `Camera_Tilt_Hinge` (`-25°` to `+35°` revolute study `CameraTiltSweep`)
   - `Battery_Drawer_Slide` (`0` to `+72 mm` rear slide-out drawer study `BatteryDrawerExtraction`)
3. **2D Dimensioned Engineering Drawing:** Switch to the embedded **GA & Envelope Dimensions** drawing sheet inside `modular_n20_rover_assembly.scasm` (or view `drawings/modular_n20_rover_GA_drawing.pdf`).
4. **Edit Parametric Dimensions:** Open any `parts/*.scprt` file → **Modify → Change Parameters**.

---

## Directory Contents

- `modular_n20_rover_assembly.scasm` — Complete 43-body constrained SolidCraft assembly + embedded ISO A2 drawing
- `parts/*.scprt` — 22 editable parametric SolidCraft part models (`96/96` sketches `dof = 0`)
- `drawings/` — Native ISO A2 GA & ISO A3 Lower Chassis engineering drawings (`.pdf`, `.png`, `.svg`, `.dxf`)
- `renders/` — 10 Apple Metal GPU technical views (isometric, front, rear, left, right, top, exploded, open electronics, lower drivetrain/battery/BMS, rear battery extraction)
- `exports/step/*.step` — 23 ISO-10303-21 B-Rep STEP files (22 parts + complete assembly)
- `exports/stl/*.stl` — 21 watertight STL files (20 printable parts bed-oriented at `Z_min = 0.000 mm` + complete assembly)
- `validation/validation_report.json` — Automated SMLib B-Rep & kinematic validation report
- `COMPONENT_MOUNTING_SPECIFICATION.md` — Fastener, heat-set insert, and PCB mounting specification
- `ENGINEERING_CHANGES_REPORT.md` — Baseline comparison & engineering changes report
- `KNOWN_LIMITATIONS_AND_PENDING_DIMENSIONS.md` — Pending component dimensions & physical test protocol

### Deterministic Rebuild Command
```bash
python3 /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/build_car3_modular_n20.py
```
