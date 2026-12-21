#!/usr/bin/env python3
"""
Design 1 (Fully Enclosed Rugged 4WD Robotic Rover) — Stage 5:
Apple Metal / Vulkan PBR Views (Isometric, Front, Rear, Left, Right, Top, Exploded Panels,
Internal Battery & Electronics Compartments, Quick Top-Hatch Battery Access),
Native ISO A2 1:1 Dimensioned General Arrangement Drawing, and STL/STEP/Link Verification.
"""
import json
import struct
from pathlib import Path

from sc_builder import SolidCraftMCPSession, snapshot_cli

OUT_ROOT = Path(__file__).resolve().parent / "01_Cute_N20_4WD"


def render_d1_views(mcp: SolidCraftMCPSession, scasm_path: Path) -> list[str]:
    renders_dir = OUT_ROOT / "renders"
    scripts_dir = OUT_ROOT / "scripts"
    renders_dir.mkdir(parents=True, exist_ok=True)

    mcp.execute("doc.open", path=str(scasm_path))
    meas = mcp.call_tool("measure", {})
    body_names = [b["name"] for b in meas["bodies"]]

    # 1..6: Exterior Isometric, Front, Rear, Left Side, Right Side, Top Views
    ortho_views = [
        ("01_isometric_exterior.png", "iso"),
        ("02_front.png", "left"),       # CAD Front = -X
        ("03_rear.png", "right"),       # CAD Rear  = +X
        ("04_left_side.png", "front"),  # CAD Left  = -Y
        ("05_right_side.png", "back"),  # CAD Right = +Y
        ("06_top.png", "top"),          # CAD Top   = +Z
    ]
    for fname, vname in ortho_views:
        snapshot_cli(scasm_path, renders_dir / fname, view=vname, width=1600, height=1100)

    # Front-3/4 Isometric Hero Exterior View (showing recessed front camera window & L/R ultrasonic front bumper!)
    front_iso_cam = json.dumps({"target": [0, 0, 22], "yaw": 0.7854, "pitch": 0.52, "distance": 330})
    snapshot_cli(scasm_path, renders_dir / "00_front_isometric_exterior.png",
                 view=None, width=1600, height=1100, extra_args=["--camera", front_iso_cam])

    # 7: Exploded View showing all removable enclosure panels, bumpers, electronics frame & drivetrain
    exp_sc = scripts_dir / "view_07_exploded.json"
    exp_sc.write_text(json.dumps({"commands": [
        {"command": "explode.show", "params": {"view": "Exploded Assembly"}}
    ]}, indent=2) + "\n")
    snapshot_cli(scasm_path, renders_dir / "07_exploded_enclosure_panels.png",
                 view="iso", script_path=exp_sc, width=1600, height=1150)

    # 8: Internal View showing Central Battery & Front/Side/Rear Electronics Compartments
    hide_panels = [n for n in body_names if n.startswith((
        "UpperBodyShell", "BatteryAccessCover", "CameraWindow",
        "SideServicePanel", "RearMaintenancePanel",
    ))]
    int_sc = scripts_dir / "view_08_internal_compartments.json"
    int_sc.write_text(json.dumps({"commands": [
        {"command": "browser.visibility", "params": {"items": hide_panels, "visible": False}}
    ]}, indent=2) + "\n")
    snapshot_cli(scasm_path, renders_dir / "08_internal_battery_and_electronics.png",
                 view="iso", script_path=int_sc, width=1600, height=1100)

    # 9: Top Battery Quick-Access Replacement View (Upper Body Shell stays CLOSED; only Battery Hatch & Battery lift!)
    batt_sc = scripts_dir / "view_09_battery_quick_access.json"
    batt_sc.write_text(json.dumps({"commands": [
        {"command": "joint.drive", "params": {"joint": "Battery_Hatch_Lift", "value": 52}},
        {"command": "joint.drive", "params": {"joint": "Battery_Vertical_Lift", "value": 34}},
    ]}, indent=2) + "\n")
    snapshot_cli(scasm_path, renders_dir / "09_top_battery_quick_access.png",
                 view="iso", script_path=batt_sc, width=1600, height=1100)

    return sorted(p.name for p in renders_dir.glob("*.png"))


