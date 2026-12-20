#!/usr/bin/env python3
"""Build optimized binary STL assets and exact CAD-derived vehicles.json for the HTML showcase."""
import json
from pathlib import Path
import numpy as np
import trimesh

ROOT = Path("/home/kesava/Repo/robocar")
SHOWCASE = ROOT / "showcase"
MODELS_DIR = SHOWCASE / "models"
DATA_DIR = SHOWCASE / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)


def export_binary_stl(src: Path, dst: Path):
    dst.parent.mkdir(parents=True, exist_ok=True)
    mesh = trimesh.load_mesh(src, process=False)
    mesh.export(dst, file_type="stl")
    return {
        "bounds_mm": np.round(mesh.bounds, 4).tolist(),
        "extents_mm": np.round(mesh.extents, 4).tolist(),
        "center_mm": np.round(mesh.bounds.mean(axis=0), 4).tolist(),
        "triangles": int(len(mesh.faces)),
        "volume_mm3": round(float(abs(mesh.volume)), 2),
        "bytes": int(dst.stat().st_size),
    }


CUTE_META = {
    0:  ("Base Chassis Plate", "base_plate", "Chassis", "PETG (3D Printed)", "#eab308", 0.35, 0.15, [0, 0, -24], False),
    1:  ("Motor Mount (Front-Left)", "n20_motor_mount", "Drivetrain", "PETG (3D Printed)", "#ca8a04", 0.4, 0.12, [-10, -12, -14], False),
    2:  ("Motor Mount (Rear-Left)", "n20_motor_mount", "Drivetrain", "PETG (3D Printed)", "#ca8a04", 0.4, 0.12, [10, -12, -14], False),
    3:  ("Motor Mount (Front-Right)", "n20_motor_mount", "Drivetrain", "PETG (3D Printed)", "#ca8a04", 0.4, 0.12, [-10, 12, -14], False),
    4:  ("Motor Mount (Rear-Right)", "n20_motor_mount", "Drivetrain", "PETG (3D Printed)", "#ca8a04", 0.4, 0.12, [10, 12, -14], False),
    5:  ("N20 Motor Envelope (Front-Left)", "motor_envelope", "Drivetrain (Envelope)", "Generic Hardware Envelope", "#94a3b8", 0.25, 0.78, [-10, -12, 0], False),
    6:  ("N20 Motor Envelope (Rear-Left)", "motor_envelope", "Drivetrain (Envelope)", "Generic Hardware Envelope", "#94a3b8", 0.25, 0.78, [10, -12, 0], False),
    7:  ("N20 Motor Envelope (Front-Right)", "motor_envelope", "Drivetrain (Envelope)", "Generic Hardware Envelope", "#94a3b8", 0.25, 0.78, [-10, 12, 0], False),
    8:  ("N20 Motor Envelope (Rear-Right)", "motor_envelope", "Drivetrain (Envelope)", "Generic Hardware Envelope", "#94a3b8", 0.25, 0.78, [10, 12, 0], False),
    9:  ("Wheel (Front-Left)", "wheel", "Wheels & Hubs", "PETG / Rubber Tyre", "#1e293b", 0.82, 0.08, [-10, -54, 0], False),
    10: ("Wheel (Rear-Left)", "wheel", "Wheels & Hubs", "PETG / Rubber Tyre", "#1e293b", 0.82, 0.08, [10, -54, 0], False),
    11: ("Wheel (Front-Right)", "wheel", "Wheels & Hubs", "PETG / Rubber Tyre", "#1e293b", 0.82, 0.08, [-10, 54, 0], False),
    12: ("Wheel (Rear-Right)", "wheel", "Wheels & Hubs", "PETG / Rubber Tyre", "#1e293b", 0.82, 0.08, [10, 54, 0], False),
    13: ("Wheel Hub Adapter (Front-Left)", "wheel_hub_adapter", "Wheels & Hubs", "PETG (3D Printed)", "#d97706", 0.35, 0.35, [-10, -32, 0], False),
    14: ("Wheel Hub Adapter (Rear-Left)", "wheel_hub_adapter", "Wheels & Hubs", "PETG (3D Printed)", "#d97706", 0.35, 0.35, [10, -32, 0], False),
    15: ("Wheel Hub Adapter (Front-Right)", "wheel_hub_adapter", "Wheels & Hubs", "PETG (3D Printed)", "#d97706", 0.35, 0.35, [-10, 32, 0], False),
    16: ("Wheel Hub Adapter (Rear-Right)", "wheel_hub_adapter", "Wheels & Hubs", "PETG (3D Printed)", "#d97706", 0.35, 0.35, [10, 32, 0], False),
    17: ("Lower Battery Tray", "battery_tray", "Power", "PETG (3D Printed)", "#ea580c", 0.42, 0.12, [0, 0, 8], False),
    18: ("Upper Electronics Deck", "top_deck", "Upper Deck", "PETG (3D Printed)", "#facc15", 0.35, 0.15, [0, 0, 42], True),
    19: ("Deck Standoff (Front-Left)", "standoff", "Chassis", "PETG / Nylon Spacer", "#a16207", 0.4, 0.25, [-8, -6, 18], False),
    20: ("Deck Standoff (Front-Right)", "standoff", "Chassis", "PETG / Nylon Spacer", "#a16207", 0.4, 0.25, [-8, 6, 18], False),
    21: ("Deck Standoff (Rear-Left)", "standoff", "Chassis", "PETG / Nylon Spacer", "#a16207", 0.4, 0.25, [8, -6, 18], False),
    22: ("Deck Standoff (Rear-Right)", "standoff", "Chassis", "PETG / Nylon Spacer", "#a16207", 0.4, 0.25, [8, 6, 18], False),
    23: ("ESP32-S3 Carrier Tray", "esp32_tray", "Electronics", "PETG (3D Printed)", "#f97316", 0.42, 0.12, [0, 0, 62], True),
    24: ("Forward Camera Bracket", "camera_mount", "Sensors", "PETG (3D Printed)", "#f97316", 0.42, 0.12, [-14, 0, 66], True),
    25: ("3x ToF Sensor Bar", "tof_sensor_bar", "Sensors", "PETG (3D Printed)", "#ea580c", 0.42, 0.12, [-26, 0, 10], False),
    26: ("Front Impact Bumper", "front_bumper", "Chassis", "PETG / TPU", "#eab308", 0.45, 0.1, [-44, 0, 0], False),
    27: ("USB-C 2S Charger Cradle", "usb_c_charger_mount", "Power", "PETG (3D Printed)", "#0284c7", 0.38, 0.15, [12, 12, 64], True),
}

