#!/usr/bin/env python3
"""
Step 7A — Generate 10 High-Resolution Apple Metal PBR Engineering Views,
Native SolidCraft ISO A2 Dimensioned Assembly Engineering Drawing (PDF/SVG/DXF/PNG),
ISO A3 Lower Chassis Dimensioned Drawing, Exact CoM Calculation, and Independent STL/STEP Audit.
"""
import json
import struct
from pathlib import Path

from car3_common import OUT_ROOT, SolidCraftMCPSession, snapshot_cli


def compute_exact_com_and_update_report(mcp: SolidCraftMCPSession, scasm_path: Path) -> dict:
    mcp.execute("doc.open", path=str(scasm_path))
    mp = mcp.execute("assembly.mass_properties", every_placement=True)
    total_kg = 0.0
    wx, wy, wz = 0.0, 0.0, 0.0
    structural_only_kg = 0.0
    for occ in mp.get("occurrences", []):
        m = occ.get("mass")
        if not m or not m.get("mass_kg"):
            continue
        kg = m["mass_kg"]
        c = m["center_of_mass_mm"]
        total_kg += kg
        wx += kg * c[0]
        wy += kg * c[1]
        wz += kg * c[2]
        oname = str(occ.get("name", ""))
        if "ref" not in oname:
            structural_only_kg += kg

    com_mm = [round(wx / total_kg, 3), round(wy / total_kg, 3), round(wz / total_kg, 3)] if total_kg > 0 else [0, 0, 0]

    val_path = OUT_ROOT / "validation" / "validation_report.json"
    rep = json.loads(val_path.read_text())
    rep["center_of_mass_mm"] = com_mm
    rep["center_of_mass_height_above_ground_mm"] = round(com_mm[2] + 12.0, 3)
    rep["estimated_printed_structure_mass_g"] = round(structural_only_kg * 1000.0, 2)
    rep["estimated_mass_g_with_motor_and_3s_placeholder"] = round(total_kg * 1000.0, 2)
    val_path.write_text(json.dumps(rep, indent=2) + "\n")
    return {
        "center_of_mass_mm": com_mm,
        "center_of_mass_above_ground_mm": round(com_mm[2] + 12.0, 3),
        "printed_structure_mass_g": round(structural_only_kg * 1000.0, 2),
        "assembled_with_motors_and_3s_ref_mass_g": round(total_kg * 1000.0, 2),
    }


