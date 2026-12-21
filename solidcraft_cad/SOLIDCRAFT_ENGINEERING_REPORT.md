# SolidCraft Parametric CAD Engineering Report & Technical Validation

**CAD Kernel & Engine:** SolidCraft `0.64.0` (Pure-Rust SMLib Exact B-Rep Kernel, Built-in Streamable HTTP MCP Server, Apple Metal / Vulkan PBR Renderer, Native ISO 128 2D Engineering Drawing Engine)  
**Units:** Millimetres (`mm`), cubic millimetres (`mm³`), grams (`g`)  
**Machine-Generated Validation Telemetry:**
- Car 1 (Redesigned Semi-Open Modular 4WD N20 Rover): `solidcraft_cad/01_Cute_N20_4WD/validation/validation_report.json`
- Car 1 Detailed Specs:
  - `solidcraft_cad/01_Cute_N20_4WD/COMPONENT_MOUNTING_SPECIFICATION.md`
  - `solidcraft_cad/01_Cute_N20_4WD/ENGINEERING_CHANGES_REPORT.md`
  - `solidcraft_cad/01_Cute_N20_4WD/KNOWN_LIMITATIONS_AND_PENDING_DIMENSIONS.md`
- Car 1 Preserved v1 Baseline: `solidcraft_cad/01_Cute_N20_4WD/baseline_v1_original/validation/validation_report.json`
- Car 2 (Rugged 37D 4WD Rover): `solidcraft_cad/02_Rugged_37D_Future_Proof/validation/validation_report.json`

---

## 1. Automated SolidCraft SMLib B-Rep & Kinematic Validation Summary

| Validation Gate | Tool / Method | Car 1 — Semi-Open Modular N20 (`01_Cute_N20_4WD`) | Car 2 — Rugged 37D (`02_Rugged_37D_Future_Proof`) | Status |
|---|---|---|---|---|
| **2D Sketch Constraint Solve** | `sketch.solve` (`dof == 0`) | **`96 / 96` sketches `dof = 0`** | `73 / 73` sketches `dof = 0` | **PASS** |
| **Unique `.scprt` / Placed Solids** | `document.inspect` / `measure` | **`22` `.scprt` / `43` closed B-Rep solids** | `18` `.scprt` / `36` closed B-Rep solids | **PASS** |
| **Static B-Rep Interference** | `inspect.interference` (SMLib exact boolean) | **`0` overlaps** (`61` candidate pairs, `0` unchecked) | `0` overlaps (`54` candidate pairs, `0` unchecked) | **PASS** |
| **Kinematic Assembly Solve** | `joint.list` | **`42` joints, `2` links, `0` conflicts, `0` floating** | `35` joints, `2` links, `0` conflicts, `0` floating | **PASS** |
| **Dynamic 360° Wheel Sweep** | `motion.study` + `motion.interference` | **`clear = true`, `truncated = false`** (24 steps) | `clear = true`, `truncated = false` (24 steps) | **PASS** |
| **Camera Tilt Kinematic Sweep** | `CameraTiltSweep` (`−25° → +35°`) | **`clear = true`, `truncated = false`** (12 steps) | Fixed upright bracket | **PASS** |
| **Rear Battery Drawer Extraction** | `BatteryDrawerExtraction` (`0 → +72 mm`) | **`clear = true`, `truncated = false`** (12 steps) | Top-load between-rails cradle | **PASS** |
| **Centre of Gravity & Stability** | `assembly.mass_properties` + `assembly.stability` | **CoG `[+0.37, +0.07, +21.35] mm`**, **`51.63 mm` margin** | `stable = true`, `114.13 mm` CoM margin | **PASS** |
| **Parametric Rebuild Tests** | MCP `check_parameters` | **`5 / 5` parts rebuilt cleanly (`0` errors)** | `side_rail` `RAIL_L: 330 → 350 mm` (`0` errors) | **PASS** |
| **Native 2D Engineering Drawings** | `drawing.create` + `drawing.export` | **ISO A2 1:1 GA + ISO A3 Lower Chassis (`.pdf/.svg/.dxf/.png`)** | Orthographic GPU technical views | **PASS** |
| **STEP & Bed-Oriented STL Exports** | `file.export` (`lay_on_print_faces: true`) | **`23` STEP + `20 / 20` printable STLs at `Z_min = 0.000 mm`** | `19` STEP + `17 / 17` printable STLs at `Z_min = 0.000 mm` | **PASS** |

---

## 2. Side-by-Side Vehicle Comparison

| Criterion | Car 1 — Semi-Open Modular N20 (`01_Cute_N20_4WD`) | Car 2 — Rugged 37D (`02_Rugged_37D_Future_Proof`) |
|---|---|---|
| **Overall Envelope (`L × W × H`)** | `174.0 × 143.0 × 94.5 mm` (`80.5 mm` w/o LiDAR plate) | `360.0 × 322.0 × 190.0 mm` |
| **Chassis & Wheelbase** | Preserved `150 × 105 × 4 mm` PETG lower plate, `104.0 mm` wheelbase, `127.0 mm` track | `330 × 242 × 24 mm` aluminium ladder frame, `230.0 mm` wheelbase, `290.0 mm` track |
| **Ground Clearance & Wheels** | `12.0 mm` flush clearance, `Ø50 × 16 mm` 12-lug wheels, positive 3 mm D-bore hubs | `24.0 mm` clearance, `Ø100 × 32 mm` 18-lug wheels, 6 mm D-bore hubs |
| **Drivetrain** | 4 × 12V N20 geared motors in configurable gusseted brackets with front gearbox datum stop | 4 × 37D 12V encoder gearmotors on `Ø31 mm` hex PCD 6 mm L-brackets |
| **Battery & Protection** | Rear slide-out drawer (`76 × 36 mm` cavity, 3S placeholder) + isolated right-bay 3S BMS plate | Central `200 × 80 mm` cradle between aluminium rails |
| **Electronics & Power** | Removable ESP32-C3 Mini cradle (rear USB-C + RF cutout), dual ventilated driver bays, buck/fuse zone, rear KCD11 switch, semi-open upper cover with `BOOT/RST` window | Raspberry Pi 5 carrier + ESP32-S3 carrier + side H-bridge bays |
| **Sensors & Armor** | Vibration-isolated `−25°..+35°` tilt camera, `26 mm`-pitch ultrasonic (front + opt rear), removable `86 × 86 mm` 360° LiDAR plate, crush-cell front/rear bumpers & side rock-sliders | Fixed front camera, 3-zone ToF bumper bar, `70 mm` LiDAR mast + `110 × 110 mm` top plate, front/rear bumpers & side panels |
| **Mass** | `447.6 g` printed structure (`634.2 g` w/ N20 motors & 3S battery placeholder) | `6,244.8 g` structure + 37D motors (aluminium frame) |
