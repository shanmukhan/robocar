# Native Parametric SolidCraft CAD Models — Robotics Rover Suite

This directory contains complete, editable, feature-based **SolidCraft 0.64.0** mechanical CAD projects (`*.scprt` parametric parts, `*.scasm` kinematically constrained assemblies, native ISO A2 2D engineering drawings, STEP/STL manufacturing exports, hardware-GPU technical views, and automated SMLib B-Rep/kinematic validation reports):

1. **Design 1 — Fully Enclosed Rugged 4WD Robotic Rover (`01_Cute_N20_4WD/`)**:
   - Compact, low-profile, fully enclosed `180.0 × 143.0 × 72.0 mm` industrial inspection rover (`12.0 mm` flush static ground clearance, `104.0 mm` preserved wheelbase, `127.0 mm` preserved track width, `Ø50 × 16 mm` rugged wheels, `19` `.scprt` files, `32` assembled B-Rep bodies, `112 / 112` sketches `dof = 0`).
   - **Zero LiDAR:** All LiDAR mounts and roof holes are completely eliminated; retains only the central recessed front camera (behind a `2 mm` clear protective polycarbonate window) and two recessed left/right front-bumper ultrasonic sensors (`Y = ±26.5 mm`).
   - **Serviceable Enclosed Architecture:** Ribbed matte-graphite PETG lower hull, angular faceted ASA upper body shell, flush quick-release top battery hatch (enabling top battery replacement without dismantling the rover), dust-baffled removable left/right ASA side service panels, removable rear maintenance cover with recessed protected power-switch & charging shrouds, and energy-absorbing TPU 95A front/rear bumpers.
   - **Anycubic Kobra X (`260 × 260 × 260 mm`) Ready:** Largest component `154.0 × 107.0 × 39.8 mm`; all `16` printable STLs oriented flat at `Z_min = 0.000 mm` with zero overhang supports.
   - *(Preserved original v1 baseline archived at `01_Cute_N20_4WD/baseline_v1_original/`.)*
2. **Car 2 — Rugged 37D 4WD Rover (`02_Rugged_37D_Future_Proof/`)**:
   - Heavy-duty `360.0 × 322.0 × 190.0 mm` 37D encoder 4WD rover (`18` `.scprt` parts, `36` assembled B-Rep bodies).

---

## Opening in SolidCraft on macOS

```bash
open -a SolidCraft /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/01_Cute_N20_4WD/cute_rover_assembly.scasm
```
*(If an earlier copy of `cute_rover_assembly.scasm` is already open in a SolidCraft tab, close that tab with `Cmd + W` without saving and re-open `cute_rover_assembly.scasm` so SolidCraft loads Design 1 from disk.)*

### Deterministic Rebuild Command
```bash
python3 /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/build_car1_cute.py
```
