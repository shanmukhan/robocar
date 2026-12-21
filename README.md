# Complete Rover CAD Pack & Interactive 3D Showcase

Two independent, audited parametric CAD rover designs plus a local interactive Three.js 3D engineering showcase.

1. **`solidcraft_cad/01_Cute_N20_4WD`** — **Design 1: Fully Enclosed Rugged 4WD Robotic Rover** (`180.0 × 143.0 × 72.0 mm` overall; preserved `104 × 127 mm` 12V N20 drivetrain; matte-graphite enclosed PETG/ASA/TPU body for Anycubic Kobra X `260 × 260 × 260 mm`; recessed front camera window + dual L/R bumper ultrasonics; zero LiDAR; 16 support-free printable STLs; 112/112 `dof=0` sketches & 0 B-Rep interferences).
2. **`02_Rugged_37D_Future_Proof`** — 360 mm-class modular all-terrain 4WD rover (`360.0 × 322.0 × 190.0 mm` overall; aluminium ladder frame + PETG/ASA modules; 17 validated printable/fabricable STL exports; 630/630 assembly pairs with 0 interferences).
3. **`showcase/`** — Interactive HTML5 / Three.js 3D CAD showcase for both vehicles with exact mm dimension overlays, camera presets, Open View, Exploded View, component inspector, and side-by-side comparison.
4. **`ENGINEERING_AUDIT_REPORT.md`** — Complete engineering audit, before-and-after issue summary, dimensional specification sheet, and robotics terrain evaluation.

## Run the Interactive 3D Showcase Locally

```bash
python3 -m http.server 8000
```

Open **`http://localhost:8000/showcase/`** in any modern browser. All Three.js modules and binary STL meshes are stored locally (no build step or internet connection required).

## Important Engineering Note
Both designs are geometrically validated parametric prototypes (**0 solid interferences**, **0 triangle self-intersections**, all individual exports watertight and manifold at `Z_min = 0`). Exact purchased motor SKUs (N20 and 37D/JGB37-520), battery packs, controller/driver PCBs, and printer tolerances must still be measured and verified with a fit-test print before final full-set production.

## CAD Workflow
1. Inspect `ENGINEERING_AUDIT_REPORT.md` and each rover's `README.md`.
2. Verify purchased motor, wheel/hub, battery, and PCB measurements; update centralized parameters in the master `.scad` if needed.
3. Re-export and validate using each project's `audit/tooling/` scripts (`OpenSCAD --backend=Manifold`).
4. Print a fit coupon and one motor mount + wheel hub test set before printing the complete vehicle.
