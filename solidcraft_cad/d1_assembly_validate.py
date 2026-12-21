#!/usr/bin/env python3
"""
Design 1 (Fully Enclosed Rugged 4WD Robotic Rover) — Stage 4:
Complete Constrained SolidCraft Assembly (`cute_rover_assembly.scasm`),
Coaxial & Removable-Panel Exploded View, SMLib B-Rep Interference & 360-deg Wheel Sweep,
Vertical Top-Hatch Battery Extraction Check, Anycubic Kobra X (260x260x260 mm) Build-Volume Check,
Centre-of-Gravity & Tip-Over Stability Validation.
"""
import json
import shutil
from pathlib import Path

from d1_stage1_hull_drivetrain import (
    make_battery_pack_ref,
    make_battery_platform,
    make_enclosed_lower_hull,
    make_fit_calibration_coupon,
    make_n20_motor_bracket,
    make_n20_motor_ref,
    make_wheel_hub,
    make_wheel_tyre,
    wheel_world_matrix,
)
from d1_stage2_upper_enclosure import (
    make_battery_access_cover,
    make_camera_window,
    make_esp32_controller_mount,
    make_front_camera_mount,
    make_internal_electronics_frame,
    make_side_service_panel,
    make_upper_body_shell,
)
from d1_stage3_bumpers_rear import (
    make_front_bumper,
    make_rear_bumper,
    make_rear_maintenance_panel,
    make_ultrasonic_transducer_ref,
)
from sc_builder import SolidCraftMCPSession, rot_z_matrix

OUT_ROOT = Path(__file__).resolve().parent / "01_Cute_N20_4WD"
KOBRA_X_MAX_MM = 260.0

ALL_D1_BUILDERS = [
    (make_enclosed_lower_hull, True),
    (make_n20_motor_bracket, True),
    (make_n20_motor_ref, False),
    (make_wheel_hub, True),
    (make_wheel_tyre, True),
    (make_battery_platform, True),
    (make_battery_pack_ref, False),
    (make_internal_electronics_frame, True),
    (make_front_camera_mount, True),
    (make_esp32_controller_mount, True),
    (make_upper_body_shell, True),
    (make_camera_window, True),
    (make_battery_access_cover, True),
    (make_side_service_panel, True),
    (make_rear_maintenance_panel, True),
    (make_front_bumper, True),
    (make_ultrasonic_transducer_ref, False),
    (make_rear_bumper, True),
    (make_fit_calibration_coupon, True),
]


def clean_design_folders(out_root: Path):
    """Remove stale files from earlier iterations while keeping baseline_v1_original intact."""
    for sub in ("parts", "exports/step", "exports/stl", "scripts", "renders", "drawings", "validation"):
        d = out_root / sub
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True, exist_ok=True)
    for old_asm in ("modular_n20_rover_assembly.scasm", "cute_rover_assembly.scasm"):
        (out_root / old_asm).unlink(missing_ok=True)


