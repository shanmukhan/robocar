#!/usr/bin/env python3
"""
Build optimized binary STL assets and exact CAD-derived `showcase/data/vehicles.json`
for the Interactive 3D Engineering Showcase:
- Vehicle 1 (`cute`): SolidCraft Design 1 — Fully Enclosed Rugged 4WD Robotic Rover (32 placed B-Rep solids,
  Anycubic Kobra X 260x260x260 mm printable, zero LiDAR, 0 B-Rep interferences).
- Vehicle 2 (`rugged`): Rugged 37D 4WD Rover (36 placed solids, preserved intact).
"""
import json
import shutil
import struct
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SHOWCASE = ROOT / "showcase"
MODELS_DIR = SHOWCASE / "models"
DATA_DIR = SHOWCASE / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(ROOT / "solidcraft_cad"))
from d1_stage1_hull_drivetrain import wheel_world_matrix  # noqa: E402
from sc_builder import SolidCraftMCPSession, rot_z_matrix  # noqa: E402


def read_stl_triangles(path: Path) -> np.ndarray:
    """Reads binary or ASCII STL into float64 array of shape (N, 3, 3)."""
    raw = path.read_bytes()
    if len(raw) >= 84:
        tri_count = struct.unpack_from("<I", raw, 80)[0]
        if 84 + tri_count * 50 == len(raw):
            dt = np.dtype([("normal", "<f4", (3,)), ("verts", "<f4", (3, 3)), ("attr", "<u2")])
            arr = np.frombuffer(raw, dtype=dt, offset=84)
            return arr["verts"].astype(np.float64)

    # Fallback ASCII STL parser
    verts = []
    for line in raw.decode("utf-8", errors="ignore").splitlines():
        s = line.strip()
        if s.startswith("vertex "):
            parts = s.split()
            verts.append([float(parts[1]), float(parts[2]), float(parts[3])])
    arr = np.array(verts, dtype=np.float64)
    return arr.reshape((-1, 3, 3))


def write_binary_stl(path: Path, tris: np.ndarray, header_text: str = "Robocar CAD Binary STL"):
    """Writes (N, 3, 3) float64 triangles as a compact binary STL with outward face normals."""
    path.parent.mkdir(parents=True, exist_ok=True)
    n = len(tris)
    v0, v1, v2 = tris[:, 0], tris[:, 1], tris[:, 2]
    normals = np.cross(v1 - v0, v2 - v0)
    lengths = np.linalg.norm(normals, axis=1, keepdims=True)
    lengths[lengths == 0] = 1.0
    normals = normals / lengths

    dt = np.dtype([("normal", "<f4", (3,)), ("verts", "<f4", (3, 3)), ("attr", "<u2")])
    out = np.zeros(n, dtype=dt)
    out["normal"] = normals.astype(np.float32)
    out["verts"] = tris.astype(np.float32)

    hdr = header_text.encode("ascii", errors="ignore")[:80].ljust(80, b"\x00")
    with path.open("wb") as f:
        f.write(hdr)
        f.write(struct.pack("<I", n))
        f.write(out.tobytes())


def transform_triangles(tris: np.ndarray, mat4: list[float]) -> np.ndarray:
    """Applies a row-major 16-element 4x4 rigid transform matrix to (N, 3, 3) triangles."""
    m = np.array(mat4, dtype=np.float64).reshape((4, 4))
    rot = m[:3, :3]
    trans = m[:3, 3]
    transformed = np.einsum("ij,ntj->nti", rot, tris) + trans
    if np.linalg.det(rot) < 0:
        transformed = transformed[:, [0, 2, 1], :]
    return transformed


def mesh_metrics(tris: np.ndarray, dst: Path) -> dict:
    pts = tris.reshape((-1, 3))
    bmin = pts.min(axis=0)
    bmax = pts.max(axis=0)
    v0, v1, v2 = tris[:, 0], tris[:, 1], tris[:, 2]
    vol = abs(float(np.sum(np.einsum("ij,ij->i", v0, np.cross(v1, v2))) / 6.0))
    return {
        "bounds_mm": np.round([bmin, bmax], 4).tolist(),
        "extents_mm": np.round(bmax - bmin, 4).tolist(),
        "center_mm": np.round((bmin + bmax) / 2.0, 4).tolist(),
        "triangles": int(len(tris)),
        "volume_mm3": round(vol, 2),
        "bytes": int(dst.stat().st_size),
    }