def render_all_10_views(mcp: SolidCraftMCPSession, scasm_path: Path) -> list[str]:
    renders_dir = OUT_ROOT / "renders"
    scripts_dir = OUT_ROOT / "scripts"
    renders_dir.mkdir(parents=True, exist_ok=True)

    # Read body names from assembly measure
    mcp.execute("doc.open", path=str(scasm_path))
    meas = mcp.call_tool("measure", {})
    body_names = [b["name"] for b in meas["bodies"]]

    # 1..6: Orthographic & Isometric views (CAD Front = -X -> SolidCraft 'left' looks along +X from -X)
    ortho_views = [
        ("01_isometric.png", "iso"),
        ("02_front.png", "left"),
        ("03_rear.png", "right"),
        ("04_left_side.png", "front"),
        ("05_right_side.png", "back"),
        ("06_top.png", "top"),
    ]
    for fname, vname in ortho_views:
        if not (renders_dir / fname).exists():
            snapshot_cli(scasm_path, renders_dir / fname, view=vname, width=1600, height=1100)

    # 7: Exploded Assembly view
    exp_sc = scripts_dir / "view_07_exploded.json"
    exp_sc.write_text(json.dumps({"commands": [
        {"command": "explode.show", "params": {"view": "Exploded Assembly"}}
    ]}, indent=2) + "\n")
    if not (renders_dir / "07_exploded_assembly.png").exists():
        snapshot_cli(scasm_path, renders_dir / "07_exploded_assembly.png", view="iso", script_path=exp_sc, width=1600, height=1150)

    # 8: Open Electronics View (hide upper_cover, upper_standoff, lidar_riser, lidar_expansion_plate)
    hide_top = [n for n in body_names if n.startswith(("UpperCover", "UpperStandoff", "LidarRiser", "LidarExpansionPlate"))]
    open_elec_sc = scripts_dir / "view_08_open_electronics.json"
    open_elec_sc.write_text(json.dumps({"commands": [
        {"command": "browser.visibility", "params": {"items": hide_top, "visible": False}}
    ]}, indent=2) + "\n")
    if not (renders_dir / "08_open_electronics_view.png").exists():
        snapshot_cli(scasm_path, renders_dir / "08_open_electronics_view.png", view="iso", script_path=open_elec_sc, width=1600, height=1100)

    # 9: Lower Chassis, Configurable N20 Drivetrain, Battery & Isolated 3S BMS View
    hide_upper_all = [n for n in body_names if n.startswith((
        "UpperCover", "UpperStandoff", "LidarRiser", "LidarExpansionPlate",
        "ElectronicsDeck", "Esp32C3Mount", "CameraTiltBase", "CameraTiltCradle",
    ))]
    lower_sc = scripts_dir / "view_09_lower_chassis_view.json"
    lower_sc.write_text(json.dumps({"commands": [
        {"command": "browser.visibility", "params": {"items": hide_upper_all, "visible": False}}
    ]}, indent=2) + "\n")
    if not (renders_dir / "09_lower_drivetrain_battery_bms_view.png").exists():
        snapshot_cli(scasm_path, renders_dir / "09_lower_drivetrain_battery_bms_view.png", view="iso", script_path=lower_sc, width=1600, height=1100)

    # 10: Serviceability Kinematic View — Rear Battery Drawer Slid Out +60 mm & Camera Tilted -15 deg!
    serv_sc = scripts_dir / "view_10_serviceability_kinematics.json"
    serv_sc.write_text(json.dumps({"commands": [
        {"command": "joint.drive", "params": {"joint": "Battery_Drawer_Slide", "value": 60}},
        {"command": "joint.drive", "params": {"joint": "Camera_Tilt_Hinge", "value": -15}},
    ]}, indent=2) + "\n")
    if not (renders_dir / "10_serviceability_battery_extracted.png").exists():
        snapshot_cli(scasm_path, renders_dir / "10_serviceability_battery_extracted.png", view="iso", script_path=serv_sc, width=1600, height=1100)

    return sorted(p.name for p in renders_dir.glob("*.png"))


