#!/usr/bin/env python3
"""
Step 6 — Complete Constrained SolidCraft Assembly (`modular_n20_rover_assembly.scasm`)
& Automated SMLib B-Rep / Kinematic / Stability / Parametric Engineering Validation Suite.
"""
import json
from pathlib import Path

from car3_common import (
    OUT_ROOT,
    SolidCraftMCPSession,
    rot_z_matrix,
    snapshot_cli,
    wheel_world_matrix,
)
from car3_parts_drivetrain import (
    make_lower_chassis,
    make_n20_motor_bracket,
    make_n20_motor_ref,
    make_wheel_hub,
    make_wheel_tyre,
)
from car3_parts_electronics import (
    make_deck_standoff,
    make_electronics_deck,
    make_esp32_c3_mount,
    make_upper_cover,
    make_upper_standoff,
)
from car3_parts_power import (
    make_battery_pack_ref,
    make_battery_tray,
    make_bms_mount_plate,
    make_fit_calibration_coupon,
)
from car3_parts_sensors_armor import (
    make_camera_tilt_base,
    make_camera_tilt_cradle,
    make_front_bumper,
    make_lidar_expansion_plate,
    make_lidar_riser,
    make_rear_bumper,
    make_side_rail_guard,
    make_ultrasonic_bracket,
)

ALL_PART_BUILDERS = [
    (make_lower_chassis, True),
    (make_n20_motor_bracket, True),
    (make_n20_motor_ref, False),
    (make_wheel_hub, True),
    (make_wheel_tyre, True),
    (make_battery_tray, True),
    (make_battery_pack_ref, False),
    (make_bms_mount_plate, True),
    (make_deck_standoff, True),
    (make_electronics_deck, True),
    (make_esp32_c3_mount, True),
    (make_upper_standoff, True),
    (make_upper_cover, True),
    (make_camera_tilt_base, True),
    (make_camera_tilt_cradle, True),
    (make_ultrasonic_bracket, True),
    (make_lidar_riser, True),
    (make_lidar_expansion_plate, True),
    (make_front_bumper, True),
    (make_rear_bumper, True),
    (make_side_rail_guard, True),
    (make_fit_calibration_coupon, True),
]


