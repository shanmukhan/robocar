# SolidCraft Setup & Usage Reference (macOS & Linux)

Quick reference for opening and inspecting **Design 1 — Fully Enclosed Rugged 4WD Robotic Rover** in **SolidCraft 0.64.0** (`/Applications/SolidCraft.app` on macOS).

---

## 1. Opening Design 1 in SolidCraft on macOS

```bash
open -a SolidCraft /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/01_Cute_N20_4WD/cute_rover_assembly.scasm
```

> **Important if SolidCraft is already open:** Close any existing tab of `cute_rover_assembly.scasm` (`Cmd + W`, choose *Don't Save*) and press `Cmd + O` to open `solidcraft_cad/01_Cute_N20_4WD/cute_rover_assembly.scasm` fresh from disk.

---

## 2. Inspecting Design 1 Inside SolidCraft

- **Exploded Removable Panels View:** Go to **Exploded Views → Exploded Assembly** to separate the removable upper body shell, top battery hatch, clear camera window, left & right dust-baffled side service panels, rear maintenance panel, front & rear TPU bumpers, internal electronics frame, battery platform, and 4WD drivetrain.
- **Dimensioned 2D Engineering Drawing:** Switch to the embedded **General Arrangement** drawing sheet (or open `01_Cute_N20_4WD/drawings/design1_enclosed_rover_GA_drawing.pdf`).
- **Motion Studies:**
  - `WheelRotation360` — verifies `360°` wheel clearance against all enclosed hull skirts, side panels, and bumpers.
  - `TopBatteryReplacement` — lifts the quick-release top `battery_access_cover` and extracts the central battery vertically without removing the upper body shell.
- **Edit Parametric Dimensions:** Open any `01_Cute_N20_4WD/parts/*.scprt` file → **Modify → Change Parameters**.

---

## 3. Deterministic Rebuild & Validation

```bash
python3 /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/build_car1_cute.py
```

See `solidcraft_cad/01_Cute_N20_4WD/ASSEMBLY_AND_FASTENING_SPECIFICATION.md` for the complete Anycubic Kobra X (`260 × 260 × 260 mm`) print table (PETG / ASA / TPU 95A) and M3 brass heat-set insert fastening schedule.