def build_d1_assembly_and_validate(mcp: SolidCraftMCPSession, part_reports: list) -> dict:
    parts_dir = OUT_ROOT / "parts"
    scripts_dir = OUT_ROOT / "scripts"
    step_dir = OUT_ROOT / "exports" / "step"
    stl_dir = OUT_ROOT / "exports" / "stl"
    val_dir = OUT_ROOT / "validation"

    # Verify every printable part fits comfortably inside Anycubic Kobra X (260 x 260 x 260 mm)
    for pr in part_reports:
        if pr["stl"] is not None:
            mx = max(pr["extents_mm"])
            if mx > KOBRA_X_MAX_MM:
                raise RuntimeError(f"Part {pr['part']} exceeds Anycubic Kobra X 260mm limit: {pr['extents_mm']}")

    cmds = []

    def add(command: str, **params):
        cmds.append({"command": command, "params": {k: v for k, v in params.items() if v is not None}})

    # 1. Grounded Ribbed Monocoque Lower Hull
    add("component.insert_design", path=str(parts_dir / "enclosed_lower_hull.scprt"), name="enclosed_lower_hull")

    # 2. Preserved 4WD Drivetrain (4x N20 brackets, 4x N20 motors, 4x D-bore hubs, 4x 50x16 rugged wheels)
    wheel_corners = [
        ("FL", -1, -1),
        ("RL", 1, -1),
        ("FR", -1, 1),
        ("RR", 1, 1),
    ]
    for idx, (tag, sx, sy) in enumerate(wheel_corners):
        ang = 0.0 if sy == 1 else 180.0
        mat = rot_z_matrix(ang, sx * 52.0, sy * 52.5, 4.0)
        add("component.insert_design", path=str(parts_dir / "n20_motor_bracket.scprt"),
            reuse=(idx > 0), matrix=mat)
    for idx, (tag, sx, sy) in enumerate(wheel_corners):
        ang = 0.0 if sy == 1 else 180.0
        mat = rot_z_matrix(ang, sx * 52.0, sy * 52.5, 4.0)
        add("component.insert_design", path=str(parts_dir / "n20_motor_ref.scprt"),
            reuse=(idx > 0), matrix=mat)
    for idx, (tag, sx, sy) in enumerate(wheel_corners):
        mat = wheel_world_matrix(sx, sy, wheelbase=104.0, wheel_inboard_y=55.5, shaft_z=13.0)
        add("component.insert_design", path=str(parts_dir / "wheel_hub.scprt"),
            reuse=(idx > 0), matrix=mat)
    for idx, (tag, sx, sy) in enumerate(wheel_corners):
        mat = wheel_world_matrix(sx, sy, wheelbase=104.0, wheel_inboard_y=55.5, shaft_z=13.0)
        add("component.insert_design", path=str(parts_dir / "wheel_tyre.scprt"),
            reuse=(idx > 0), matrix=mat)

    # 3. Central Low-CoG Adaptable Flat Battery Platform & Placeholder Pack
    add("component.insert_design", path=str(parts_dir / "battery_platform.scprt"), translate=[0.0, 0.0, 4.0])
    add("component.insert_design", path=str(parts_dir / "battery_pack_ref.scprt"), translate=[0.0, 0.0, 6.8])

    # 4. Internal Ring Electronics Frame, Recessed Front Camera Mount & Rear ESP32 Controller Mount
    add("component.insert_design", path=str(parts_dir / "internal_electronics_frame.scprt"), translate=[0.0, 0.0, 22.5])
    add("component.insert_design", path=str(parts_dir / "front_camera_mount.scprt"), translate=[-65.0, 0.0, 26.0])
    add("component.insert_design", path=str(parts_dir / "esp32_controller_mount.scprt"), translate=[56.0, -14.0, 26.0])

    # 5. Angular Faceted Upper Body Shell (Zero LiDAR), Clear Camera Window & Top Battery Access Hatch
    add("component.insert_design", path=str(parts_dir / "upper_body_shell.scprt"), translate=[0.0, 0.0, 39.5])
    cam_win_matrix = [
        0, 0, 1, -72.8,
        1, 0, 0, 0.0,
        0, 1, 0, 45.8,
        0, 0, 0, 1,
    ]
    add("component.insert_design", path=str(parts_dir / "camera_window.scprt"), matrix=cam_win_matrix)
    add("component.insert_design", path=str(parts_dir / "battery_access_cover.scprt"), translate=[0.0, 0.0, 57.0])

    # 6. Removable Left & Right Dust-Baffled Side Service Panels
    for idx, sy in enumerate((1, -1)):
        ang = 0.0 if sy == 1 else 180.0
        mat = rot_z_matrix(ang, 0.0, sy * 49.5, 7.5)
        add("component.insert_design", path=str(parts_dir / "side_service_panel.scprt"),
            reuse=(idx > 0), matrix=mat)

    # 7. Removable Rear Maintenance Cover, Integrated Ultrasonic Front Bumper (+2x Ultrasonic Refs) & Rear Bumper
    add("component.insert_design", path=str(parts_dir / "rear_maintenance_panel.scprt"), translate=[77.0, 0.0, 20.2])
    add("component.insert_design", path=str(parts_dir / "front_bumper.scprt"), translate=[-77.0, 0.0, 0.0])
    for idx, sy in enumerate((-1, 1)):
        add("component.insert_design", path=str(parts_dir / "ultrasonic_transducer_ref.scprt"),
            reuse=(idx > 0), translate=[-86.3, sy * 26.5, 13.5])
    add("component.insert_design", path=str(parts_dir / "rear_bumper.scprt"), translate=[77.0, 0.0, 0.0])

    # 8. Grounding & Mechanical Joints
    add("occurrence.ground", occurrence="enclosed_lower_hull:1", grounded=True)

    fixed_hull_occurrences = [
        "enclosed_lower_hull:1",
        "n20_motor_bracket:1", "n20_motor_bracket:2", "n20_motor_bracket:3", "n20_motor_bracket:4",
        "n20_motor_ref:1", "n20_motor_ref:2", "n20_motor_ref:3", "n20_motor_ref:4",
        "battery_platform:1",
        "internal_electronics_frame:1", "front_camera_mount:1", "esp32_controller_mount:1",
        "upper_body_shell:1", "camera_window:1",
        "side_service_panel:1", "side_service_panel:2",
        "rear_maintenance_panel:1",
        "front_bumper:1", "ultrasonic_transducer_ref:1", "ultrasonic_transducer_ref:2",
        "rear_bumper:1",
    ]
    add("joint.rigid_group", occurrences=fixed_hull_occurrences)

    # 4x Revolute wheel axles + rigid bolted tyres + skid-steer differential motion links
    for i, (tag, sx, sy) in enumerate(wheel_corners, start=1):
        add(
            "joint.as_built",
            type="revolute",
            name=f"Axle_{tag}",
            a=f"n20_motor_ref:{i}",
            b=f"wheel_hub:{i}",
            at={"occurrence": f"n20_motor_ref:{i}", "point": [sx * 52.0, sy * 55.5, 13.0], "z": [0.0, float(sy), 0.0]},
        )
        add(
            "joint.as_built",
            type="rigid",
            name=f"WheelBolts_{tag}",
            a=f"wheel_hub:{i}",
            b=f"wheel_tyre:{i}",
        )
    add("joint.motion_link", a="Axle_FL", b="Axle_RL", ratio=1.0)
    add("joint.motion_link", a="Axle_FR", b="Axle_RR", ratio=1.0)

    # Top Battery Hatch & Battery Vertical Lift Sliders (proves tool-free/top-only battery replacement without removing upper shell!)
    add(
        "joint.as_built",
        type="slider",
        name="Battery_Hatch_Lift",
        a="upper_body_shell:1",
        b="battery_access_cover:1",
        at={"occurrence": "upper_body_shell:1", "point": [0.0, 0.0, 57.0], "z": [0.0, 0.0, 1.0]},
        limits=[[0.0, 80.0]],
    )
    add(
        "joint.as_built",
        type="slider",
        name="Battery_Vertical_Lift",
        a="battery_platform:1",
        b="battery_pack_ref:1",
        at={"occurrence": "battery_platform:1", "point": [0.0, 0.0, 6.8], "z": [0.0, 0.0, 1.0]},
        limits=[[0.0, 65.0]],
    )

    # 9. Native Exploded Assembly View ("Exploded Assembly") showing every removable enclosure panel & drivetrain module!
    explode_moves = [
        {"occurrence": "enclosed_lower_hull:1", "translate": [0, 0, -22]},
        {"occurrence": "n20_motor_bracket:1", "translate": [-8, -14, -13]},
        {"occurrence": "n20_motor_bracket:2", "translate": [8, -14, -13]},
        {"occurrence": "n20_motor_bracket:3", "translate": [-8, 14, -13]},
        {"occurrence": "n20_motor_bracket:4", "translate": [8, 14, -13]},
        {"occurrence": "n20_motor_ref:1", "translate": [-8, -14, 0]},
        {"occurrence": "n20_motor_ref:2", "translate": [8, -14, 0]},
        {"occurrence": "n20_motor_ref:3", "translate": [-8, 14, 0]},
        {"occurrence": "n20_motor_ref:4", "translate": [8, 14, 0]},
        {"occurrence": "wheel_hub:1", "translate": [-8, -46, 0]},
        {"occurrence": "wheel_hub:2", "translate": [8, -46, 0]},
        {"occurrence": "wheel_hub:3", "translate": [-8, 46, 0]},
        {"occurrence": "wheel_hub:4", "translate": [8, 46, 0]},
        {"occurrence": "wheel_tyre:1", "translate": [-8, -78, 0]},
        {"occurrence": "wheel_tyre:2", "translate": [8, -78, 0]},
        {"occurrence": "wheel_tyre:3", "translate": [-8, 78, 0]},
        {"occurrence": "wheel_tyre:4", "translate": [8, 78, 0]},
        {"occurrence": "battery_platform:1", "translate": [0, 0, 2]},
        {"occurrence": "battery_pack_ref:1", "translate": [0, 0, 24]},
        {"occurrence": "internal_electronics_frame:1", "translate": [0, 0, 22]},
        {"occurrence": "front_camera_mount:1", "translate": [-12, 0, 36]},
        {"occurrence": "esp32_controller_mount:1", "translate": [12, 0, 36]},
        {"occurrence": "side_service_panel:1", "translate": [0, 52, 0]},
        {"occurrence": "side_service_panel:2", "translate": [0, -52, 0]},
        {"occurrence": "front_bumper:1", "translate": [-58, 0, -10]},
        {"occurrence": "ultrasonic_transducer_ref:1", "translate": [-36, 0, -10]},
        {"occurrence": "ultrasonic_transducer_ref:2", "translate": [-36, 0, -10]},
        {"occurrence": "rear_maintenance_panel:1", "translate": [48, 0, 12]},
        {"occurrence": "rear_bumper:1", "translate": [58, 0, -14]},
        {"occurrence": "upper_body_shell:1", "translate": [0, 0, 62]},
        {"occurrence": "camera_window:1", "translate": [-28, 0, 62]},
        {"occurrence": "battery_access_cover:1", "translate": [0, 0, 96]},
    ]
    add("explode.create", name="Exploded Assembly", moves=explode_moves)
    add("document.metadata.set", values={
        "part_number": "D1-ASM-001",
        "description": "Design 1 — Fully Enclosed Rugged 4WD Robotic Rover (Anycubic Kobra X Printable)",
    })

    asm_script = scripts_dir / "cute_rover_assembly.json"
    asm_script.write_text(json.dumps({"commands": cmds}, indent=2) + "\n")

    mcp.execute("file.new", name="cute_rover_assembly")
    mcp.call_tool("batch", {"commands": cmds, "verbose": False, "report": True})

    # --- AUTOMATED SMLIB B-REP & KINEMATIC VALIDATION ---
    measure_res = mcp.call_tool("measure", {})
    all_mins = [b["bbox"]["min"] for b in measure_res["bodies"]]
    all_maxs = [b["bbox"]["max"] for b in measure_res["bodies"]]
    asm_min = [round(min(m[i] for m in all_mins), 4) for i in range(3)]
    asm_max = [round(max(m[i] for m in all_maxs), 4) for i in range(3)]
    asm_ext = [round(asm_max[i] - asm_min[i], 4) for i in range(3)]

    interference_res = mcp.execute("inspect.interference")
    joints_res = mcp.execute("joint.list")
    bom_res = mcp.execute("assembly.bom")
    mass_res = mcp.execute("assembly.mass_properties", every_placement=True)

    total_kg = 0.0
    structural_kg = 0.0
    wx, wy, wz = 0.0, 0.0, 0.0
    for occ in mass_res.get("occurrences", []):
        m = occ.get("mass")
        if not m or not m.get("mass_kg"):
            continue
        kg = m["mass_kg"]
        c = m["center_of_mass_mm"]
        total_kg += kg
        wx += kg * c[0]
        wy += kg * c[1]
        wz += kg * c[2]
        if "ref" not in str(occ.get("name", "")):
            structural_kg += kg
    com_mm = [round(wx / total_kg, 3), round(wy / total_kg, 3), round(wz / total_kg, 3)]

    stability_res = mcp.execute(
        "assembly.stability",
        contacts=[
            {"point": [-52.0, -63.5, -12.0]},
            {"point": [52.0, -63.5, -12.0]},
            {"point": [-52.0, 63.5, -12.0]},
            {"point": [52.0, 63.5, -12.0]},
        ],
    )

    # Motion Study 1: Full 360-deg 4-Wheel Rotation against ALL Enclosed Body Panels & Bumpers!
    mcp.execute(
        "motion.study",
        name="WheelRotation360",
        steps=24,
        keys=[
            {"joint": "Axle_FL", "points": [[0, 0], [24, 360]]},
            {"joint": "Axle_FR", "points": [[0, 0], [24, 360]]},
        ],
    )
    wheel_motion_res = mcp.execute(
        "motion.interference",
        study="WheelRotation360",
        occurrences=["wheel_tyre:1", "wheel_tyre:2", "wheel_tyre:3", "wheel_tyre:4"],
        against=[
            "enclosed_lower_hull:1", "upper_body_shell:1",
            "side_service_panel:1", "side_service_panel:2",
            "front_bumper:1", "rear_bumper:1", "rear_maintenance_panel:1",
            "n20_motor_bracket:1", "n20_motor_bracket:2", "n20_motor_bracket:3", "n20_motor_bracket:4",
        ],
        budget_s=60,
    )

    # Motion Study 2: Top Battery Hatch Lift & Direct Vertical Battery Replacement (without removing Upper Body Shell!)
    mcp.execute(
        "motion.study",
        name="TopBatteryReplacement",
        steps=12,
        keys=[
            {"joint": "Battery_Hatch_Lift", "points": [[0, 0], [4, 75], [12, 75]]},
            {"joint": "Battery_Vertical_Lift", "points": [[0, 0], [4, 0], [12, 62]]},
        ],
    )
    batt_motion_res = mcp.execute(
        "motion.interference",
        study="TopBatteryReplacement",
        occurrences=["battery_access_cover:1", "battery_pack_ref:1"],
        against=[
            "upper_body_shell:1", "internal_electronics_frame:1",
            "enclosed_lower_hull:1", "front_camera_mount:1", "esp32_controller_mount:1",
        ],
        budget_s=60,
    )

    # Save native .scasm + export STEP & STL
    scasm_path = OUT_ROOT / "cute_rover_assembly.scasm"
    mcp.execute("file.save", path=str(scasm_path))
    mcp.execute("file.export", path=str(step_dir / "cute_rover_assembly.step"))
    mcp.execute("file.export", path=str(stl_dir / "cute_rover_assembly.stl"))

    # Assert every strict engineering gate
    assert interference_res["count"] == 0 and not interference_res["unchecked"], \
        f"Static B-Rep interference failure: {interference_res}"
    assert not joints_res.get("conflicts") and not joints_res.get("floating"), \
        f"Joint solve issues: conflicts={joints_res.get('conflicts')}, floating={joints_res.get('floating')}"
    assert wheel_motion_res.get("clear") is True and not wheel_motion_res.get("truncated"), \
        f"Wheel 360 rotation interference with body panels: {wheel_motion_res}"
    assert batt_motion_res.get("clear") is True and not batt_motion_res.get("truncated"), \
        f"Top battery extraction interference: {batt_motion_res}"
    assert stability_res.get("stable") is True, f"Stability check failed: {stability_res}"

    report = {
        "design": "Design 1 — Fully Enclosed Rugged 4WD Robotic Rover",
        "target_printer": "Anycubic Kobra X (260 x 260 x 260 mm)",
        "all_parts_fit_kobra_x_260mm": True,
        "max_single_part_extents_mm": [
            round(max(p["extents_mm"][i] for p in part_reports if p["stl"]), 2) for i in range(3)
        ],
        "lidar_removed_completely": True,
        "native_assembly": "cute_rover_assembly.scasm",
        "assembly_bounds_mm": {"min": asm_min, "max": asm_max, "extents": asm_ext},
        "preserved_drivetrain": {
            "wheelbase_mm": 104.0,
            "track_width_mm": 127.0,
            "wheel_diameter_mm": 50.0,
            "wheel_width_mm": 16.0,
            "ground_clearance_mm": round(-asm_min[2], 4),
            "shaft_z_above_hull_underside_mm": 13.0,
        },
        "total_bodies": measure_res["body_count"],
        "total_sketches_dof_zero": sum(p["sketch_count"] for p in part_reports),
        "printed_enclosure_and_chassis_mass_g": round(structural_kg * 1000.0, 2),
        "assembled_mass_with_motors_sensors_battery_ref_g": round(total_kg * 1000.0, 2),
        "center_of_mass_mm": com_mm,
        "center_of_mass_above_ground_mm": round(com_mm[2] - asm_min[2], 3),
        "static_interference": {
            "count": interference_res["count"],
            "unchecked": interference_res["unchecked"],
            "pairs_candidate": interference_res.get("pairs_candidate"),
            "pass": True,
        },
        "kinematics": {
            "joint_count": len(joints_res.get("joints", [])),
            "motion_links": len(joints_res.get("links", [])),
            "conflicts": joints_res.get("conflicts", []),
            "floating": joints_res.get("floating", []),
            "wheel_360_sweep_clear_against_all_panels": wheel_motion_res.get("clear"),
            "top_battery_hatch_replacement_clear": batt_motion_res.get("clear"),
            "pass": True,
        },
        "stability": {
            "stable": stability_res.get("stable"),
            "margin_mm": round(stability_res.get("margin_mm", 0.0), 3),
        },
        "bom": bom_res,
        "parts": part_reports,
    }
    (val_dir / "validation_report.json").write_text(json.dumps(report, indent=2) + "\n")
    return report