def build_native_dimensioned_drawings(mcp: SolidCraftMCPSession, scasm_path: Path) -> dict:
    drawings_dir = OUT_ROOT / "drawings"
    drawings_dir.mkdir(parents=True, exist_ok=True)

    # Rebuild clean assembly from saved script so drawing generation is 100% idempotent
    asm_script = json.loads((OUT_ROOT / "scripts" / "modular_n20_rover_assembly.json").read_text())
    mcp.execute("file.new", name="modular_n20_rover_assembly")
    mcp.call_tool("batch", {"commands": asm_script["commands"], "verbose": False, "report": False})
    mp = mcp.execute("assembly.mass_properties", every_placement=True)
    occ_by_name = {o["name"]: o["occurrence"] for o in mp.get("occurrences", []) if o.get("name")}

    # Create ISO A2 Assembly Drawing with 3rd-angle orthographic + isometric views
    drw = mcp.execute(
        "drawing.create",
        name="Semi-Open Modular 4WD N20 Rover — General Arrangement",
        template="iso-a2-assembly",
        first_sheet_name="GA & Envelope Dimensions",
        standard_views=False,
        units="mm",
        projection="third",
        reply="short",
    )
    sheet_id = drw["sheets"][0]["id"]

    # Place Side View ('front' looks from -Y -> shows full X-Z side profile [-87..+87, -12..+82.5]!),
    # Top View ('above' -> shows full X-Y plan [-87..+87, -71.5..+71.5]!),
    # Front/End View ('left' -> shows Rover Front Y-Z [-71.5..+71.5, -12..+82.5]!), and Isometric View!
    std = mcp.execute(
        "drawing.view.standard",
        sheet=sheet_id,
        view="front",
        scale="1:1",
        iso=True,
    )
    # Check if 1:1 had any view outside; if so, switch cleanly to 1:2 or fitted
    if std.get("outside"):
        mcp.execute("edit.undo")
        std = mcp.execute(
            "drawing.view.standard",
            sheet=sheet_id,
            view="front",
            iso=True,
        )

    v_side = std["view"]
    v_top = std["top"]
    v_right = std["right"]

    id_fb = occ_by_name["front_bumper:1"]
    id_rb = occ_by_name["rear_bumper:1"]
    id_lc = occ_by_name["lower_chassis:1"]
    id_lp = occ_by_name["lidar_expansion_plate:1"]
    id_uc = occ_by_name["upper_cover:1"]
    id_ed = occ_by_name["electronics_deck:1"]
    id_w_fl = occ_by_name["wheel_tyre:1"]
    id_w_rl = occ_by_name["wheel_tyre:2"]
    id_w_fr = occ_by_name["wheel_tyre:3"]

    added_dims = []

    def try_dim(view_id: str, label: str, kind: dict, offset_mm: float = 12.0, override_text: str = None):
        params = {"view": view_id, "kind": kind, "offset_mm": offset_mm, "decimals": 1}
        if override_text:
            params["override_text"] = override_text
        res = mcp.execute("drawing.dimension.add", **params)
        added_dims.append({"label": label, "value": res.get("value"), "text": res.get("text") or res.get("measured_text"), "status": res.get("status")})

    # --- SIDE VIEW (X horizontal [-87..+87], Z vertical [-12..+82.5]) DIMENSIONS ---
    # Bottom horizontal stack: -10, -21, -32 mm below tyre bottom (Z = -12)
    # 1. Preserved Lower Chassis Length (150.0 mm: X=-75 to X=+75, picked at Z=+2 -> offset -(14+10) = -24)
    try_dim(
        v_side, "Chassis Length (Preserved)",
        {"faces": {
            "a": {"point": [-75.0, 0.0, 2.0], "path": [id_lc]},
            "b": {"point": [75.0, 0.0, 2.0], "path": [id_lc]},
            "direction": "horizontal",
        }},
        offset_mm=-24.0,
        override_text="CHASSIS {value}",
    )
    # 2. Wheelbase (104.0 mm: Front Axle X=-52.0 to Rear Axle X=+52.0, picked at Z=+13 -> offset -(25+21) = -46)
    try_dim(
        v_side, "Wheelbase",
        {"linear": {
            "a": {"centre": [-52.0, -71.5, 15.0], "path": [id_w_fl]},
            "b": {"centre": [52.0, -71.5, 15.0], "path": [id_w_rl]},
            "direction": "horizontal",
        }},
        offset_mm=-46.0,
        override_text="WHEELBASE {value}",
    )
    # 3. Overall Rover Length (174.0 mm: Front Bumper X=-87 to Rear Bumper X=+87, picked at Z=+2.5 -> offset -41)
    try_dim(
        v_side, "Overall Length",
        {"faces": {
            "a": {"point": [-87.0, 0.0, 3.0], "path": [id_fb]},
            "b": {"point": [87.0, 0.0, 2.0], "path": [id_rb]},
            "direction": "horizontal",
        }},
        offset_mm=-41.0,
        override_text="OVERALL {value}",
    )
    # Left exterior vertical stack (inside A2 left border, outside front bumper X = -87)
    # 4. Electronics Deck Top Height above Chassis Underside (43.5 mm, picked at X=0 -> +94 = 7 mm left of X=-87)
    try_dim(
        v_side, "Electronics Deck Datum",
        {"faces": {
            "a": {"point": [0.0, 0.0, 0.0], "path": [id_lc]},
            "b": {"point": [0.0, -2.0, 43.5], "path": [id_ed]},
            "direction": "vertical",
        }},
        offset_mm=94.0,
        override_text="DECK {value}",
    )
    # 5. Overall Height (94.5 mm: Wheel ground tangent Z=-12.0 at X=-52 -> +48 = 13 mm left of X=-87)
    try_dim(
        v_side, "Overall Height",
        {"faces": {
            "a": {"point": [-52.0, -63.5, -12.0], "path": [id_w_fl]},
            "b": {"point": [20.0, 12.0, 82.5], "path": [id_lp]},
            "direction": "vertical",
        }},
        offset_mm=48.0,
        override_text="H {value}",
    )
    # Right exterior vertical stack (outside rear bumper X = +87)
    # 6. Axle Z & Static Ground Clearance (13.0 mm axle Z -> exact 12.0 mm clearance with Ø50 wheel)
    try_dim(
        v_side, "Axle Height above Chassis Datum",
        {"linear": {
            "a": {"centre": [52.0, -71.5, 15.0], "path": [id_w_rl]},
            "b": [69.0, -52.5, 0.0],
            "direction": "vertical",
        }},
        offset_mm=-28.0,
        override_text="AXLE {value} (CLR 12.0)",
    )
    # 7. Wheel Outer Diameter (Ø50.0 mm via radial dimension on rear tyre outer arc)
    try_dim(
        v_side, "Wheel Diameter",
        {"radial": {
            "edge": {"point": [52.0, -71.5, 38.0], "path": [id_w_rl]},
            "diameter": True,
        }},
        offset_mm=16.0,
    )

    # --- TOP VIEW (X horizontal [-87..+87], Y vertical [-71.5..+71.5]) DIMENSIONS ---
    # 8. Preserved Lower Chassis Width (105.0 mm: picked at X=0 -> -98 places it 11 mm right of X=+87!)
    try_dim(
        v_top, "Chassis Width (Preserved)",
        {"faces": {
            "a": {"point": [0.0, -52.5, 2.0], "path": [id_lc]},
            "b": {"point": [0.0, 52.5, 2.0], "path": [id_lc]},
            "direction": "vertical",
        }},
        offset_mm=-98.0,
        override_text="CHASSIS W {value}",
    )
    # 9. LiDAR Expansion Platform Size (86.0 mm: picked at X=+6 -> -103 places it 22 mm right of X=+87!)
    try_dim(
        v_top, "LiDAR Platform Width",
        {"faces": {
            "a": {"point": [6.0, -43.0, 80.5], "path": [id_lp]},
            "b": {"point": [6.0, 43.0, 80.5], "path": [id_lp]},
            "direction": "vertical",
        }},
        offset_mm=-103.0,
        override_text="LIDAR DECK {value}",
    )

    # --- RIGHT/END VIEW (Y horizontal [-71.5..+71.5], Z vertical [-12..+82.5]) DIMENSIONS ---
    # 10. Overall Width Tyre-to-Tyre (143.0 mm: horizontal ABOVE End View, completely clear of title block!)
    try_dim(
        v_right, "Overall Width (Tyre-to-Tyre)",
        {"faces": {
            "a": {"point": [-30.5, -71.5, 13.0], "path": [id_w_fl]},
            "b": {"point": [-30.5, 71.5, 13.0], "path": [id_w_fr]},
            "direction": "horizontal",
        }},
        offset_mm=80.0,
        override_text="OVERALL WIDTH {value}",
    )
    # 11. Wheel Width (16.0 mm: Y=55.5 to Y=71.5 at Z=13 -> +36 places it cleanly ABOVE the right tyre!)
    try_dim(
        v_right, "Wheel Width",
        {"faces": {
            "a": {"point": [-30.5, 55.5, 13.0], "path": [id_w_fr]},
            "b": {"point": [-30.5, 71.5, 13.0], "path": [id_w_fr]},
            "direction": "horizontal",
        }},
        offset_mm=36.0,
        override_text="TYRE W {value}",
    )
    # 12. Upper Cover Elevation (68.5 mm above chassis underside, picked at Y=0 -> +83 places it 11.5 mm left of tyre!)
    try_dim(
        v_right, "Upper Cover Height",
        {"faces": {
            "a": {"point": [0.0, 0.0, 0.0], "path": [id_lc]},
            "b": {"point": [25.0, 0.0, 68.5], "path": [id_uc]},
            "direction": "vertical",
        }},
        offset_mm=83.0,
        override_text="COVER {value}",
    )

    # Engineering Specifications Note on Sheet (positioned cleanly in lower-left corner clear of dimensions)
    mcp.execute(
        "drawing.note.add",
        anchor={"sheet": sheet_id},
        at=[20.0, 29.0],
        cap_mm=2.5,
        content=(
            "ENGINEERING NOTES (ALL DIMENSIONS IN MM):\n"
            "1. PRESERVED BASELINE: LOWER CHASSIS 150.0 x 105.0 x 4.0 MM, WHEELBASE 104.0 MM (AXLES X = +-52.0 MM).\n"
            "2. DRIVETRAIN: 4x 12V N20 GEARED DC MOTORS IN CONFIGURABLE REINFORCED BRACKETS; TRACK WIDTH 127.0 MM.\n"
            "3. POWER: REAR-EXTRACTABLE BATTERY DRAWER (76x36 MM CAVITY, 3S PLACEHOLDER) + ISOLATED RIGHT-BAY 3S BMS PLATE.\n"
            "4. ELECTRONICS: REMOVABLE ESP32-C3 MINI CARRIER (REAR USB-C & RF CUTOUT), DUAL DRIVER BAYS, REAR KCD11 SWITCH.\n"
            "5. SENSORS: VIBRATION-ISOLATED TILT CAMERA (-25..+35 DEG), 26 MM PITCH ULTRASONIC (FRONT + OPT REAR), 360 LIDAR DECK.\n"
            "6. MANUFACTURING: FDM 3D PRINTED PETG / TPU 95A; ZERO OVERHANG SUPPORTS; M3 FASTENERS & BRASS HEAT-SET INSERTS."
        ),
    )

    chk = mcp.execute("drawing.check", sheet=sheet_id)

    # Save the assembly with its embedded native 2D engineering drawing under BOTH canonical filenames!
    mcp.execute("file.save", path=str(scasm_path))
    cute_alias_path = scasm_path.parent / "cute_rover_assembly.scasm"
    mcp.execute("file.save", path=str(cute_alias_path))

    # Export vector PDF, SVG, DXF, and 300-DPI PNG
    pdf_path = drawings_dir / "modular_n20_rover_GA_drawing.pdf"
    png_path = drawings_dir / "modular_n20_rover_GA_drawing.png"
    svg_path = drawings_dir / "modular_n20_rover_GA_drawing.svg"
    dxf_path = drawings_dir / "modular_n20_rover_GA_drawing.dxf"

    mcp.execute("drawing.export", sheet=sheet_id, format="pdf", path=str(pdf_path))
    mcp.execute("drawing.export", sheet=sheet_id, format="png", dpi=220, colour="rgb", paper="white", path=str(png_path))
    mcp.execute("drawing.export", sheet=sheet_id, format="svg", path=str(svg_path))
    mcp.execute("drawing.export", sheet=sheet_id, format="dxf", path=str(dxf_path))

    # Also rebuild clean lower_chassis.scprt before adding its ISO A3 detail drawing
    lc_path = OUT_ROOT / "parts" / "lower_chassis.scprt"
    lc_script = json.loads((OUT_ROOT / "scripts" / "lower_chassis.json").read_text())
    mcp.execute("file.new", name="lower_chassis")
    mcp.call_tool("batch", {"commands": lc_script["commands"], "verbose": False, "report": False})
    lc_drw = mcp.execute(
        "drawing.create",
        name="Lower Chassis Plate — Manufacturing & Hole Pattern",
        template="iso-a3-part",
        first_sheet_name="Lower Chassis Detail",
        standard_views=False,
        units="mm",
        projection="third",
        reply="short",
    )
    lc_sheet = lc_drw["sheets"][0]["id"]
    lc_std = mcp.execute("drawing.view.standard", sheet=lc_sheet, view="front", scale="1:1", iso=True)
    if lc_std.get("outside"):
        mcp.execute("edit.undo")
        lc_std = mcp.execute("drawing.view.standard", sheet=lc_sheet, view="front", iso=True)
    lc_front_v = lc_std["view"]
    lc_top_v = lc_std["top"]
    mcp.execute(
        "drawing.dimension.add",
        view=lc_front_v,
        kind={"faces": {"a": [-75.0, 0.0, 2.0], "b": [75.0, 0.0, 2.0], "direction": "horizontal"}},
        offset_mm=-14.0,
        decimals=1,
        override_text="CHASSIS L {value}",
    )
    mcp.execute(
        "drawing.dimension.add",
        view=lc_front_v,
        kind={"faces": {"a": [0.0, 0.0, 0.0], "b": [0.0, 0.0, 4.0], "direction": "vertical"}},
        offset_mm=-86.0,
        decimals=1,
        override_text="PLATE T {value}",
    )
    mcp.execute(
        "drawing.dimension.add",
        view=lc_top_v,
        kind={"faces": {"a": [0.0, -52.5, 2.0], "b": [0.0, 52.5, 2.0], "direction": "vertical"}},
        offset_mm=-85.0,
        decimals=1,
        override_text="CHASSIS W {value}",
    )
    mcp.execute("file.save", path=str(lc_path))
    lc_pdf = drawings_dir / "lower_chassis_detail_drawing.pdf"
    lc_png = drawings_dir / "lower_chassis_detail_drawing.png"
    mcp.execute("drawing.export", sheet=lc_sheet, format="pdf", path=str(lc_pdf))
    mcp.execute("drawing.export", sheet=lc_sheet, format="png", dpi=220, colour="rgb", paper="white", path=str(lc_png))

    # Save the assembly again after lower_chassis.scprt's detail drawing is saved so all component link hashes are 100% current!
    for alias in (scasm_path, scasm_path.parent / "cute_rover_assembly.scasm"):
        mcp.execute("doc.open", path=str(alias))
        mcp.execute("component.update_links")
        mcp.execute("file.save", path=str(alias))

    return {
        "ga_scale": std["scale"],
        "dimensions_added": added_dims,
        "drawing_check_counts": chk.get("counts", []),
        "exported_files": sorted(p.name for p in drawings_dir.iterdir() if p.is_file()),
    }


