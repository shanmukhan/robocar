#!/usr/bin/env python3
"""
Authoritative Native Parametric SolidCraft Build, Kinematic Assembly, SMLib B-Rep Validation,
10-View Apple Metal / Vulkan PBR Renderer, Native ISO A2/A3 Dimensioned Drawing Exporter,
and STEP/STL Manufacturing Suite for Car 1 (Redesigned Semi-Open Modular 4WD N20 Rover).

- Rebuilds all 22 editable parametric `.scprt` parts, `cute_rover_assembly.scasm`, and
  `modular_n20_rover_assembly.scasm` directly inside `solidcraft_cad/01_Cute_N20_4WD/`.
- Original v1 Cute N20 SolidCraft baseline is preserved intact at
  `solidcraft_cad/01_Cute_N20_4WD/baseline_v1_original/`.
- Also syncs documentation into `01_Cute_N20_4WD/` and keeps `03_SemiOpen_Modular_N20_Rover/` updated.
"""
import shutil
from pathlib import Path

from build_car3_modular_n20 import main as build_modular_n20_main
from car3_common import MIRROR_OUT_ROOT, OUT_ROOT


def sync_docs_and_mirror():
    # Copy the 4 engineering markdown specifications into 01_Cute_N20_4WD/
    for md_name in (
        "README.md",
        "COMPONENT_MOUNTING_SPECIFICATION.md",
        "ENGINEERING_CHANGES_REPORT.md",
        "KNOWN_LIMITATIONS_AND_PENDING_DIMENSIONS.md",
    ):
        src = MIRROR_OUT_ROOT / md_name
        dst = OUT_ROOT / md_name
        if src.exists():
            shutil.copy2(src, dst)

    # Also copy cute_rover_assembly.step & .stl aliases alongside modular_n20_rover_assembly.step/.stl
    step_src = OUT_ROOT / "exports" / "step" / "modular_n20_rover_assembly.step"
    stl_src = OUT_ROOT / "exports" / "stl" / "modular_n20_rover_assembly.stl"
    if step_src.exists():
        shutil.copy2(step_src, OUT_ROOT / "exports" / "step" / "cute_rover_assembly.step")
    if stl_src.exists():
        shutil.copy2(stl_src, OUT_ROOT / "exports" / "stl" / "cute_rover_assembly.stl")


if __name__ == "__main__":
    build_modular_n20_main()
    sync_docs_and_mirror()
    print(f"[Car 1 Updated In-Place] {OUT_ROOT / 'cute_rover_assembly.scasm'} & {OUT_ROOT / 'modular_n20_rover_assembly.scasm'} ready!")