RUGGED_META = {
    0:  ("Side Frame Rail (Left)", "side_rail", "Structural Frame", "Aluminium (Machined Bar)", "#cbd5e1", 0.28, 0.82, [0, -18, -22], False),
    1:  ("Side Frame Rail (Right)", "side_rail", "Structural Frame", "Aluminium (Machined Bar)", "#cbd5e1", 0.28, 0.82, [0, 18, -22], False),
    2:  ("Structural Cross Member (Front)", "cross_member", "Structural Frame", "Aluminium (Machined Bar)", "#94a3b8", 0.30, 0.80, [-16, 0, -22], False),
    3:  ("Structural Cross Member (Rear)", "cross_member", "Structural Frame", "Aluminium (Machined Bar)", "#94a3b8", 0.30, 0.80, [16, 0, -22], False),
    4:  ("37D Motor L-Bracket (Front-Left)", "motor_mount", "Drivetrain", "Aluminium (Preferred) / PETG", "#64748b", 0.32, 0.72, [-16, -36, 0], False),
    5:  ("37D Motor L-Bracket (Rear-Left)", "motor_mount", "Drivetrain", "Aluminium (Preferred) / PETG", "#64748b", 0.32, 0.72, [16, -36, 0], False),
    6:  ("37D Motor L-Bracket (Front-Right)", "motor_mount", "Drivetrain", "Aluminium (Preferred) / PETG", "#64748b", 0.32, 0.72, [-16, 36, 0], False),
    7:  ("37D Motor L-Bracket (Rear-Right)", "motor_mount", "Drivetrain", "Aluminium (Preferred) / PETG", "#64748b", 0.32, 0.72, [16, 36, 0], False),
    8:  ("37D Encoder Motor Envelope (FL)", "motor_placeholder", "Drivetrain (Envelope)", "37D Hardware Reference", "#e2e8f0", 0.22, 0.86, [-16, -10, 0], False),
    9:  ("37D Encoder Motor Envelope (RL)", "motor_placeholder", "Drivetrain (Envelope)", "37D Hardware Reference", "#e2e8f0", 0.22, 0.86, [16, -10, 0], False),
    10: ("37D Encoder Motor Envelope (FR)", "motor_placeholder", "Drivetrain (Envelope)", "37D Hardware Reference", "#e2e8f0", 0.22, 0.86, [-16, 10, 0], False),
    11: ("37D Encoder Motor Envelope (RR)", "motor_placeholder", "Drivetrain (Envelope)", "37D Hardware Reference", "#e2e8f0", 0.22, 0.86, [16, 10, 0], False),
    12: ("100 mm Off-Road Wheel (FL)", "wheel", "Wheels & Hubs", "Rubber Tyre / PETG Prototype", "#1e293b", 0.84, 0.06, [-16, -102, 0], False),
    13: ("100 mm Off-Road Wheel (RL)", "wheel", "Wheels & Hubs", "Rubber Tyre / PETG Prototype", "#1e293b", 0.84, 0.06, [16, -102, 0], False),
    14: ("100 mm Off-Road Wheel (FR)", "wheel", "Wheels & Hubs", "Rubber Tyre / PETG Prototype", "#1e293b", 0.84, 0.06, [-16, 102, 0], False),
    15: ("100 mm Off-Road Wheel (RR)", "wheel", "Wheels & Hubs", "Rubber Tyre / PETG Prototype", "#1e293b", 0.84, 0.06, [16, 102, 0], False),
    16: ("6 mm D-Shaft Wheel Hub (FL)", "wheel_hub", "Wheels & Hubs", "Machined Metal / PETG", "#d97706", 0.28, 0.72, [-16, -66, 0], False),
    17: ("6 mm D-Shaft Wheel Hub (RL)", "wheel_hub", "Wheels & Hubs", "Machined Metal / PETG", "#d97706", 0.28, 0.72, [16, -66, 0], False),
    18: ("6 mm D-Shaft Wheel Hub (FR)", "wheel_hub", "Wheels & Hubs", "Machined Metal / PETG", "#d97706", 0.28, 0.72, [-16, 66, 0], False),
    19: ("6 mm D-Shaft Wheel Hub (RR)", "wheel_hub", "Wheels & Hubs", "Machined Metal / PETG", "#d97706", 0.28, 0.72, [16, 66, 0], False),
    20: ("Lower Battery Tray", "battery_tray", "Power", "PETG / ASA", "#ea580c", 0.42, 0.12, [0, 0, 18], False),
    21: ("Deck Standoff Pillar (FL)", "deck_standoff", "Structural Frame", "Aluminium / PETG Spacer", "#94a3b8", 0.30, 0.72, [-14, -14, 34], False),
    22: ("Deck Standoff Pillar (FR)", "deck_standoff", "Structural Frame", "Aluminium / PETG Spacer", "#94a3b8", 0.30, 0.72, [-14, 14, 34], False),
    23: ("Deck Standoff Pillar (RL)", "deck_standoff", "Structural Frame", "Aluminium / PETG Spacer", "#94a3b8", 0.30, 0.72, [14, -14, 34], False),
    24: ("Deck Standoff Pillar (RR)", "deck_standoff", "Structural Frame", "Aluminium / PETG Spacer", "#94a3b8", 0.30, 0.72, [14, 14, 34], False),
    25: ("Upper Electronics Deck", "electronics_tray", "Upper Deck", "PETG / ASA / Aluminium", "#334155", 0.44, 0.22, [0, 0, 56], True),
    26: ("Raspberry Pi 5 Carrier Mount", "pi5_mount", "Electronics", "PETG / ASA (M2.5 Risers)", "#16a34a", 0.40, 0.12, [20, 0, 82], True),
    27: ("ESP32-S3 Carrier Mount", "esp32_mount", "Electronics", "PETG / ASA", "#0284c7", 0.40, 0.12, [-14, 0, 82], True),
    28: ("Forward Camera Bracket", "camera_mount", "Sensors", "PETG / ASA", "#f97316", 0.42, 0.12, [-30, 0, 86], True),
    29: ("Forward 3x ToF Sensor Bracket", "tof_bracket", "Sensors", "PETG / ASA", "#ea580c", 0.42, 0.12, [-58, 0, 22], False),
    30: ("LiDAR Support Mast", "lidar_mast", "Sensors & Autonomy", "PETG / ASA", "#475569", 0.40, 0.20, [0, 0, 86], True),
    31: ("LiDAR Top Deck Plate", "lidar_plate", "Sensors & Autonomy", "PETG / ASA / Aluminium", "#475569", 0.40, 0.25, [0, 0, 114], True),
    32: ("Front Impact Bumper", "bumper", "Body & Protection", "TPU / PETG", "#1e293b", 0.55, 0.10, [-68, 0, 0], False),
    33: ("Rear Impact Bumper", "bumper", "Body & Protection", "TPU / PETG", "#1e293b", 0.55, 0.10, [68, 0, 0], False),
    34: ("Protective Side Panel (Left)", "side_panel", "Body & Protection", "PETG / ASA", "#334155", 0.46, 0.16, [0, -78, 12], True),
    35: ("Protective Side Panel (Right)", "side_panel", "Body & Protection", "PETG / ASA", "#334155", 0.46, 0.16, [0, 78, 12], True),
}