def verify_stl_and_step_exports() -> dict:
    stl_dir = OUT_ROOT / "exports" / "stl"
    step_dir = OUT_ROOT / "exports" / "step"
    stl_files = sorted(stl_dir.glob("*.stl"))
    step_files = sorted(step_dir.glob("*.step"))

    stl_checks = []
    for sf in stl_files:
        data = sf.read_bytes()
        # Check binary or ASCII STL min Z
        is_part = sf.name != "modular_n20_rover_assembly.stl"
        z_min = float("inf")
        z_max = float("-inf")
        tri_count = 0
        if not data.startswith(b"solid ") or len(data) == 84 + 50 * struct.unpack_from("<I", data, 80)[0]:
            tri_count = struct.unpack_from("<I", data, 80)[0]
            off = 84
            for _ in range(tri_count):
                vals = struct.unpack_from("<12fH", data, off)
                for vz in (vals[5], vals[8], vals[11]):
                    if vz < z_min:
                        z_min = vz
                    if vz > z_max:
                        z_max = vz
                off += 50
        else:
            for line in data.decode("utf-8", errors="ignore").splitlines():
                s = line.strip()
                if s.startswith("vertex "):
                    parts = s.split()
                    vz = float(parts[3])
                    tri_count += 1
                    z_min = min(z_min, vz)
                    z_max = max(z_max, vz)
            tri_count //= 3
        if is_part and abs(z_min) > 0.02:
            raise RuntimeError(f"Printable STL {sf.name} not bed-oriented at Z=0! z_min={z_min}")
        stl_checks.append({
            "file": sf.name,
            "triangles": tri_count,
            "z_min_mm": round(z_min, 4),
            "z_max_mm": round(z_max, 4),
            "bed_oriented": abs(z_min) <= 0.02 if is_part else None,
        })

    step_checks = []
    for st in step_files:
        txt = st.read_text(errors="ignore")
        has_brep = "MANIFOLD_SOLID_BREP" in txt
        if not has_brep:
            raise RuntimeError(f"STEP file {st.name} missing MANIFOLD_SOLID_BREP!")
        step_checks.append({"file": st.name, "bytes": st.stat().st_size, "manifold_solid_brep": True})

    # Clean up any .bak files SolidCraft leaves when re-saving (skip baseline_v1_original backup)
    for bak in OUT_ROOT.rglob("*.bak"):
        if "baseline_v1_original" not in bak.parts:
            bak.unlink(missing_ok=True)

    return {
        "stl_count": len(stl_checks),
        "printable_part_stls_at_z0": sum(1 for c in stl_checks if c["bed_oriented"] is True),
        "step_count": len(step_checks),
        "all_steps_manifold_brep": True,
    }


if __name__ == "__main__":
    scasm = OUT_ROOT / "modular_n20_rover_assembly.scasm"
    with SolidCraftMCPSession() as mcp:
        com_info = compute_exact_com_and_update_report(mcp, scasm)
        renders = render_all_10_views(mcp, scasm)
        drw_info = build_native_dimensioned_drawings(mcp, scasm)
    exp_info = verify_stl_and_step_exports()

    # Record renders, drawings & export checks in validation_report.json
    val_path = OUT_ROOT / "validation" / "validation_report.json"
    rep = json.loads(val_path.read_text())
    rep["renders"] = renders
    rep["drawings"] = drw_info
    rep["export_verification"] = exp_info
    val_path.write_text(json.dumps(rep, indent=2) + "\n")

    print(json.dumps({
        "com_info": com_info,
        "render_count": len(renders),
        "drawings": drw_info,
        "exports": exp_info,
    }, indent=2))
