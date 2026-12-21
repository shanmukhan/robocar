# SolidCraft Parametric CAD Engineering & Validation Report

**Primary Deliverable:** **Design 1 — Fully Enclosed Rugged 4WD Robotic Rover** (`solidcraft_cad/01_Cute_N20_4WD/cute_rover_assembly.scasm`)  
**CAD Kernel:** SolidCraft `0.64.0` (Pure-Rust SMLib Exact B-Rep Kernel, Apple Metal / Vulkan PBR Renderer, ISO 128 2D Drawing Engine)  
**Target Printer:** **Anycubic Kobra X (`260 × 260 × 260 mm`)** — PETG structure, ASA exterior panels, TPU 95A tyres & bumpers.

---

## Automated SMLib B-Rep, Kinematic & Manufacturing Validation Summary (`Design 1`)

| Validation Gate | Verified Measurement | Status |
|---|---|---|
| **2D Sketch Constraint Solve** | **`112 / 112` sketches `dof = 0`** across `19` `.scprt` models (`0` timeline errors) | **PASS** |
| **Assembled Closed B-Rep Solids** | **`32` closed manifold solids** (`18` linked components, `100%` synced links) | **PASS** |
| **LiDAR Removal Audit** | **`0` LiDAR parts, `0` roof cable ports, `0` roof LiDAR holes** (`72.0 mm` low-profile roof) | **PASS** |
| **Preserved 4WD Drivetrain** | `104.0 mm` wheelbase, `127.0 mm` track, `Ø50 × 16 mm` wheels, `12.0 mm` flush clearance, exact N20 mounts | **PASS** |
| **Static All-Pairs B-Rep Interference** | **`0` overlaps (`0.000 mm³`, `0` unchecked pairs)** | **PASS** |
| **Dynamic `360°` Wheel Rotation Sweep** | **`clear = true`** (`24` steps against lower hull, upper shell skirts, side panels & bumpers) | **PASS** |
| **Top Battery Quick-Access Sweep** | **`clear = true`** (`TopBatteryReplacement`: hatch lifts & battery extracts vertically without removing upper shell) | **PASS** |
| **Anycubic Kobra X (`260³ mm`) Fit** | Max single part **`154.0 × 107.0 × 39.8 mm`** (`< 60%` of bed); **`16 / 16` STLs flat at `Z_min = 0.000 mm` (`0` supports)** | **PASS** |
| **Low Centre of Gravity & Stability** | **CoG `[−2.02, −0.14, +19.58] mm`** (`31.58 mm` above ground); **`49.98 mm` stability margin** | **PASS** |
| **Interoperability Exports** | `20 / 20` ISO-10303-21 `MANIFOLD_SOLID_BREP` STEP files + `17` watertight STLs + ISO A2 1:1 GA PDF/SVG/PNG | **PASS** |