if __name__ == "__main__":
    clean_design_folders(OUT_ROOT)
    with SolidCraftMCPSession() as mcp:
        part_reports = []
        for fn, pr in ALL_D1_BUILDERS:
            part, bbox = fn()
            rep = mcp.build_and_verify_part(part, OUT_ROOT, bbox, printable=pr)
            part_reports.append(rep)
        asm_rep = build_d1_assembly_and_validate(mcp, part_reports)
        print(json.dumps({
            "design": asm_rep["design"],
            "extents_mm": asm_rep["assembly_bounds_mm"]["extents"],
            "ground_clearance_mm": asm_rep["preserved_drivetrain"]["ground_clearance_mm"],
            "max_part_extents_vs_260mm": asm_rep["max_single_part_extents_mm"],
            "total_bodies": asm_rep["total_bodies"],
            "total_sketches_dof_zero": asm_rep["total_sketches_dof_zero"],
            "printed_mass_g": asm_rep["printed_enclosure_and_chassis_mass_g"],
            "total_mass_g": asm_rep["assembled_mass_with_motors_sensors_battery_ref_g"],
            "center_of_mass_mm": asm_rep["center_of_mass_mm"],
            "stability_margin_mm": asm_rep["stability"]["margin_mm"],
            "static_interferences": asm_rep["static_interference"]["count"],
            "wheel_360_clear": asm_rep["kinematics"]["wheel_360_sweep_clear_against_all_panels"],
            "top_battery_swap_clear": asm_rep["kinematics"]["top_battery_hatch_replacement_clear"],
        }, indent=2))