def build_assembly_and_validate(mcp: SolidCraftMCPSession, part_reports: list) -> dict:
    parts_dir = OUT_ROOT / "parts"
    scripts_dir = OUT_ROOT / "scripts"
    step_dir = OUT_ROOT / "exports" / "step"
    stl_dir = OUT_ROOT / "exports" / "stl"
    renders_dir = OUT_ROOT / "renders"
    val_dir = OUT_ROOT / "validation"
    for d in (scripts_dir, step_dir, stl_dir, renders_dir, val_dir):
        d.mkdir(parents=True, exist_ok=True)

    cmds = []

    def add(command: str, **params):
        cmds.append({"command": command, "params": {k: v for k, v in params.items() if v is not None}})

    # 1. Grounded Lower Chassis Datum
    add("component.insert_design", path=str(parts_dir / "lower_chassis.scprt"), name="lower_chassis")

    # 2. 4x N20 Motor Brackets & 4x N20 Motor Reference Envelopes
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

    # 3. 4x Positive-Lock D-Bore Wheel Hubs & 4x All-Terrain Wheels (pure SO(3), D-flat aligned!)
    for idx, (tag, sx, sy) in enumerate(wheel_corners):
        mat = wheel_world_matrix(sx, sy, wheelbase=104.0, wheel_inboard_y=55.5, shaft_z=13.0)
        add("component.insert_design", path=str(parts_dir / "wheel_hub.scprt"),
            reuse=(idx > 0), matrix=mat)
    for idx, (tag, sx, sy) in enumerate(wheel_corners):
        mat = wheel_world_matrix(sx, sy, wheelbase=104.0, wheel_inboard_y=55.5, shaft_z=13.0)
        add("component.insert_design", path=str(parts_dir / "wheel_tyre.scprt"),
            reuse=(idx > 0), matrix=mat)

    # 4. Rear-Extractable Battery Drawer, 3S Battery Placeholder & Separate 3S BMS Mount Plate
    add("component.insert_design", path=str(parts_dir / "battery_tray.scprt"), translate=[0.0, 0.0, 4.0])
    add("component.insert_design", path=str(parts_dir / "battery_pack_ref.scprt"), translate=[4.0, 0.0, 6.6])
    add("component.insert_design", path=str(parts_dir / "bms_mount_plate.scprt"), translate=[0.0, 33.5, 4.0])

    # 5. 4x Inter-Deck Standoffs, Upper Electronics Deck & Removable ESP32-C3 Mini Carrier
    deck_stand_pts = [(-32.5, -43.5), (-32.5, 43.5), (32.5, -43.5), (32.5, 43.5)]
    for idx, (sx, sy) in enumerate(deck_stand_pts):
        add("component.insert_design", path=str(parts_dir / "deck_standoff.scprt"),
            reuse=(idx > 0), translate=[sx, sy, 4.0])
    add("component.insert_design", path=str(parts_dir / "electronics_deck.scprt"), translate=[0.0, 0.0, 40.0])
    add("component.insert_design", path=str(parts_dir / "esp32_c3_mount.scprt"), translate=[33.0, -18.5, 43.5])

    # 6. 4x Semi-Open Bay Standoffs & Removable Ventilated Upper Cover
    up_stand_pts = [(-52.0, -41.0), (-52.0, 41.0), (52.0, -41.0), (52.0, 41.0)]
    for idx, (sx, sy) in enumerate(up_stand_pts):
        add("component.insert_design", path=str(parts_dir / "upper_standoff.scprt"),
            reuse=(idx > 0), translate=[sx, sy, 43.5])
    add("component.insert_design", path=str(parts_dir / "upper_cover.scprt"), translate=[0.0, 0.0, 65.5])

    # 7. Independent Vibration-Isolated Adjustable-Tilt Camera Assembly
    add("component.insert_design", path=str(parts_dir / "camera_tilt_base.scprt"), translate=[-48.0, 0.0, 43.5])
    add("component.insert_design", path=str(parts_dir / "camera_tilt_cradle.scprt"), translate=[-57.0, 0.0, 55.5])

    # 8. Front Ultrasonic Obstacle Bracket (26 mm pitch; rear holes pre-drilled for optional 2nd unit)
    add("component.insert_design", path=str(parts_dir / "ultrasonic_bracket.scprt"), translate=[-69.0, 0.0, 4.0])

    # 9. Modular Future 360-deg LiDAR Expansion Platform & Risers
    lidar_riser_pts = [(-14.0, -20.0), (-14.0, 20.0), (26.0, -20.0), (26.0, 20.0)]
    for idx, (rx, ry) in enumerate(lidar_riser_pts):
        add("component.insert_design", path=str(parts_dir / "lidar_riser.scprt"),
            reuse=(idx > 0), translate=[rx, ry, 68.5])
    add("component.insert_design", path=str(parts_dir / "lidar_expansion_plate.scprt"), translate=[6.0, 0.0, 78.5])

    # 10. Front Bumper, Rear Bumper & Left/Right Protective Side Rails
    add("component.insert_design", path=str(parts_dir / "front_bumper.scprt"), translate=[-75.0, 0.0, 0.0])
    add("component.insert_design", path=str(parts_dir / "rear_bumper.scprt"), translate=[75.0, 0.0, 0.0])
    for idx, sy in enumerate((1, -1)):
        ang = 0.0 if sy == 1 else 180.0
        mat = rot_z_matrix(ang, 0.0, sy * 52.5, 0.0)
        add("component.insert_design", path=str(parts_dir / "side_rail_guard.scprt"),
            reuse=(idx > 0), matrix=mat)

    # 11. Kinematic Grounding & True Mechanical Joints
    add("occurrence.ground", occurrence="lower_chassis:1", grounded=True)

    fixed_frame_occurrences = [
        "lower_chassis:1",
        "n20_motor_bracket:1", "n20_motor_bracket:2", "n20_motor_bracket:3", "n20_motor_bracket:4",
        "n20_motor_ref:1", "n20_motor_ref:2", "n20_motor_ref:3", "n20_motor_ref:4",
        "bms_mount_plate:1",
        "deck_standoff:1", "deck_standoff:2", "deck_standoff:3", "deck_standoff:4",
        "electronics_deck:1", "esp32_c3_mount:1",
        "upper_standoff:1", "upper_standoff:2", "upper_standoff:3", "upper_standoff:4",
        "upper_cover:1", "camera_tilt_base:1", "ultrasonic_bracket:1",
        "lidar_riser:1", "lidar_riser:2", "lidar_riser:3", "lidar_riser:4",
        "lidar_expansion_plate:1",
        "front_bumper:1", "rear_bumper:1",
        "side_rail_guard:1", "side_rail_guard:2",
    ]
    add("joint.rigid_group", occurrences=fixed_frame_occurrences)

    # 4x Revolute wheel axles + rigid bolted wheel-to-hub joints + skid-steer differential links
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

    # Adjustable Camera Tilt Revolute Joint (-25 deg downward to +35 deg upward)
    add(
        "joint.as_built",
        type="revolute",
        name="Camera_Tilt_Hinge",
        a="camera_tilt_base:1",
        b="camera_tilt_cradle:1",
        at={"occurrence": "camera_tilt_base:1", "point": [-57.0, 0.0, 55.5], "z": [0.0, 1.0, 0.0]},
        limits=[[-25.0, 35.0]],
    )

    # Rear-Extractable Removable Battery Drawer Slider Joint (0 mm latched .. +72 mm extracted out rear!)
    add(
        "joint.as_built",
        type="slider",
        name="Battery_Drawer_Slide",
        a="lower_chassis:1",
        b="battery_tray:1",
        at={"occurrence": "lower_chassis:1", "point": [0.0, 0.0, 4.0], "z": [1.0, 0.0, 0.0]},
        limits=[[0.0, 72.0]],
    )
    add(
        "joint.as_built",
        type="rigid",
        name="BatteryPack_Strap",
        a="battery_tray:1",
        b="battery_pack_ref:1",
    )

    # 12. Native Coaxial & Modular Exploded Assembly View
    explode_moves = [
        {"occurrence": "lower_chassis:1", "translate": [0, 0, -24]},
        {"occurrence": "n20_motor_bracket:1", "translate": [-8, -14, -10]},
        {"occurrence": "n20_motor_bracket:2", "translate": [8, -14, -10]},
        {"occurrence": "n20_motor_bracket:3", "translate": [-8, 14, -10]},
        {"occurrence": "n20_motor_bracket:4", "translate": [8, 14, -10]},
        {"occurrence": "n20_motor_ref:1", "translate": [-8, -14, 4]},
        {"occurrence": "n20_motor_ref:2", "translate": [8, -14, 4]},
        {"occurrence": "n20_motor_ref:3", "translate": [-8, 14, 4]},
        {"occurrence": "n20_motor_ref:4", "translate": [8, 14, 4]},
        {"occurrence": "wheel_hub:1", "translate": [-8, -42, 4]},
        {"occurrence": "wheel_hub:2", "translate": [8, -42, 4]},
        {"occurrence": "wheel_hub:3", "translate": [-8, 42, 4]},
        {"occurrence": "wheel_hub:4", "translate": [8, 42, 4]},
        {"occurrence": "wheel_tyre:1", "translate": [-8, -74, 4]},
        {"occurrence": "wheel_tyre:2", "translate": [8, -74, 4]},
        {"occurrence": "wheel_tyre:3", "translate": [-8, 74, 4]},
        {"occurrence": "wheel_tyre:4", "translate": [8, 74, 4]},
        {"occurrence": "battery_tray:1", "translate": [76, 0, -16]},
        {"occurrence": "battery_pack_ref:1", "translate": [76, 0, 2]},
        {"occurrence": "bms_mount_plate:1", "translate": [0, 22, -6]},
        {"occurrence": "side_rail_guard:1", "translate": [0, 36, -22]},
        {"occurrence": "side_rail_guard:2", "translate": [0, -36, -22]},
        {"occurrence": "front_bumper:1", "translate": [-54, 0, -24]},
        {"occurrence": "rear_bumper:1", "translate": [42, 0, -24]},
        {"occurrence": "ultrasonic_bracket:1", "translate": [-32, 0, -10]},
        {"occurrence": "deck_standoff:1", "translate": [-6, -6, 8]},
        {"occurrence": "deck_standoff:2", "translate": [-6, 6, 8]},
        {"occurrence": "deck_standoff:3", "translate": [6, -6, 8]},
        {"occurrence": "deck_standoff:4", "translate": [6, 6, 8]},
        {"occurrence": "electronics_deck:1", "translate": [0, 0, 32]},
        {"occurrence": "esp32_c3_mount:1", "translate": [14, -10, 54]},
        {"occurrence": "camera_tilt_base:1", "translate": [-14, 0, 52]},
        {"occurrence": "camera_tilt_cradle:1", "translate": [-36, 0, 56]},
        {"occurrence": "upper_standoff:1", "translate": [-6, -6, 64]},
        {"occurrence": "upper_standoff:2", "translate": [-6, 6, 64]},
        {"occurrence": "upper_standoff:3", "translate": [6, -6, 64]},
        {"occurrence": "upper_standoff:4", "translate": [6, 6, 64]},
        {"occurrence": "upper_cover:1", "translate": [0, 0, 86]},
        {"occurrence": "lidar_riser:1", "translate": [-4, -4, 106]},
        {"occurrence": "lidar_riser:2", "translate": [-4, 4, 106]},
        {"occurrence": "lidar_riser:3", "translate": [4, -4, 106]},
        {"occurrence": "lidar_riser:4", "translate": [4, 4, 106]},
        {"occurrence": "lidar_expansion_plate:1", "translate": [0, 0, 126]},
    ]
    add("explode.create", name="Exploded Assembly", moves=explode_moves)
    add("document.metadata.set", values={
        "part_number": "R3-ASM-001",
        "description": "Semi-Open Modular 4WD N20 Robotic Rover — Complete Constrained SolidCraft Assembly",
    })

    asm_script = scripts_dir / "modular_n20_rover_assembly.json"
    asm_script.write_text(json.dumps({"commands": cmds}, indent=2) + "\n")

    mcp.execute("file.new", name="modular_n20_rover_assembly")
    mcp.call_tool("batch", {"commands": cmds, "verbose": False, "report": True})

    # --- ENGINEERING VALIDATION SUITE ---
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
    stability_res = mcp.execute(
        "assembly.stability",
        contacts=[
            {"point": [-52.0, -63.5, -12.0]},
            {"point": [52.0, -63.5, -12.0]},
            {"point": [-52.0, 63.5, -12.0]},
            {"point": [52.0, 63.5, -12.0]},
        ],
    )

    # Motion Study 1: Full 360-deg 4-Wheel Rotation Sweep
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
            "lower_chassis:1",
            "n20_motor_bracket:1", "n20_motor_bracket:2", "n20_motor_bracket:3", "n20_motor_bracket:4",
            "electronics_deck:1", "front_bumper:1", "rear_bumper:1",
            "side_rail_guard:1", "side_rail_guard:2", "ultrasonic_bracket:1",
        ],
        budget_s=60,
    )

    # Motion Study 2: Camera Tilt Adjustment Sweep (-25 deg to +35 deg)
    mcp.execute(
        "motion.study",
        name="CameraTiltSweep",
        steps=12,
        keys=[
            {"joint": "Camera_Tilt_Hinge", "points": [[0, -25], [12, 35]]},
        ],
    )
    cam_motion_res = mcp.execute(
        "motion.interference",
        study="CameraTiltSweep",
        occurrences=["camera_tilt_cradle:1"],
        against=[
            "camera_tilt_base:1", "electronics_deck:1", "upper_cover:1",
            "lidar_expansion_plate:1", "ultrasonic_bracket:1", "front_bumper:1",
        ],
        budget_s=60,
    )

    # Motion Study 3: Rear Removable Battery Drawer Extraction Sweep (0 mm to +72 mm)
    mcp.execute(
        "motion.study",
        name="BatteryDrawerExtraction",
        steps=12,
        keys=[
            {"joint": "Battery_Drawer_Slide", "points": [[0, 0], [12, 72]]},
        ],
    )
    batt_motion_res = mcp.execute(
        "motion.interference",
        study="BatteryDrawerExtraction",
        occurrences=["battery_tray:1", "battery_pack_ref:1"],
        against=[
            "lower_chassis:1", "rear_bumper:1", "electronics_deck:1",
            "n20_motor_bracket:2", "n20_motor_bracket:4",
            "n20_motor_ref:2", "n20_motor_ref:4",
            "deck_standoff:3", "deck_standoff:4", "bms_mount_plate:1",
        ],
        budget_s=60,
    )

    # Save native .scasm assembly + export STEP & STL
    scasm_path = OUT_ROOT / "modular_n20_rover_assembly.scasm"
    mcp.execute("file.save", path=str(scasm_path))
    mcp.execute("file.export", path=str(step_dir / "modular_n20_rover_assembly.step"))
    mcp.execute("file.export", path=str(stl_dir / "modular_n20_rover_assembly.stl"))

    # Multi-part Parametric Rebuild Tests across key configurable dimensions
    param_tests = []
    for pfile, pset in [
        ("lower_chassis.scprt", {"CHASSIS_L": "160 mm", "CHASSIS_W": "112 mm"}),
        ("n20_motor_bracket.scprt", {"N20_GBOX_L": "11 mm", "N20_CAN_L": "20 mm"}),
        ("battery_tray.scprt", {"BATT_CAV_L": "68 mm", "BATT_CAV_W": "32 mm"}),
        ("wheel_tyre.scprt", {"WHEEL_D": "54 mm", "WHEEL_W": "18 mm"}),
        ("lidar_expansion_plate.scprt", {"PLATE_SIZE": "94 mm", "SLOT_R_OUT": "38 mm"}),
    ]:
        mcp.execute("doc.open", path=str(parts_dir / pfile))
        chk = mcp.call_tool("check_parameters", {"set": pset})
        param_tests.append({
            "part": pfile,
            "tested_parameters": pset,
            "errors": chk.get("errors", []),
            "pass": not bool(chk.get("errors")),
        })

    # Assert strict validation gates
    assert interference_res["count"] == 0 and not interference_res["unchecked"], \
        f"Static interference failure: {interference_res}"
    assert not joints_res.get("conflicts") and not joints_res.get("floating"), \
        f"Kinematic joint issues: conflicts={joints_res.get('conflicts')}, floating={joints_res.get('floating')}"
    assert wheel_motion_res.get("clear") is True and not wheel_motion_res.get("truncated"), \
        f"Wheel 360 sweep collision: {wheel_motion_res}"
    assert cam_motion_res.get("clear") is True and not cam_motion_res.get("truncated"), \
        f"Camera tilt sweep collision: {cam_motion_res}"
    assert batt_motion_res.get("clear") is True and not batt_motion_res.get("truncated"), \
        f"Battery drawer extraction collision: {batt_motion_res}"
    assert stability_res.get("stable") is True, f"Stability check failed: {stability_res}"
    assert all(t["pass"] for t in param_tests), f"Parametric rebuild test failed: {param_tests}"

    com = mass_res.get("total", {}).get("center_of_mass") or measure_res.get("total", {}).get("center_of_mass")
    total_mass = round(mass_res.get("total", {}).get("mass_g", measure_res["total"]["mass_g"]), 2)

    report = {
        "vehicle": "Car 3 — Semi-Open Modular 4WD N20 Robotic Rover",
        "native_assembly": "modular_n20_rover_assembly.scasm",
        "assembly_bounds_mm": {"min": asm_min, "max": asm_max, "extents": asm_ext},
        "ground_clearance_mm": round(-asm_min[2], 4),
        "total_bodies": measure_res["body_count"],
        "total_volume_mm3": round(measure_res["total"]["volume_mm3"], 2),
        "estimated_mass_g_with_motor_and_3s_placeholder": total_mass,
        "center_of_mass_mm": [round(x, 3) for x in com] if com else None,
        "static_interference": {
            "count": interference_res["count"],
            "unchecked": interference_res["unchecked"],
            "pairs_candidate": interference_res.get("pairs_candidate"),
            "pass": True,
        },
        "kinematics": {
            "grounded": joints_res.get("fixed"),
            "joint_count": len(joints_res.get("joints", [])),
            "motion_links": len(joints_res.get("links", [])),
            "conflicts": joints_res.get("conflicts", []),
            "floating": joints_res.get("floating", []),
            "wheel_360_sweep_clear": wheel_motion_res.get("clear"),
            "camera_tilt_minus25_to_plus35_clear": cam_motion_res.get("clear"),
            "battery_drawer_72mm_rear_extraction_clear": batt_motion_res.get("clear"),
            "pass": True,
        },
        "stability": {
            "stable": stability_res.get("stable"),
            "margin_mm": round(stability_res.get("margin_mm", 0.0), 3),
        },
        "parametric_rebuild_tests": param_tests,
        "bom": bom_res,
        "parts": part_reports,
    }
    (val_dir / "validation_report.json").write_text(json.dumps(report, indent=2) + "\n")
    return report