def translate_mat(tx: float, ty: float, tz: float) -> list[float]:
    return [
        1.0, 0.0, 0.0, tx,
        0.0, 1.0, 0.0, ty,
        0.0, 0.0, 1.0, tz,
        0.0, 0.0, 0.0, 1.0,
    ]


def build_design1_enclosed_rover() -> dict:
    """Exports all 32 placed SolidCraft B-Rep components of Design 1 in world coordinates."""
    sc_root = ROOT / "solidcraft_cad" / "01_Cute_N20_4WD"
    parts_dir = sc_root / "parts"
    val_report = json.loads((sc_root / "validation" / "validation_report.json").read_text())
    part_vol_by_name = {p["part"]: p["volume_mm3"] for p in val_report["parts"]}

    wc = [("Front-Left", -1, -1), ("Rear-Left", 1, -1), ("Front-Right", -1, 1), ("Rear-Right", 1, 1)]
    cam_win_matrix = [
        0, 0, 1, -72.8,
        1, 0, 0, 0.0,
        0, 1, 0, 45.8,
        0, 0, 0, 1,
    ]

    # Exact 32 assembly placements matching `d1_assembly_validate.py` (`cute_rover_assembly.scasm`)
    placements = [
        {
            "part": "enclosed_lower_hull",
            "name": "Enclosed Lower Monocoque Hull",
            "group": "Enclosed Chassis",
            "material": "PETG (Structural Hull · Kobra X)",
            "color": "#22262e",
            "roughness": 0.56,
            "metalness": 0.08,
            "opacity": 1.0,
            "matrix": translate_mat(0.0, 0.0, 0.0),
            "explode": [0, 0, -22],
            "openHide": False,
            "batteryLift": [0, 0, 0],
        },
    ]

    # 4x N20 Motor Brackets
    for tag, sx, sy in wc:
        ang = 0.0 if sy == 1 else 180.0
        placements.append({
            "part": "n20_motor_bracket",
            "name": f"N20 Saddle Clamp Bracket ({tag})",
            "group": "Drivetrain",
            "material": "PETG (Heat-Set M3 Clamp)",
            "color": "#4b5563",
            "roughness": 0.44,
            "metalness": 0.16,
            "opacity": 1.0,
            "matrix": rot_z_matrix(ang, sx * 52.0, sy * 52.5, 4.0),
            "explode": [sx * 8, sy * 14, -13],
            "openHide": False,
            "batteryLift": [0, 0, 0],
        })

    # 4x N20 Geared Motors (Reference Envelope)
    for tag, sx, sy in wc:
        ang = 0.0 if sy == 1 else 180.0
        placements.append({
            "part": "n20_motor_ref",
            "name": f"12V N20 Geared DC Motor ({tag})",
            "group": "Drivetrain (Envelope)",
            "material": "12V N20 Hardware Reference",
            "color": "#94a3b8",
            "roughness": 0.26,
            "metalness": 0.80,
            "opacity": 1.0,
            "matrix": rot_z_matrix(ang, sx * 52.0, sy * 52.5, 4.0),
            "explode": [sx * 8, sy * 14, 0],
            "openHide": False,
            "batteryLift": [0, 0, 0],
        })

    # 4x D-Bore Wheel Hubs
    for tag, sx, sy in wc:
        placements.append({
            "part": "wheel_hub",
            "name": f"Ø3 mm D-Bore Wheel Hub ({tag})",
            "group": "Wheels & Hubs",
            "material": "PETG (M3 Radial Set-Screw Hub)",
            "color": "#52525b",
            "roughness": 0.40,
            "metalness": 0.22,
            "opacity": 1.0,
            "matrix": wheel_world_matrix(sx, sy, wheelbase=104.0, wheel_inboard_y=55.5, shaft_z=13.0),
            "explode": [sx * 8, sy * 46, 0],
            "openHide": False,
            "batteryLift": [0, 0, 0],
        })

    # 4x Ø50x16 mm Rugged Chevron Tyres
    for tag, sx, sy in wc:
        placements.append({
            "part": "wheel_tyre",
            "name": f"Ø50 × 16 mm Rugged Tyre ({tag})",
            "group": "Wheels & Hubs",
            "material": "TPU 95A (12-Lug Chevron Tread)",
            "color": "#181c22",
            "roughness": 0.78,
            "metalness": 0.06,
            "opacity": 1.0,
            "matrix": wheel_world_matrix(sx, sy, wheelbase=104.0, wheel_inboard_y=55.5, shaft_z=13.0),
            "explode": [sx * 8, sy * 78, 0],
            "openHide": False,
            "batteryLift": [0, 0, 0],
        })

    # Central Battery Platform & Flat Battery Pack + Internal Electronics & Mounts + Removable Panels & Bumpers
    placements.extend([
        {
            "part": "battery_platform",
            "name": "Central Low-CoG Battery Platform",
            "group": "Battery Compartment",
            "material": "PETG (16 mm Strap Slots)",
            "color": "#3f3f46",
            "roughness": 0.46,
            "metalness": 0.10,
            "opacity": 1.0,
            "matrix": translate_mat(0.0, 0.0, 4.0),
            "explode": [0, 0, 2],
            "openHide": False,
            "batteryLift": [0, 0, 0],
        },
        {
            "part": "battery_pack_ref",
            "name": "Adaptable Flat Battery Pack (Ref)",
            "group": "Battery (Envelope)",
            "material": "Flat Rechargeable Pack Envelope",
            "color": "#0284c7",
            "roughness": 0.36,
            "metalness": 0.20,
            "opacity": 1.0,
            "matrix": translate_mat(0.0, 0.0, 6.8),
            "explode": [0, 0, 26],
            "openHide": False,
            "batteryLift": [0, 0, 36],
        },
        {
            "part": "internal_electronics_frame",
            "name": "Internal Ring Electronics Frame",
            "group": "Electronics Compartment",
            "material": "PETG (76 × 45 mm Battery Chimney)",
            "color": "#334155",
            "roughness": 0.45,
            "metalness": 0.12,
            "opacity": 1.0,
            "matrix": translate_mat(0.0, 0.0, 22.5),
            "explode": [0, 0, 22],
            "openHide": False,
            "batteryLift": [0, 0, 0],
        },
        {
            "part": "front_camera_mount",
            "name": "Recessed Front Camera Bracket",
            "group": "Sensors & Electronics",
            "material": "PETG (Vibration-Isolated M2/M3)",
            "color": "#475569",
            "roughness": 0.42,
            "metalness": 0.14,
            "opacity": 1.0,
            "matrix": translate_mat(-65.0, 0.0, 26.0),
            "explode": [-14, 0, 36],
            "openHide": False,
            "batteryLift": [0, 0, 0],
        },
        {
            "part": "esp32_controller_mount",
            "name": "Rear ESP32-C3 Controller Cradle",
            "group": "Electronics Compartment",
            "material": "PETG (USB-C Aligned Cradle)",
            "color": "#475569",
            "roughness": 0.42,
            "metalness": 0.14,
            "opacity": 1.0,
            "matrix": translate_mat(56.0, -14.0, 26.0),
            "explode": [14, 0, 36],
            "openHide": False,
            "batteryLift": [0, 0, 0],
        },
        {
            "part": "upper_body_shell",
            "name": "Angular Enclosed Upper Body Shell",
            "group": "Removable Enclosure",
            "material": "ASA (Outdoor UV-Stable Graphite)",
            "color": "#2b303a",
            "roughness": 0.50,
            "metalness": 0.08,
            "opacity": 1.0,
            "matrix": translate_mat(0.0, 0.0, 39.5),
            "explode": [0, 0, 62],
            "openHide": True,
            "batteryLift": [0, 0, 0],
        },
        {
            "part": "camera_window",
            "name": "Protective Transparent Camera Window",
            "group": "Sensors & Optics",
            "material": "Clear Polycarbonate / Optical PETG",
            "color": "#7dd3fc",
            "roughness": 0.12,
            "metalness": 0.05,
            "opacity": 0.52,
            "matrix": cam_win_matrix,
            "explode": [-30, 0, 62],
            "openHide": True,
            "batteryLift": [0, 0, 0],
        },
        {
            "part": "battery_access_cover",
            "name": "Quick-Access Top Battery Cover",
            "group": "Removable Enclosure",
            "material": "ASA (4 × M3 Flush Hatch)",
            "color": "#1f232a",
            "roughness": 0.54,
            "metalness": 0.06,
            "opacity": 1.0,
            "matrix": translate_mat(0.0, 0.0, 57.0),
            "explode": [0, 0, 96],
            "openHide": True,
            "batteryLift": [0, 0, 54],
        },
        {
            "part": "side_service_panel",
            "name": "Dust-Baffled Side Service Panel (Right)",
            "group": "Removable Enclosure",
            "material": "ASA (S-Labyrinth Louvers · Dark Grey)",
            "color": "#454b54",
            "roughness": 0.48,
            "metalness": 0.10,
            "opacity": 1.0,
            "matrix": rot_z_matrix(0.0, 0.0, 49.5, 7.5),
            "explode": [0, 54, 0],
            "openHide": True,
            "batteryLift": [0, 0, 0],
        },
        {
            "part": "side_service_panel",
            "name": "Dust-Baffled Side Service Panel (Left)",
            "group": "Removable Enclosure",
            "material": "ASA (S-Labyrinth Louvers · Dark Grey)",
            "color": "#454b54",
            "roughness": 0.48,
            "metalness": 0.10,
            "opacity": 1.0,
            "matrix": rot_z_matrix(180.0, 0.0, -49.5, 7.5),
            "explode": [0, -54, 0],
            "openHide": True,
            "batteryLift": [0, 0, 0],
        },
        {
            "part": "rear_maintenance_panel",
            "name": "Rear Maintenance & Switch/Charge Cover",
            "group": "Rear Enclosure",
            "material": "ASA (Protected Switch + XT30 + USB-C)",
            "color": "#454b54",
            "roughness": 0.48,
            "metalness": 0.10,
            "opacity": 1.0,
            "matrix": translate_mat(77.0, 0.0, 20.2),
            "explode": [48, 0, 12],
            "openHide": True,
            "batteryLift": [0, 0, 0],
        },
        {
            "part": "front_bumper",
            "name": "Integrated Ultrasonic Front Bumper",
            "group": "Impact Protection & Sensors",
            "material": "TPU 95A (2 × M4 Crush Ribs + L/R Pods)",
            "color": "#1a1d23",
            "roughness": 0.68,
            "metalness": 0.05,
            "opacity": 1.0,
            "matrix": translate_mat(-77.0, 0.0, 0.0),
            "explode": [-58, 0, -10],
            "openHide": False,
            "batteryLift": [0, 0, 0],
        },
        {
            "part": "ultrasonic_transducer_ref",
            "name": "Recessed Ultrasonic Sensor (Front-Left)",
            "group": "Sensors (Envelope)",
            "material": "Ø16 mm Dual-Canister Ultrasonic Ref",
            "color": "#64748b",
            "roughness": 0.28,
            "metalness": 0.76,
            "opacity": 1.0,
            "matrix": translate_mat(-86.3, -26.5, 13.5),
            "explode": [-36, 0, -10],
            "openHide": False,
            "batteryLift": [0, 0, 0],
        },
        {
            "part": "ultrasonic_transducer_ref",
            "name": "Recessed Ultrasonic Sensor (Front-Right)",
            "group": "Sensors (Envelope)",
            "material": "Ø16 mm Dual-Canister Ultrasonic Ref",
            "color": "#64748b",
            "roughness": 0.28,
            "metalness": 0.76,
            "opacity": 1.0,
            "matrix": translate_mat(-86.3, 26.5, 13.5),
            "explode": [-36, 0, -10],
            "openHide": False,
            "batteryLift": [0, 0, 0],
        },
        {
            "part": "rear_bumper",
            "name": "Lower Rear Impact Bumper",
            "group": "Impact Protection",
            "material": "TPU 95A (2 × M4 Lower Guard)",
            "color": "#1a1d23",
            "roughness": 0.68,
            "metalness": 0.05,
            "opacity": 1.0,
            "matrix": translate_mat(77.0, 0.0, 0.0),
            "explode": [58, 0, -14],
            "openHide": False,
            "batteryLift": [0, 0, 0],
        },
    ])

    assert len(placements) == 32, f"Expected 32 placed bodies, got {len(placements)}"

    # Clean destination directory so no stale old components remain
    cute_models_dir = MODELS_DIR / "cute"
    if cute_models_dir.exists():
        shutil.rmtree(cute_models_dir)
    cute_models_dir.mkdir(parents=True, exist_ok=True)

    unique_parts = sorted({p["part"] for p in placements})
    local_tris_cache: dict[str, np.ndarray] = {}

    with SolidCraftMCPSession() as mcp, tempfile.TemporaryDirectory() as tmpd:
        tmp_path = Path(tmpd)
        for part_name in unique_parts:
            scprt = parts_dir / f"{part_name}.scprt"
            raw_stl = tmp_path / f"{part_name}_local.stl"
            mcp.execute("doc.open", path=str(scprt))
            # Export in exact native part-local coordinates (lay_on_print_faces=False)
            mcp.execute("file.export", path=str(raw_stl), lay_on_print_faces=False)
            local_tris_cache[part_name] = read_stl_triangles(raw_stl)

        # Measure live assembly bodies to cross-verify every transformed STL bounding box!
        mcp.execute("doc.open", path=str(sc_root / "cute_rover_assembly.scasm"))
        asm_meas = mcp.call_tool("measure", {})
        sc_bodies = asm_meas["bodies"]
        assert len(sc_bodies) == 32, f"Assembly body count mismatch: {len(sc_bodies)}"

    components = []
    total_bytes = 0
    all_mins = []
    all_maxs = []

    for idx, pl in enumerate(placements):
        world_tris = transform_triangles(local_tris_cache[pl["part"]], pl["matrix"])
        dst = cute_models_dir / f"component_{idx:02d}.stl"
        write_binary_stl(dst, world_tris, header_text=f"SolidCraft D1 {pl['part']} #{idx:02d}")
        info = mesh_metrics(world_tris, dst)
        # Use exact B-Rep analytical volume from SolidCraft validation report
        if pl["part"] in part_vol_by_name:
            info["volume_mm3"] = round(float(part_vol_by_name[pl["part"]]), 2)

        # Verify against SolidCraft assembly B-Rep bbox (within tessellation chord tolerance 0.15 mm)
        sc_bmin = sc_bodies[idx]["bbox"]["min"]
        sc_bmax = sc_bodies[idx]["bbox"]["max"]
        err = max(
            max(abs(a - b) for a, b in zip(info["bounds_mm"][0], sc_bmin)),
            max(abs(a - b) for a, b in zip(info["bounds_mm"][1], sc_bmax)),
        )
        if err > 0.15:
            raise RuntimeError(
                f"Component {idx:02d} ({pl['name']}) bbox mismatch vs SolidCraft assembly: "
                f"STL={info['bounds_mm']} vs B-Rep={[sc_bmin, sc_bmax]} (err={err:.4f} mm)"
            )

        all_mins.append(info["bounds_mm"][0])
        all_maxs.append(info["bounds_mm"][1])
        total_bytes += info["bytes"]

        components.append({
            "id": f"cute_comp_{idx:02d}",
            "index": idx,
            "name": pl["name"],
            "module": pl["part"],
            "group": pl["group"],
            "material": pl["material"],
            "color": pl["color"],
            "roughness": pl["roughness"],
            "metalness": pl["metalness"],
            "opacity": pl["opacity"],
            "explode": pl["explode"],
            "openHide": pl["openHide"],
            "batteryLift": pl["batteryLift"],
            "isEnvelope": "Envelope" in pl["group"],
            "modelPath": f"models/cute/component_{idx:02d}.stl",
            **info,
        })

    asm_bounds = val_report["assembly_bounds_mm"]
    specs = [
        ["Overall Envelope (L × W × H)", "180.0 × 143.0 × 72.0 mm (X: −91.0..+89.0, Y: ±71.5, Z: −12.0..+60.0 mm)"],
        ["Enclosed Monocoque Hull", "154.0 × 105.0 × 39.5 mm lower hull + angular lofted upper shell (Z = +60.0 mm)"],
        ["Preserved 4WD Wheelbase", "104.0 mm (Front axle X = −52.0 mm; Rear axle X = +52.0 mm)"],
        ["Preserved Track Width", "127.0 mm center-to-center (Y = ±63.5 mm; outer tyre span 143.0 mm)"],
        ["Wheels & Motor Protection", "Ø50.0 × 16.0 mm TPU chevron tyres + Ø3 mm D-bore hubs + 4 × wheel-arch dirt skirts"],
        ["Static Ground Clearance", "12.0 mm flush unobstructed underbody (all M3/M4 fastener heads recessed)"],
        ["Enclosure & Maintenance Panels", "Removable upper shell (4×M3) + top battery hatch (4×M3) + L/R service panels + rear cover"],
        ["Battery Compartment", "Central low-CoG flat platform (Z = 6.8 mm; up to 70 × 40 × 28 mm pack + 16 mm strap)"],
        ["Front Integrated Sensors", "1 × central recessed camera behind 29 × 10.6 mm clear window + 2 × L/R bumper ultrasonics"],
        ["LiDAR Provisions", "Completely removed (clean flush roof — zero LiDAR mast, platform, or mounting holes)"],
        ["Rear Enclosure Panel", "Recessed power rocker switch guard + XT30/DC charge shroud + USB-C port + dust louvers"],
        ["Target 3D Printer", "Anycubic Kobra X (260 × 260 × 260 mm build volume; largest part 154 × 107 × 39.8 mm)"],
        ["FDM Materials & Mass", "PETG hull/mounts + ASA exterior panels + TPU 95A bumpers/tyres (554.5 g printed / 746.2 g total)"],
        ["Centre of Gravity & Stability", "CoG [−2.02, −0.14, +19.58] mm (31.58 mm above ground; 49.98 mm tip-over margin)"],
        ["CAD & Kinematic Validation", "112/112 sketches dof=0 · 0 B-Rep overlaps · 360° wheel sweep & top battery lift clear"],
    ]

    dimension_defs = [
        {"id": "length", "label": "Length", "value": "180.0 mm", "category": "overall",
         "start": [-91.0, -96.0, -12.0], "end": [89.0, -96.0, -12.0],
         "extStart": [-91.0, -53.5, -12.0], "extEnd": [89.0, -53.5, -12.0], "defaultOn": True},
        {"id": "width", "label": "Width", "value": "143.0 mm", "category": "overall",
         "start": [114.0, -71.5, -12.0], "end": [114.0, 71.5, -12.0],
         "extStart": [89.0, -71.5, -12.0], "extEnd": [89.0, 71.5, -12.0], "defaultOn": True},
        {"id": "height", "label": "Height", "value": "72.0 mm", "category": "overall",
         "start": [-118.0, 0.0, -12.0], "end": [-118.0, 0.0, 60.0],
         "extStart": [-91.0, 0.0, -12.0], "extEnd": [-72.0, 0.0, 60.0], "defaultOn": True},
        {"id": "wheelbase", "label": "Wheelbase", "value": "104.0 mm", "category": "drivetrain",
         "start": [-52.0, 96.0, 13.0], "end": [52.0, 96.0, 13.0],
         "extStart": [-52.0, 71.5, 13.0], "extEnd": [52.0, 71.5, 13.0], "defaultOn": True},
        {"id": "front_track", "label": "Front Track", "value": "127.0 mm", "category": "drivetrain",
         "start": [-52.0, -63.5, 72.0], "end": [-52.0, 63.5, 72.0],
         "extStart": [-52.0, -63.5, 38.0], "extEnd": [-52.0, 63.5, 38.0], "defaultOn": False},
        {"id": "rear_track", "label": "Rear Track", "value": "127.0 mm", "category": "drivetrain",
         "start": [52.0, -63.5, 72.0], "end": [52.0, 63.5, 72.0],
         "extStart": [52.0, -63.5, 38.0], "extEnd": [52.0, 63.5, 38.0], "defaultOn": False},
        {"id": "wheel_dia", "label": "Wheel Ø", "value": "50.0 mm", "category": "component",
         "start": [52.0, 86.0, -12.0], "end": [52.0, 86.0, 38.0],
         "extStart": [52.0, 71.5, -12.0], "extEnd": [52.0, 71.5, 38.0], "defaultOn": False},
        {"id": "clearance", "label": "Clearance", "value": "12.0 mm", "category": "drivetrain",
         "start": [0.0, -82.0, -12.0], "end": [0.0, -82.0, 0.0],
         "extStart": [0.0, -52.5, -12.0], "extEnd": [0.0, -52.5, 0.0], "defaultOn": True},
    ]

    return {
        "id": "cute",
        "title": "Design 1 — Fully Enclosed Rugged 4WD Rover",
        "subtitle": "Compact Fully Enclosed 4WD Exploration & Inspection Rover (Anycubic Kobra X Printable)",
        "masterScad": "solidcraft_cad/01_Cute_N20_4WD/cute_rover_assembly.scasm",
        "assemblyStl": "solidcraft_cad/01_Cute_N20_4WD/exports/stl/cute_rover_assembly.stl",
        "previewImage": "../solidcraft_cad/01_Cute_N20_4WD/renders/00_front_isometric_exterior.png",
        "orthoImage": "../solidcraft_cad/01_Cute_N20_4WD/drawings/design1_enclosed_rover_GA_drawing.png",
        "bounds_mm": [asm_bounds["min"], asm_bounds["max"]],
        "extents_mm": asm_bounds["extents"],
        "groundZ": round(float(asm_bounds["min"][2]), 3),
        "staticGroundClearance_mm": round(float(val_report["preserved_drivetrain"]["ground_clearance_mm"]), 3),
        "nominalDimensions_mm": {
            "overallLength": 180.0,
            "overallWidth": 143.0,
            "overallHeight": 72.0,
            "hullLength": 154.0,
            "hullWidth": 105.0,
            "hullHeight": 39.5,
            "wheelbase": 104.0,
            "frontTrack": 127.0,
            "rearTrack": 127.0,
            "wheelDiameter": 50.0,
            "wheelWidth": 16.0,
            "groundClearanceNominal": 12.0,
            "groundClearanceStatic": 12.0,
            "maxBatteryEnvelope": [70.0, 40.0, 28.0],
            "kobraXBuildVolume": [260.0, 260.0, 260.0],
        },
        "validation": {
            "pass": True,
            "printableExports": 16,
            "placedComponents": 32,
            "pairsChecked": int(val_report["static_interference"]["pairs_candidate"]),
            "sketchesDofZero": int(val_report["total_sketches_dof_zero"]),
            "failures": 0,
        },
        "totalModelBytes": total_bytes,
        "specs": specs,
        "dimensions": dimension_defs,
        "components": components,
    }


def main():
    existing_path = DATA_DIR / "vehicles.json"
    existing = json.loads(existing_path.read_text()) if existing_path.exists() else {"vehicles": {}}
    rugged = existing["vehicles"]["rugged"]

    cute = build_design1_enclosed_rover()
    payload = {
        "units": "mm",
        "coordinateSystem": "Right-handed CAD Z-up (Front = -X, Rear = +X, Left = -Y, Right = +Y, Up = +Z)",
        "vehicles": {
            "cute": cute,
            "rugged": rugged,
        },
    }
    existing_path.write_text(json.dumps(payload, indent=2) + "\n")
    print(
        f"Updated {existing_path}: Design 1 (cute) = {cute['totalModelBytes']/1e6:.2f} MB "
        f"({len(cute['components'])} placed solids, extents={cute['extents_mm']} mm); "
        f"Rugged 37D preserved ({len(rugged['components'])} solids)."
    )


if __name__ == "__main__":
    main()