def build_vehicle(vid, title, subtitle, project_dir, val_path, meta_map, nominal_dims, specs, dimension_defs):
    val = json.loads(val_path.read_text())
    components = []
    total_bytes = 0
    for idx, (label, module, group, material, color, roughness, metalness, explode, open_hide) in sorted(meta_map.items()):
        src = project_dir / "audit" / "components" / f"component_{idx:02d}.stl"
        dst = MODELS_DIR / vid / f"component_{idx:02d}.stl"
        info = export_binary_stl(src, dst)
        total_bytes += info["bytes"]
        components.append({
            "id": f"{vid}_comp_{idx:02d}",
            "index": idx,
            "name": label,
            "module": module,
            "group": group,
            "material": material,
            "color": color,
            "roughness": roughness,
            "metalness": metalness,
            "explode": explode,
            "openHide": open_hide,
            "isEnvelope": "Envelope" in group,
            "modelPath": f"models/{vid}/component_{idx:02d}.stl",
            **info,
        })
    return {
        "id": vid,
        "title": title,
        "subtitle": subtitle,
        "masterScad": str((project_dir / ("cute_rover_complete.scad" if vid == "cute" else "rugged_rover_complete.scad")).relative_to(ROOT)),
        "assemblyStl": str((project_dir / ("cute_rover_complete.stl" if vid == "cute" else "rugged_rover_complete.stl")).relative_to(ROOT)),
        "previewImage": f"../{project_dir.name}/{'cute' if vid == 'cute' else 'rugged'}_rover_assembled_preview.png",
        "orthoImage": f"../{project_dir.name}/audit/assembly_dimensions.png",
        "bounds_mm": np.round(val["measured_assembly_bounds_mm"], 3).tolist(),
        "extents_mm": np.round(val["measured_assembly_extents_mm"], 3).tolist(),
        "groundZ": round(float(val["measured_assembly_bounds_mm"][0][2]), 3),
        "staticGroundClearance_mm": round(float(val["static_ground_clearance_mm"]), 3),
        "nominalDimensions_mm": nominal_dims,
        "validation": {
            "pass": bool(val["pass"]),
            "printableExports": len(val["printable_parts"]),
            "placedComponents": len(val["placed_components"]),
            "pairsChecked": int(val["assembly_pair_count"]),
            "booleanTests": len(val["boolean_intersections"]),
            "failures": len(val["failures"]),
        },
        "totalModelBytes": total_bytes,
        "specs": specs,
        "dimensions": dimension_defs,
        "components": components,
    }


