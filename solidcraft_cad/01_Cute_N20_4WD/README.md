# Design 1 — Fully Enclosed Rugged 4WD Robotic Rover (`01_Cute_N20_4WD`)

Complete, editable, manufacturable **SolidCraft 0.64.0** CAD model of **Design 1** (`cute_rover_assembly.scasm` + 19 parametric `parts/*.scprt` files, native ISO A2 1:1 dimensioned drawing, STEP/STL exports, and 10 hardware-GPU views).

- **Single Configuration (Zero LiDAR):** All LiDAR platforms, risers, cable ports, and mounting holes have been completely removed. Retains only the central recessed front camera (behind a `2 mm` clear protective window) and two recessed left/right front-bumper ultrasonic sensors (`Y = ±26.5 mm`).
- **Preserved 4WD Drivetrain:** Exact `104.0 mm` wheelbase, `127.0 mm` track width, `Ø50.0 × 16.0 mm` rugged wheels, `12.0 mm` flush ground clearance, and N20 motor positions preserved unchanged.
- **Anycubic Kobra X Ready (`260 × 260 × 260 mm`):** Divided into `16` practical printable components in **PETG**, **ASA**, and **TPU 95A** (largest part `154.0 × 107.0 × 39.8 mm`, `16 / 16` STLs bed-oriented at `Z_min = 0.000 mm` with zero overhang supports).

---

## Opening in SolidCraft on macOS

```bash
open -a SolidCraft /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/01_Cute_N20_4WD/cute_rover_assembly.scasm
```
*(If an older version of `cute_rover_assembly.scasm` is open in `SolidCraft.app`, close that tab with `Cmd + W` without saving and re-open `cute_rover_assembly.scasm` so SolidCraft loads Design 1 from disk.)*

### Interactive Views & Mechanisms Inside SolidCraft
- **Exploded Panels View:** **Exploded Views → Exploded Assembly** separates the removable upper body shell, top battery hatch, clear camera window, left/right dust-baffled side service panels, rear maintenance panel, front/rear TPU bumpers, internal electronics ring-deck, battery platform, and 4WD drivetrain.
- **Motion Studies:** `WheelRotation360` (`360°` tyre clearance check against all enclosed panels) and `TopBatteryReplacement` (vertical battery swap through the central top hatch without removing the upper body shell).
- **2D Dimensioned Drawing:** Embedded ISO A2 **General Arrangement** sheet (`drawings/design1_enclosed_rover_GA_drawing.pdf`).
- **Assembly & Fastening Spec:** See `ASSEMBLY_AND_FASTENING_SPECIFICATION.md`.