if __name__ == "__main__":
    with SolidCraftMCPSession() as mcp:
        part_reports = []
        for fn, pr in ALL_PART_BUILDERS:
            part, bbox = fn()
            rep = mcp.build_and_verify_part(part, OUT_ROOT, bbox, printable=pr)
            part_reports.append(rep)
        asm_rep = build_assembly_and_validate(mcp, part_reports)
        print(json.dumps({
            "extents_mm": asm_rep["assembly_bounds_mm"]["extents"],
            "bbox_min_mm": asm_rep["assembly_bounds_mm"]["min"],
            "bbox_max_mm": asm_rep["assembly_bounds_mm"]["max"],
            "ground_clearance_mm": asm_rep["ground_clearance_mm"],
            "total_bodies": asm_rep["total_bodies"],
            "mass_g": asm_rep["estimated_mass_g_with_motor_and_3s_placeholder"],
            "center_of_mass_mm": asm_rep["center_of_mass_mm"],
            "stability_margin_mm": asm_rep["stability"]["margin_mm"],
            "static_interferences": asm_rep["static_interference"]["count"],
            "wheel_360_clear": asm_rep["kinematics"]["wheel_360_sweep_clear"],
            "camera_tilt_clear": asm_rep["kinematics"]["camera_tilt_minus25_to_plus35_clear"],
            "battery_slide_clear": asm_rep["kinematics"]["battery_drawer_72mm_rear_extraction_clear"],
            "param_tests_passed": len(asm_rep["parametric_rebuild_tests"]),
        }, indent=2))
