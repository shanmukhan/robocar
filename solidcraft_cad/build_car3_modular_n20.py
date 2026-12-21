#!/usr/bin/env python3
"""
Master End-to-End Parametric Build, Kinematic Assembly, SMLib B-Rep Validation,
10-View Apple Metal / Vulkan PBR Renderer, Native 2D Dimensioned Drawing Exporter,
and STEP/STL Manufacturing Suite for Car 3:
Semi-Open Modular 4WD N20 Robotic Rover (`03_SemiOpen_Modular_N20_Rover`).

Usage (macOS or Linux):
    python3 solidcraft_cad/build_car3_modular_n20.py
"""
import json

from car3_assembly_validate import ALL_PART_BUILDERS, build_assembly_and_validate
from car3_common import OUT_ROOT, SolidCraftMCPSession
from car3_renders_and_drawings import (
    build_native_dimensioned_drawings,
    compute_exact_com_and_update_report,
    render_all_10_views,
    verify_stl_and_step_exports,
)


def main():
    scasm_path = OUT_ROOT / "modular_n20_rover_assembly.scasm"
    with SolidCraftMCPSession() as mcp:
        part_reports = []
        for fn, printable in ALL_PART_BUILDERS:
            part, expected_bbox = fn()
            rep = mcp.build_and_verify_part(part, OUT_ROOT, expected_bbox, printable=printable)
            part_reports.append(rep)
            print(
                f"[Part OK] {rep['part']:24s} extents={rep['extents_mm']} mm | "
                f"sketches={rep['sketch_count']}(dof=0) | features={rep['feature_count']}",
                flush=True,
            )

        asm_rep = build_assembly_and_validate(mcp, part_reports)
        com_info = compute_exact_com_and_update_report(mcp, scasm_path)
        renders = render_all_10_views(mcp, scasm_path)
        drw_info = build_native_dimensioned_drawings(mcp, scasm_path)

    exp_info = verify_stl_and_step_exports()

    val_path = OUT_ROOT / "validation" / "validation_report.json"
    rep = json.loads(val_path.read_text())
    rep["renders"] = renders
    rep["drawings"] = drw_info
    rep["export_verification"] = exp_info
    val_path.write_text(json.dumps(rep, indent=2) + "\n")

    print(
        f"[Assembly & Deliverables OK] bounds={asm_rep['assembly_bounds_mm']['extents']} mm | "
        f"bodies={asm_rep['total_bodies']} | interferences={asm_rep['static_interference']['count']} | "
        f"CoM={com_info['center_of_mass_mm']} mm | renders={len(renders)} | "
        f"STLs={exp_info['stl_count']} | STEPs={exp_info['step_count']}"
    )


if __name__ == "__main__":
    main()
