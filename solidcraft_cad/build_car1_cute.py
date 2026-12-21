#!/usr/bin/env python3
"""
Authoritative End-to-End SolidCraft 0.64.0 Build, B-Rep & Kinematic Validation,
10-View Apple Metal / Vulkan PBR Renderer, ISO A2 Dimensioned Engineering Drawing Exporter,
and Anycubic Kobra X (260x260x260 mm) STEP/STL Suite for:

Design 1 — Fully Enclosed Rugged 4WD Robotic Rover (`solidcraft_cad/01_Cute_N20_4WD`).
"""
import json
from pathlib import Path

from d1_assembly_validate import (
    ALL_D1_BUILDERS,
    OUT_ROOT,
    build_d1_assembly_and_validate,
    clean_design_folders,
)
from d1_renders_drawings_verify import (
    build_d1_dimensioned_drawing,
    render_d1_views,
    verify_exports_and_links,
)
from sc_builder import SolidCraftMCPSession


def main():
    clean_design_folders(OUT_ROOT)
    scasm_path = OUT_ROOT / "cute_rover_assembly.scasm"
    with SolidCraftMCPSession() as mcp:
        part_reports = []
        for fn, printable in ALL_D1_BUILDERS:
            part, expected_bbox = fn()
            rep = mcp.build_and_verify_part(part, OUT_ROOT, expected_bbox, printable=printable)
            part_reports.append(rep)
            print(
                f"[D1 Part OK] {rep['part']:26s} extents={rep['extents_mm']} mm | "
                f"sketches={rep['sketch_count']}(dof=0)",
                flush=True,
            )
        asm_rep = build_d1_assembly_and_validate(mcp, part_reports)
        renders = render_d1_views(mcp, scasm_path)
        drw = build_d1_dimensioned_drawing(mcp, scasm_path)
        ver = verify_exports_and_links(mcp, scasm_path)

    val_path = OUT_ROOT / "validation" / "validation_report.json"
    rep = json.loads(val_path.read_text())
    rep["renders"] = renders
    rep["drawings"] = drw
    rep["export_and_link_verification"] = ver
    val_path.write_text(json.dumps(rep, indent=2) + "\n")

    print(
        f"[Design 1 Complete] bounds={asm_rep['assembly_bounds_mm']['extents']} mm | "
        f"bodies={asm_rep['total_bodies']} | interferences={asm_rep['static_interference']['count']} | "
        f"CoM={asm_rep['center_of_mass_mm']} mm | renders={len(renders)} | "
        f"STLs={ver['total_stl_files']} ({ver['printable_part_stls_at_z0']} at Z=0) | "
        f"STEPs={ver['total_step_files']}"
    )


if __name__ == "__main__":
    main()