def build_d1_dimensioned_drawing(mcp: SolidCraftMCPSession, scasm_path: Path) -> dict:
    drawings_dir = OUT_ROOT / "drawings"
    drawings_dir.mkdir(parents=True, exist_ok=True)

    # Rebuild clean assembly state from script for idempotent drawing generation
    asm_script = json.loads((OUT_ROOT / "scripts" / "cute_rover_assembly.json").read_text())
    mcp.execute("file.new", name="cute_rover_assembly")
    mcp.call_tool("batch", {"commands": asm_script["commands"], "verbose": False, "report": False})
    mp = mcp.execute("assembly.mass_properties", every_placement=True)
    occ_by_name = {o["name"]: o["occurrence"] for o in mp.get("occurrences", []) if o.get("name")}

    drw = mcp.execute(
        "drawing.create",
        name="Design 1 — Fully Enclosed Rugged 4WD Robotic Rover (GA)",
        template="iso-a2-assembly",
        first_sheet_name="General Arrangement",
        standard_views=False,
        units="mm",
        projection="third",
        reply="short",
    )
    sheet_id = drw["sheets"][0]["id"]
    std = mcp.execute("drawing.view.standard", sheet=sheet_id, view="front", scale="1:1", iso=True)
    if std.get("outside"):
        mcp.execute("edit.undo")
        std = mcp.execute("drawing.view.standard", sheet=sheet_id, view="front", iso=True)

    v_side = std["view"]
    v_top = std["top"]
    v_right = std["right"]

    id_fb = occ_by_name["front_bumper:1"]
    id_rb = occ_by_name["rear_bumper:1"]
    id_lh = occ_by_name["enclosed_lower_hull:1"]
    id_us = occ_by_name["upper_body_shell:1"]
    id_bh = occ_by_name["battery_access_cover:1"]
    id_w_fl = occ_by_name["wheel_tyre:1"]
    id_w_rl = occ_by_name["wheel_tyre:2"]
    id_w_fr = occ_by_name["wheel_tyre:3"]

    added_dims = []

    def try_dim(view_id: str, label: str, kind: dict, offset_mm: float = 14.0, override_text: str = None):
        params = {"view": view_id, "kind": kind, "offset_mm": offset_mm, "decimals": 1}
        if override_text:
            params["override_text"] = override_text
        res = mcp.execute("drawing.dimension.add", **params)
        added_dims.append({
            "label": label,
            "value": res.get("value"),
            "text": res.get("text") or res.get("measured_text"),
            "status": res.get("status"),
        })

    # --- SIDE VIEW (X horizontal [-91..+89], Z vertical [-12..+60]) ---
    try_dim(
        v_side, "Enclosed Hull Length",
        {"faces": {
            "a": {"point": [-77.0, 0.0, 22.0], "path": [id_lh]},
            "b": {"point": [77.0, 0.0, 10.0], "path": [id_lh]},
            "direction": "horizontal",
        }},
        offset_mm=-44.0,
        override_text="HULL {value}",
    )
    try_dim(
        v_side, "Preserved Wheelbase",
        {"linear": {
            "a": {"centre": [-52.0, -71.5, 15.0], "path": [id_w_fl]},
            "b": {"centre": [52.0, -71.5, 15.0], "path": [id_w_rl]},
            "direction": "horizontal",
        }},
        offset_mm=-47.0,
        override_text="WHEELBASE {value}",
    )
    try_dim(
        v_side, "Overall Rover Length",
        {"faces": {
            "a": {"point": [-91.0, 0.0, 12.0], "path": [id_fb]},
            "b": {"point": [89.0, 0.0, 10.0], "path": [id_rb]},
            "direction": "horizontal",
        }},
        offset_mm=-54.0,
        override_text="OVERALL {value}",
    )
    try_dim(
        v_side, "Overall Low-Profile Height",
        {"faces": {
            "a": {"point": [-52.0, -63.5, -12.0], "path": [id_w_fl]},
            "b": {"point": [55.0, 0.0, 60.0], "path": [id_us]},
            "direction": "vertical",
        }},
        offset_mm=52.0,
        override_text="HEIGHT {value}",
    )
    try_dim(
        v_side, "Axle Z & Ground Clearance",
        {"linear": {
            "a": {"centre": [52.0, -71.5, 15.0], "path": [id_w_rl]},
            "b": {"point": [72.0, -52.5, 0.0], "path": [id_lh]},
            "direction": "vertical",
        }},
        offset_mm=-30.0,
        override_text="AXLE {value} (CLR 12.0)",
    )
    try_dim(
        v_side, "Wheel Diameter",
        {"radial": {
            "edge": {"point": [52.0, -71.5, 38.0], "path": [id_w_rl]},
            "diameter": True,
        }},
        offset_mm=16.0,
    )

    # --- TOP VIEW (X horizontal [-91..+89], Y vertical [-71.5..+71.5]) ---
    try_dim(
        v_top, "Upper Body Shell Width",
        {"faces": {
            "a": {"point": [0.0, -53.5, 45.0], "path": [id_us]},
            "b": {"point": [0.0, 53.5, 45.0], "path": [id_us]},
            "direction": "vertical",
        }},
        offset_mm=-102.0,
        override_text="BODY W {value}",
    )
    try_dim(
        v_top, "Top Battery Hatch Length",
        {"faces": {
            "a": {"point": [-42.6, 0.0, 58.5], "path": [id_bh]},
            "b": {"point": [42.6, 0.0, 58.5], "path": [id_bh]},
            "direction": "horizontal",
        }},
        offset_mm=78.0,
        override_text="BATT HATCH {value}",
    )

    # --- RIGHT/END VIEW (Y horizontal [-71.5..+71.5], Z vertical [-12..+60]) ---
    try_dim(
        v_right, "Overall Tyre-to-Tyre Width",
        {"faces": {
            "a": {"point": [-30.5, -71.5, 13.0], "path": [id_w_fl]},
            "b": {"point": [-30.5, 71.5, 13.0], "path": [id_w_fr]},
            "direction": "horizontal",
        }},
        offset_mm=62.0,
        override_text="OVERALL WIDTH {value}",
    )
    try_dim(
        v_right, "Wheel Width",
        {"faces": {
            "a": {"point": [-30.5, 55.5, 13.0], "path": [id_w_fr]},
            "b": {"point": [-30.5, 71.5, 13.0], "path": [id_w_fr]},
            "direction": "horizontal",
        }},
        offset_mm=34.0,
        override_text="TYRE W {value}",
    )
    try_dim(
        v_right, "Split-Line Datum Z",
        {"faces": {
            "a": {"point": [0.0, 0.0, 0.0], "path": [id_lh]},
            "b": {"point": [55.0, 0.0, 60.0], "path": [id_us]},
            "direction": "vertical",
        }},
        offset_mm=84.0,
        override_text="HULL H {value}",
    )

    mcp.execute(
        "drawing.note.add",
        anchor={"sheet": sheet_id},
        at=[20.0, 28.0],
        cap_mm=2.5,
        content=(
            "DESIGN 1 — FULLY ENCLOSED RUGGED 4WD ROBOTIC ROVER (ALL DIMENSIONS IN MM):\n"
            "1. PRESERVED DRIVETRAIN: 4WD N20 MOTORS, WHEELBASE 104.0 MM, TRACK 127.0 MM, Ø50x16 MM WHEELS, 12.0 MM CLEARANCE.\n"
            "2. ENCLOSED MONOCOQUE HULL: MATTE GRAPHITE PETG RIBBED LOWER HULL + ANGULAR ASA UPPER SHELL (ZERO LIDAR).\n"
            "3. SERVICEABILITY: QUICK-RELEASE TOP BATTERY HATCH (85.2x54.2 MM), L/R DUST-BAFFLED SIDE PANELS & REAR COVER.\n"
            "4. INTEGRATED SENSORS: CENTRAL RECESSED CAMERA BEHIND CLEAR PC WINDOW + L/R RECESSED BUMPER ULTRASONICS (Y=+-26.5).\n"
            "5. PRINTER TARGET: ANYCUBIC KOBRA X (260x260x260 MM); MAX PART 154x107x39.8 MM; ZERO OVERHANG SUPPORTS; M3 INSERTS."
        ),
    )

    mcp.execute("file.save", path=str(scasm_path))

    pdf_path = drawings_dir / "design1_enclosed_rover_GA_drawing.pdf"
    png_path = drawings_dir / "design1_enclosed_rover_GA_drawing.png"
    svg_path = drawings_dir / "design1_enclosed_rover_GA_drawing.svg"
    mcp.execute("drawing.export", sheet=sheet_id, format="pdf", path=str(pdf_path))
    mcp.execute("drawing.export", sheet=sheet_id, format="png", dpi=220, colour="rgb", paper="white", path=str(png_path))
    mcp.execute("drawing.export", sheet=sheet_id, format="svg", path=str(svg_path))

    return {
        "scale": std["scale"],
        "dimensions_added": added_dims,
        "exported_files": sorted(p.name for p in drawings_dir.iterdir() if p.is_file()),
    }