def main():
    cute = build_vehicle(
        vid="cute",
        title="Cute N20 4WD Rover",
        subtitle="150 mm-Class Compact Indoor Autonomous & Teleoperated 4WD Platform",
        project_dir=ROOT / "01_Cute_N20_4WD",
        val_path=ROOT / "01_Cute_N20_4WD/audit/validation_results.json",
        meta_map=CUTE_META,
        nominal_dims={
            "overallLength": 164.0, "overallWidth": 137.0, "overallHeight": 73.95,
            "chassisLength": 150.0, "chassisWidth": 105.0, "chassisThickness": 4.0,
            "wheelbase": 104.0, "frontTrack": 123.0, "rearTrack": 123.0,
            "wheelDiameter": 45.0, "wheelDiameterMeasured": 44.90, "wheelWidth": 14.0,
            "groundClearanceNominal": 7.0, "groundClearanceStatic": 6.95,
            "upperDeck": [120.0, 98.0, 3.0], "batteryCavity": [62.0, 32.0, 28.6],
        },
        specs=[
            ["Overall Length", "164.0 mm (X: −89.0 to +75.0 mm; Chassis: 150.0 mm)"],
            ["Overall Width", "137.0 mm (Y: −68.5 to +68.5 mm; Chassis: 105.0 mm)"],
            ["Overall Height", "73.95 mm measured (74.0 mm nominal; Z: −6.95 to +67.0 mm)"],
            ["Wheelbase", "104.0 mm (Front axle X = −52.0 mm; Rear axle X = +52.0 mm)"],
            ["Track Width (Front / Rear)", "123.0 mm / 123.0 mm (Wheel midplanes Y = ±61.5 mm)"],
            ["Wheel Diameter × Width", "45.0 mm nominal (44.90 mm treaded mesh) × 14.0 mm"],
            ["Ground Clearance", "7.0 mm nominal (6.95 mm static tread; ~4.5 mm under M3 nuts)"],
            ["Chassis Material", "PETG 3D-printed prototype (PLA indoor / TPU optional bumper)"],
            ["Motor Type", "4 × N20 geared DC motors (generic envelope; exact SKU unverified)"],
            ["Motor Drivers", "2 × DRV8833 dual H-bridge (planned; carrier footprints unverified)"],
            ["Battery Compartment", "62.0 × 32.0 mm clear tray, 28.6 mm height to deck (2S 7.4 V Li-ion/LiPo planned)"],
            ["Charging Interface", "Rear-right USB-C 2S cradle (SoBotz SBTZ00017 39 × 18 × 6.3 mm envelope)"],
            ["Controller", "ESP32-S3 (generic 58 × 32 mm carrier; exact board SKU unverified)"],
            ["Sensors & Vision", "Forward camera bracket + 3 × VL53L0X ToF front bar"],
            ["Drive Configuration", "4WD differential / skid-steer direct drive"],
        ],
        dimension_defs=[
            {"id": "length", "label": "Length", "value": "164.0 mm", "category": "overall",
             "start": [-89.0, -94.0, -6.95], "end": [75.0, -94.0, -6.95],
             "extStart": [-89.0, -55.0, -6.95], "extEnd": [75.0, -52.5, -6.95], "defaultOn": True},
            {"id": "width", "label": "Width", "value": "137.0 mm", "category": "overall",
             "start": [104.0, -68.5, -6.95], "end": [104.0, 68.5, -6.95],
             "extStart": [75.0, -68.5, -6.95], "extEnd": [75.0, 68.5, -6.95], "defaultOn": True},
            {"id": "height", "label": "Height", "value": "73.95 mm", "category": "overall",
             "start": [-116.0, 0.0, -6.95], "end": [-116.0, 0.0, 67.0],
             "extStart": [-89.0, 0.0, -6.95], "extEnd": [-60.0, 0.0, 67.0], "defaultOn": True},
            {"id": "wheelbase", "label": "Wheelbase", "value": "104.0 mm", "category": "drivetrain",
             "start": [-52.0, 96.0, 15.5], "end": [52.0, 96.0, 15.5],
             "extStart": [-52.0, 68.5, 15.5], "extEnd": [52.0, 68.5, 15.5], "defaultOn": True},
            {"id": "front_track", "label": "Front Track", "value": "123.0 mm", "category": "drivetrain",
             "start": [-52.0, -61.5, 76.0], "end": [-52.0, 61.5, 76.0],
             "extStart": [-52.0, -61.5, 38.0], "extEnd": [-52.0, 61.5, 38.0], "defaultOn": False},
            {"id": "rear_track", "label": "Rear Track", "value": "123.0 mm", "category": "drivetrain",
             "start": [52.0, -61.5, 76.0], "end": [52.0, 61.5, 76.0],
             "extStart": [52.0, -61.5, 38.0], "extEnd": [52.0, 61.5, 38.0], "defaultOn": False},
            {"id": "wheel_dia", "label": "Wheel Ø", "value": "45.0 mm (44.90)", "category": "component",
             "start": [52.0, 84.0, -6.95], "end": [52.0, 84.0, 38.0],
             "extStart": [52.0, 68.5, -6.95], "extEnd": [52.0, 68.5, 38.0], "defaultOn": False},
            {"id": "clearance", "label": "Clearance", "value": "7.0 mm (6.95)", "category": "drivetrain",
             "start": [0.0, -76.0, -6.95], "end": [0.0, -76.0, 0.0],
             "extStart": [0.0, -52.5, -6.95], "extEnd": [0.0, -52.5, 0.0], "defaultOn": True},
        ],
    )

    rugged = build_vehicle(
        vid="rugged",
        title="Rugged 37D 4WD Rover",
        subtitle="360 mm-Class All-Terrain Modular ROS 2 & LiDAR-Ready 4WD Platform",
        project_dir=ROOT / "02_Rugged_37D_Future_Proof",
        val_path=ROOT / "02_Rugged_37D_Future_Proof/audit/validation_results.json",
        meta_map=RUGGED_META,
        nominal_dims={
            "overallLength": 360.0, "overallWidth": 322.0, "overallHeight": 190.0,
            "frameLength": 330.0, "frameWidth": 242.0, "railSection": [24.0, 24.0],
            "wheelbase": 230.0, "frontTrack": 290.0, "rearTrack": 290.0,
            "wheelDiameter": 100.0, "wheelWidth": 32.0,
            "groundClearanceNominal": 24.0, "groundClearanceStatic": 24.0,
            "upperDeck": [220.0, 180.0, 6.0], "batteryCavity": [200.0, 80.0, 56.0],
        },
        specs=[
            ["Overall Length", "360.0 mm (X: −180.0 to +180.0 mm; Rails: 330.0 mm)"],
            ["Overall Width", "322.0 mm (Y: −161.0 to +161.0 mm; Rails outer: 242.0 mm)"],
            ["Overall Height", "190.0 mm (Z: −24.0 mm ground to +166.0 mm LiDAR plate top)"],
            ["Wheelbase", "230.0 mm (Front axle X = −115.0 mm; Rear axle X = +115.0 mm)"],
            ["Track Width (Front / Rear)", "290.0 mm / 290.0 mm (Wheel midplanes Y = ±145.0 mm)"],
            ["Wheel Diameter × Width", "100.0 mm × 32.0 mm (6 mm D-shaft hub + radial M4 set screw)"],
            ["Ground Clearance", "24.0 mm measured under frame rails and front/rear bumpers"],
            ["Chassis Material", "Hybrid: Aluminium 24 × 24 mm rails/crossmembers + PETG/ASA printed modules"],
            ["Motor Type", "4 × 37D-class 12 V encoder gearmotors (Pololu 37D / JGB37-520 family, R=15.5 mm hex PCD)"],
            ["Motor Drivers", "2 × Cytron MDD10A dual 10 A (or 4 × BTS7960 budget option; exact SKU TBD)"],
            ["Battery Compartment", "200.0 × 80.0 mm low-CoG tray, 56.0 mm clear height (4S LiFePO4 or 3S LiPo)"],
            ["Compute & Control", "Raspberry Pi 5 (true 58 × 49 mm M2.5 carrier) + ESP32-S3 real-time controller"],
            ["Sensors & Autonomy", "Center-mounted 360° LiDAR mast/plate (Z=166) + Forward Camera + 3 × ToF bar"],
            ["Optional Bearing Block", "Standalone 626-2RS (Ø19 OD / Ø6 ID) pillow block exported for extended-shaft builds"],
            ["Drive Configuration", "4WD differential / skid-steer with 8-channel AB quadrature encoder feedback"],
        ],
        dimension_defs=[
            {"id": "length", "label": "Length", "value": "360.0 mm", "category": "overall",
             "start": [-180.0, -218.0, -24.0], "end": [180.0, -218.0, -24.0],
             "extStart": [-180.0, -121.0, -24.0], "extEnd": [180.0, -121.0, -24.0], "defaultOn": True},
            {"id": "width", "label": "Width", "value": "322.0 mm", "category": "overall",
             "start": [235.0, -161.0, -24.0], "end": [235.0, 161.0, -24.0],
             "extStart": [165.0, -161.0, -24.0], "extEnd": [165.0, 161.0, -24.0], "defaultOn": True},
            {"id": "height", "label": "Height", "value": "190.0 mm", "category": "overall",
             "start": [-235.0, 0.0, -24.0], "end": [-235.0, 0.0, 166.0],
             "extStart": [-180.0, 0.0, -24.0], "extEnd": [-55.0, 0.0, 166.0], "defaultOn": True},
            {"id": "wheelbase", "label": "Wheelbase", "value": "230.0 mm", "category": "drivetrain",
             "start": [-115.0, 222.0, 26.0], "end": [115.0, 222.0, 26.0],
             "extStart": [-115.0, 161.0, 26.0], "extEnd": [115.0, 161.0, 26.0], "defaultOn": True},
            {"id": "front_track", "label": "Front Track", "value": "290.0 mm", "category": "drivetrain",
             "start": [-115.0, -145.0, 134.0], "end": [-115.0, 145.0, 134.0],
             "extStart": [-115.0, -145.0, 76.0], "extEnd": [-115.0, 145.0, 76.0], "defaultOn": False},
            {"id": "rear_track", "label": "Rear Track", "value": "290.0 mm", "category": "drivetrain",
             "start": [115.0, -145.0, 134.0], "end": [115.0, 145.0, 134.0],
             "extStart": [115.0, -145.0, 76.0], "extEnd": [115.0, 145.0, 76.0], "defaultOn": False},
            {"id": "wheel_dia", "label": "Wheel Ø", "value": "100.0 mm", "category": "component",
             "start": [115.0, 192.0, -24.0], "end": [115.0, 192.0, 76.0],
             "extStart": [115.0, 161.0, -24.0], "extEnd": [115.0, 161.0, 76.0], "defaultOn": False},
            {"id": "clearance", "label": "Clearance", "value": "24.0 mm", "category": "drivetrain",
             "start": [0.0, -182.0, -24.0], "end": [0.0, -182.0, 0.0],
             "extStart": [0.0, -121.0, -24.0], "extEnd": [0.0, -121.0, 0.0], "defaultOn": True},
        ],
    )

    payload = {
        "units": "mm",
        "coordinateSystem": "Right-handed CAD Z-up (Front = -X, Rear = +X, Left = -Y, Right = +Y, Up = +Z)",
        "vehicles": {"cute": cute, "rugged": rugged},
    }
    out = DATA_DIR / "vehicles.json"
    out.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"Built {out}: cute={cute['totalModelBytes']/1e6:.2f} MB ({len(cute['components'])} parts), rugged={rugged['totalModelBytes']/1e6:.2f} MB ({len(rugged['components'])} parts)")


if __name__ == "__main__":
    main()
