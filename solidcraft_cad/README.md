# Native Parametric SolidCraft CAD Models — Robotics Rover Dual-Platform Suite

This directory contains complete, editable, feature-based **SolidCraft 0.64.0** mechanical CAD projects (`*.scprt` parametric parts and `*.scasm` constrained mechanical assemblies), STEP/STL manufacturing exports, hardware-GPU technical views, and automated B-Rep/kinematic validation reports for both robotics rover platforms:

1. **Car 1 — Cute N20 4WD Rover (`01_Cute_N20_4WD/`)**: Compact `164 × 137 × 74 mm` indoor desktop/research 4WD rover (`14` parametric `.scprt` parts, `28` assembled bodies).
2. **Car 2 — Rugged 37D 4WD Rover (`02_Rugged_37D_Future_Proof/`)**: Heavy-duty `360 × 322 × 190 mm` indoor/outdoor ROS 2 & 360° LiDAR SLAM 4WD rover (`18` parametric `.scprt` parts, `36` assembled bodies).

> All original OpenSCAD (`.scad`), mesh (`.stl`), audit (`review/`), and web viewer (`showcase/`) files in the parent repository are preserved untouched.

---

## Directory Structure

```text
solidcraft_cad/
├── README.md                              # Project usage, SolidCraft GUI/MCP & rebuild guide
├── DIMENSIONAL_REFERENCE_SHEET.md         # Phase 1 component inventory & Phase 2 mm reference sheet
├── SOLIDCRAFT_ENGINEERING_REPORT.md       # Phases 5–9 design evaluation, validation & vehicle comparison
├── sc_builder.py                          # SolidCraft 0.64.0 Streamable HTTP MCP client & dof=0 sketch builder
├── build_car1_cute.py                     # Complete parametric build, assembly, validation & render script (Car 1)
├── build_car2_rugged.py                   # Complete parametric build, assembly, validation & render script (Car 2)
├── 01_Cute_N20_4WD/
│   ├── cute_rover_assembly.scasm          # Native constrained SolidCraft assembly (with revolute joints & exploded view)
│   ├── parts/                             # 14 native editable parametric SolidCraft parts (*.scprt)
│   ├── exports/
│   │   ├── step/                          # 15 ISO-10303-21 STEP B-Rep files (14 parts + full assembly)
│   │   └── stl/                           # 14 STL files (13 print-bed-oriented at Z_min=0 + full assembly)
│   ├── renders/                           # 8 Vulkan GPU technical views (iso, front, rear, left, right, top, exploded, internal)
│   ├── scripts/                           # Deterministic SolidCraft JSON command histories
│   └── validation/validation_report.json  # SMLib B-Rep bboxes, mass, BOM, static & 360° motion interference results
└── 02_Rugged_37D_Future_Proof/
    ├── rugged_rover_assembly.scasm        # Native constrained SolidCraft assembly (with revolute joints & exploded view)
    ├── parts/                             # 18 native editable parametric SolidCraft parts (*.scprt)
    ├── exports/
    │   ├── step/                          # 19 ISO-10303-21 STEP B-Rep files (18 parts + full assembly)
    │   └── stl/                           # 18 STL files (17 print-bed-oriented at Z_min=0 + full assembly)
    ├── renders/                           # 8 Vulkan GPU technical views (iso, front, rear, left, right, top, exploded, internal)
    ├── scripts/                           # Deterministic SolidCraft JSON command histories
    └── validation/validation_report.json  # SMLib B-Rep bboxes, mass, BOM, static & 360° motion interference results
```

---

## Opening & Editing in SolidCraft

1. **Launch SolidCraft Desktop GUI** (`solidcraft-0.64.0-linux-x86_64.AppImage`):
   ```bash
   /home/kesava/Downloads/solidcraft-0.64.0-linux-x86_64.AppImage \
     /home/kesava/Repo/robocar/solidcraft_cad/01_Cute_N20_4WD/cute_rover_assembly.scasm
   ```
   *(Or open `02_Rugged_37D_Future_Proof/rugged_rover_assembly.scasm`, or any individual `parts/*.scprt` file.)*
2. **Modify Named Parameters:** Open **Modify → Change Parameters** in any `.scprt` file. Every sketch is 100% constrained (`dof = 0`) and linked to favorite named parameters (`CHASSIS_L`, `CHASSIS_W`, `WHEEL_D`, `RAIL_L`, `PCD_R`, etc.).
3. **Toggle Exploded View:** Both `.scasm` assemblies include a saved native `"Exploded Assembly"` view (`Exploded Views → Exploded Assembly`) with coaxial drivetrain separation.
4. **Animate Wheel Kinematics:** Both `.scasm` assemblies include grounded structural datums, `revolute` axle joints (`Axle_FL..RR` / `Axle37D_FL..RR`), and differential-side `motion_link` couplings.

---

## Reproducing the Parametric Build & Automated Validation Suite

With SolidCraft extracted (or `SOLIDCRAFT_CLI` pointing to `solidcraft-cli`) and Python 3:

```bash
python3 /home/kesava/Repo/robocar/solidcraft_cad/build_car1_cute.py
python3 /home/kesava/Repo/robocar/solidcraft_cad/build_car2_rugged.py
```

Each script starts a dedicated headless SolidCraft MCP server (`solidcraft-cli mcp --headless --http 127.0.0.1:0 --allow-any-path --structured`), builds all `.scprt` parts, asserts `dof == 0` on every sketch and `0` timeline errors, assembles the `.scasm` vehicle, asserts `0` B-Rep interferences, `0` floating parts, `clear == true` across a 24-step `360°` wheel rotation sweep, exports STEP and print-oriented STL files, renders all 8 GPU views, and writes `validation/validation_report.json`.