def verify_exports_and_links(mcp: SolidCraftMCPSession, scasm_path: Path) -> dict:
    stl_dir = OUT_ROOT / "exports" / "stl"
    step_dir = OUT_ROOT / "exports" / "step"
    stl_files = sorted(stl_dir.glob("*.stl"))
    step_files = sorted(step_dir.glob("*.step"))

    part_stl_z0 = 0
    for sf in stl_files:
        if sf.name == "cute_rover_assembly.stl":
            continue
        data = sf.read_bytes()
        z_min = float("inf")
        if not data.startswith(b"solid ") or len(data) == 84 + 50 * struct.unpack_from("<I", data, 80)[0]:
            n = struct.unpack_from("<I", data, 80)[0]
            off = 84
            for _ in range(n):
                vals = struct.unpack_from("<12fH", data, off)
                z_min = min(z_min, vals[5], vals[8], vals[11])
                off += 50
        else:
            for line in data.decode("utf-8", errors="ignore").splitlines():
                s = line.strip()
                if s.startswith("vertex "):
                    z_min = min(z_min, float(s.split()[3]))
        if abs(z_min) > 0.02:
            raise RuntimeError(f"Printable STL {sf.name} not flat on Z=0! z_min={z_min}")
        part_stl_z0 += 1

    for st in step_files:
        if "MANIFOLD_SOLID_BREP" not in st.read_text(errors="ignore"):
            raise RuntimeError(f"STEP {st.name} missing MANIFOLD_SOLID_BREP!")

    # Clean .bak files and verify 100% synced component links
    for bak in OUT_ROOT.rglob("*.bak"):
        if "baseline_v1_original" not in bak.parts:
            bak.unlink(missing_ok=True)

    mcp.execute("doc.open", path=str(scasm_path))
    links = mcp.execute("component.links")["links"]
    bad = [l for l in links if not l.get("found") or l.get("changed")]
    if bad:
        raise RuntimeError(f"Out-of-sync links in {scasm_path}: {bad}")

    return {
        "printable_part_stls_at_z0": part_stl_z0,
        "total_stl_files": len(stl_files),
        "total_step_files": len(step_files),
        "linked_components_verified": len(links),
    }


if __name__ == "__main__":
    scasm = OUT_ROOT / "cute_rover_assembly.scasm"
    with SolidCraftMCPSession() as mcp:
        renders = render_d1_views(mcp, scasm)
        drw = build_d1_dimensioned_drawing(mcp, scasm)
        ver = verify_exports_and_links(mcp, scasm)

    val_path = OUT_ROOT / "validation" / "validation_report.json"
    rep = json.loads(val_path.read_text())
    rep["renders"] = renders
    rep["drawings"] = drw
    rep["export_and_link_verification"] = ver
    val_path.write_text(json.dumps(rep, indent=2) + "\n")
    print(json.dumps({"renders": len(renders), "drawings": drw["exported_files"], "verification": ver}, indent=2))
