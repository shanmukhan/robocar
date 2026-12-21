#!/usr/bin/env python3
"""
Design 1 (Fully Enclosed Rugged 4WD Robotic Rover) — Stage 3:
Integrated Angular Front Bumper with Left & Right Recessed Ultrasonic Mounts,
Ultrasonic Transducer Reference Solids, Removable Rear Electronics Maintenance Panel
(Recessed Protected Power Switch, Charging Port, USB-C Access & Dust-Baffled Vents),
and Reinforced Angular Rear Impact Bumper.
"""
from pathlib import Path

from sc_builder import PartScript, SolidCraftMCPSession

OUT_ROOT = Path(__file__).resolve().parent / "01_Cute_N20_4WD"


def make_front_bumper() -> tuple[PartScript, tuple]:
    """
    Reinforced angular TPU 95A front bumper (world X = -91..-77 mm, Y = -53.5..+53.5 mm, Z = 0..25.5 mm).
    Integrates Left (Y = -26.5 mm) and Right (Y = +26.5 mm) deeply recessed ultrasonic sensor mounts
    with wide unobstructed sensing cones and 4x M3 fasteners. Prints flat on front face with ZERO supports!
    """
    p = PartScript("front_bumper")
    p.param("BUMP_W", "107 mm", "Front bumper overall width (matches enclosed upper shell)", favorite=True)
    p.param("BUMP_D", "14 mm", "Front bumper impact depth along X", favorite=True)
    p.param("BUMP_H", "25.5 mm", "Front bumper height", favorite=True)
    p.param("FACET_C", "7.5 mm", "45-deg angular outer corner facet (6 mm tyre clearance)")
    p.param("US_Y", "26.5 mm", "Left/Right ultrasonic sensor Y offset from centerline", favorite=True)
    p.param("US_Z", "13.5 mm", "Ultrasonic sensor centerline Z height", favorite=True)
    p.param("US_BORE_D", "18.5 mm", "Configurable ultrasonic barrel bore (16..22.5 mm)", favorite=True)
    p.param("US_RECESS_D", "24.8 mm", "Recessed protective outer sensing bezel diameter (>110 deg clear cone)")
    p.param("M3_D", "3.4 mm", "M3 mounting bolt clearance")
    p.material("TPU_CarbonBlack", 1.21, "#141619", metallic=0.04, roughness=0.68)

    # 1. Angular faceted planform profile (X = -14..0, Y = -53.5..+53.5 with 45-deg front corner facets!)
    p.sketch("FrontBumpPlanSk", plane="XY")
    p.closed_poly([
        ("0 mm", "-BUMP_W/2"),
        ("-BUMP_D + FACET_C", "-BUMP_W/2"),
        ("-BUMP_D", "-(BUMP_W/2 - FACET_C)"),
        ("-BUMP_D", "BUMP_W/2 - FACET_C"),
        ("-BUMP_D + FACET_C", "BUMP_W/2"),
        ("0 mm", "BUMP_W/2"),
    ])
    p.end_sketch()
    p.extrude("FrontBumpExt", "BUMP_H", body_name="FrontBumper")

    # 2. Left & Right Recessed Ultrasonic Protective Bezels (4.5 mm deep setback from X = -14 to -9.5 mm)
    p.sketch("FrontUsRecessSk", plane="YZ", offset="-BUMP_D - 0.5 mm")
    for sy in ("-1", "1"):
        p.circle(f"({sy})*US_Y", "US_Z", "US_RECESS_D")
    p.end_sketch()
    p.extrude("FrontUsRecessCut", "5 mm", operation="cut")

    # 3. Left & Right Ultrasonic Sensor Barrel Through-Bores (X = -14..0)
    p.sketch("FrontUsBarrelSk", plane="YZ", offset="-BUMP_D - 0.5 mm")
    for sy in ("-1", "1"):
        p.circle(f"({sy})*US_Y", "US_Z", "US_BORE_D")
    p.end_sketch()
    p.extrude("FrontUsBarrelCut", "BUMP_D + 1 mm", operation="cut")

    # 4. 4x Recessed M3 Mounting Screw Bores + Deep Socket-Head Counterbores (Y = +-48.0 & +-8.5, Z = 11.0)
    p.sketch("FrontBumpBoltsSk", plane="YZ", offset="-BUMP_D - 0.5 mm")
    for sy in ("-1", "1"):
        for by in (8.5, 48.0):
            p.circle(f"({sy})*{by} mm", "11 mm", "M3_D")
    p.end_sketch()
    p.extrude("FrontBumpBoltsCut", "BUMP_D + 1 mm", operation="cut")

    p.sketch("FrontBumpBoltCbSk", plane="YZ", offset="-BUMP_D - 0.5 mm")
    for sy in ("-1", "1"):
        for by in (8.5, 48.0):
            p.circle(f"({sy})*{by} mm", "11 mm", "6.2 mm")
    p.end_sketch()
    p.extrude("FrontBumpBoltCbCut", "8.5 mm", operation="cut")

    # 5. Internal Rear-Open TPU Impact Crush Pockets (YZ plane at X = +0.5 mm, cut -8.5 mm inward)
    p.sketch("FrontBumpCrushSk", plane="YZ", offset="0.5 mm")
    p.rounded_rect("-5.2 mm", "4 mm", "5.2 mm", "21.5 mm", "1.5 mm")
    for sy in ("-1", "1"):
        p.rounded_rect(f"({sy})*39.5 mm", "4 mm", f"({sy})*44.2 mm", "21.5 mm", "1.2 mm")
    p.end_sketch()
    p.extrude("FrontBumpCrushCut", "8.5 mm", operation="cut", direction="negative")

    p.assign_material("FrontBumper", "TPU_CarbonBlack")
    # Print flat on front impact face X = -14.0 mm — ZERO overhang supports!
    p.print_face("FrontBumper", [-14, 0, 12])
    p.metadata("D1-16", "Integrated Angular Front Bumper with Left & Right Recessed Ultrasonic Mounts (TPU 95A)")
    return p, ([-14.0, -53.5, 0.0], [0.0, 53.5, 25.5])


def make_ultrasonic_transducer_ref() -> tuple[PartScript, tuple]:
    """Reference waterproof cylindrical ultrasonic sensor (Ø18 x 12 mm) seated in front bumper pockets."""
    p = PartScript("ultrasonic_transducer_ref")
    p.param("CAN_D", "18 mm", "Ultrasonic transducer outer diameter", favorite=True)
    p.param("CAN_L", "12 mm", "Ultrasonic transducer body depth")
    p.material("Sensor_Aluminum", 2.70, "#64748b", metallic=0.75, roughness=0.28)

    # Local +X points rearward into hull (X = 0 is front acoustic diaphragm flush at recessed pocket X = -86.5 mm)
    p.sketch("UsCanSk", plane="YZ", offset="0 mm")
    p.circle("0 mm", "0 mm", "CAN_D")
    p.end_sketch()
    p.extrude("UsCanExt", "CAN_L", body_name="UltrasonicTransducerRef")

    p.assign_material("UltrasonicTransducerRef", "Sensor_Aluminum")
    p.metadata("D1-19", "Recessed Ultrasonic Sensor Envelope (Reference Only — Do Not Print)")
    return p, ([0.0, -9.0, -9.0], [12.0, 9.0, 9.0])


def make_rear_maintenance_panel() -> tuple[PartScript, tuple]:
    """
    Removable Rear Electronics Maintenance & Connector Access Panel (ASA Dark Grey #3f3f46).
    World placement: (X = +77.0, Y = 0.0, Z = 20.2 mm) -> spans Z = 20.2..39.2 mm.
    Features deeply recessed protective shrouds around the Main Power Switch, Charging Connector,
    and Diagnostic USB-C Port, plus dust-baffled ventilation louvers and 4x M3 corner screws.
    Prints flat on its unbroken X_local = +6.0 mm outer face with ZERO supports!
    """
    p = PartScript("rear_maintenance_panel")
    p.param("PANEL_W", "99 mm", "Rear maintenance cover width", favorite=True)
    p.param("PANEL_H", "19 mm", "Rear maintenance cover height (world Z = 20.2..39.2 mm)", favorite=True)
    p.param("ARMOR_T", "6 mm", "Recessed-shroud armor bezel thickness along X")
    p.param("RABBET_IN", "1.6 mm", "Inner dust-seal rabbet step into rear portal")
    p.param("SW_W", "19.2 mm", "Protected KCD11 power switch cutout width", favorite=True)
    p.param("SW_H", "13 mm", "Protected KCD11 power switch cutout height", favorite=True)
    p.param("CHG_W", "12 mm", "Charging connector port width (XT30 / DC5521)", favorite=True)
    p.param("CHG_H", "8.5 mm", "Charging connector port height", favorite=True)
    p.param("M3_D", "3.4 mm", "M3 corner screw clearance")
    p.material("ASA_SubtleGrey", 1.07, "#3f3f46", metallic=0.08, roughness=0.50)

    # 1. Outer 6 mm thick armor panel (X = 0..+6, Y = -49.5..+49.5, Z = 0..19.0)
    p.sketch("RearPanelOuterSk", plane="YZ", offset="0 mm")
    p.rounded_rect("-PANEL_W/2", "0 mm", "PANEL_W/2", "PANEL_H", "2 mm")
    p.end_sketch()
    p.extrude("RearPanelOuterExt", "ARMOR_T", body_name="RearMaintenancePanel")

    # 2. Inner dust-seal rabbet block fitting inside +-43.5 mm rear hull portal (X = -1.6..0, Y = -42.9..+42.9, Z = 1.2..17.8)
    p.sketch("RearPanelRabbetSk", plane="YZ", offset="-RABBET_IN")
    p.rounded_rect("-42.9 mm", "1.2 mm", "42.9 mm", "17.8 mm", "1.5 mm")
    p.end_sketch()
    p.extrude("RearPanelRabbetExt", "RABBET_IN", operation="join")

    # 3. Recessed Protective Switch & Charging Connector Shroud Pocket (cut 3.2 mm deep from outer face X = +6.0!)
    #    Protects switch rocker & charge socket inside a solid 3.2 mm armored bezel rim!
    p.sketch("RearShroudPocketSk", plane="YZ", offset="ARMOR_T + 0.5 mm")
    # Right pocket: Switch (Y = +29) + Charge Port (Y = +10)
    p.rounded_rect("2 mm", "2 mm", "41 mm", "17 mm", "1.8 mm")
    # Center-left recessed USB-C diagnostic access pocket (Y = -14, Z_local = 9.3 -> world Z = 29.5!)
    p.rounded_rect("-21.5 mm", "4.5 mm", "-6.5 mm", "14.1 mm", "1.5 mm")
    p.end_sketch()
    p.extrude("RearShroudPocketCut", "3.7 mm", operation="cut", direction="negative")

    # 4. Through-Cutouts for Power Switch, Charging Connector & USB-C Port
    p.sketch("RearPortsThroughSk", plane="YZ", offset="ARMOR_T + 0.5 mm")
    p.center_rect("29.5 mm", "9.5 mm", "SW_W", "SW_H")
    p.center_rect("10.5 mm", "9.5 mm", "CHG_W", "CHG_H")
    p.center_rect("-14 mm", "9.3 mm", "11.5 mm", "5.8 mm")
    p.end_sketch()
    p.extrude("RearPortsThroughCut", "ARMOR_T + RABBET_IN + 1 mm", operation="cut", direction="negative")

    # 5. Dust-Resistant Labyrinth Ventilation Slots on Left Rear Zone (Y = -32.5 mm)
    p.sketch("RearExtVentsSk", plane="YZ", offset="ARMOR_T + 0.5 mm")
    for vz in (4.8, 9.5, 14.2):
        p.center_rect("-32.5 mm", f"{vz} mm", "16 mm", "1.8 mm")
    p.end_sketch()
    p.extrude("RearExtVentsCut", "4.2 mm", operation="cut", direction="negative")

    p.sketch("RearIntVentsSk", plane="YZ", offset="-RABBET_IN - 0.5 mm")
    for vz in (5.9, 10.6, 15.3):
        p.center_rect("-32.5 mm", f"{vz} mm", "16 mm", "2.0 mm")
    p.end_sketch()
    p.extrude("RearIntVentsCut", "RABBET_IN + 3.2 mm", operation="cut")

    # 6. 4x Corner M3 Fastener Holes + Recessed Socket-Head Counterbores (Y = +-46.5, Z_local = 3.8 & 15.3 -> world Z = 24.0 & 35.5)
    p.sketch("RearPanelBoltsSk", plane="YZ", offset="ARMOR_T + 0.5 mm")
    for sy in (-46.5, 46.5):
        for bz in (3.8, 15.3):
            p.circle(f"{sy} mm", f"{bz} mm", "M3_D")
    p.end_sketch()
    p.extrude("RearPanelBoltsCut", "ARMOR_T + 2 mm", operation="cut", direction="negative")

    p.sketch("RearPanelBoltCbSk", plane="YZ", offset="ARMOR_T + 0.5 mm")
    for sy in (-46.5, 46.5):
        for bz in (3.8, 15.3):
            p.circle(f"{sy} mm", f"{bz} mm", "5.8 mm")
    p.end_sketch()
    p.extrude("RearPanelBoltCbCut", "3.0 mm", operation="cut", direction="negative")

    p.assign_material("RearMaintenancePanel", "ASA_SubtleGrey")
    # Print flat on unbroken outer armor face X = +6.0 mm — ZERO overhang supports!
    p.print_face("RearMaintenancePanel", [6, -32, 2])
    p.metadata("D1-15", "Removable Rear Electronics Maintenance Cover with Recessed Switch & Charge Shrouds")
    return p, ([-1.6, -49.5, 0.0], [6.0, 49.5, 19.0])


def make_rear_bumper() -> tuple[PartScript, tuple]:
    """
    Reinforced angular TPU 95A rear impact bumper (world X = +77..+89 mm, Y = -53.5..+53.5 mm, Z = 0..19.8 mm).
    Sits cleanly below the removable rear maintenance panel; prints flat on rear face with ZERO supports!
    """
    p = PartScript("rear_bumper")
    p.param("BUMP_W", "107 mm", "Rear bumper overall width", favorite=True)
    p.param("BUMP_D", "12 mm", "Rear bumper impact depth along X", favorite=True)
    p.param("BUMP_H", "19.8 mm", "Rear bumper height below rear maintenance cover", favorite=True)
    p.param("FACET_C", "7.5 mm", "45-deg angular outer corner facet (6 mm tyre clearance)")
    p.param("M3_D", "3.4 mm", "M3 mounting bolt clearance")
    p.material("TPU_CarbonBlack", 1.21, "#141619", metallic=0.04, roughness=0.68)

    p.sketch("RearBumpPlanSk", plane="XY")
    p.closed_poly([
        ("0 mm", "-BUMP_W/2"),
        ("BUMP_D - FACET_C", "-BUMP_W/2"),
        ("BUMP_D", "-(BUMP_W/2 - FACET_C)"),
        ("BUMP_D", "BUMP_W/2 - FACET_C"),
        ("BUMP_D - FACET_C", "BUMP_W/2"),
        ("0 mm", "BUMP_W/2"),
    ])
    p.end_sketch()
    p.extrude("RearBumpExt", "BUMP_H", body_name="RearBumper")

    # 4x Recessed M3 Mounting Screw Bores + Counterbores (Y = +-48.0 & +-18.0, Z = 11.0)
    p.sketch("RearBumpBoltsSk", plane="YZ", offset="BUMP_D + 0.5 mm")
    for sy in ("-1", "1"):
        for by in (18.0, 48.0):
            p.circle(f"({sy})*{by} mm", "11 mm", "M3_D")
    p.end_sketch()
    p.extrude("RearBumpBoltsCut", "BUMP_D + 1 mm", operation="cut", direction="negative")

    p.sketch("RearBumpBoltCbSk", plane="YZ", offset="BUMP_D + 0.5 mm")
    for sy in ("-1", "1"):
        for by in (18.0, 48.0):
            p.circle(f"({sy})*{by} mm", "11 mm", "6.2 mm")
    p.end_sketch()
    p.extrude("RearBumpBoltCbCut", "7 mm", operation="cut", direction="negative")

    # Internal TPU Impact Crush Pockets (cut from inner face X = -0.5 mm by +8.0 mm)
    p.sketch("RearBumpCrushSk", plane="YZ", offset="-0.5 mm")
    p.rounded_rect("-11 mm", "3.5 mm", "11 mm", "16.3 mm", "1.5 mm")
    for sy in ("-1", "1"):
        p.rounded_rect(f"({sy})*25 mm", "3.5 mm", f"({sy})*41 mm", "16.3 mm", "1.5 mm")
    p.end_sketch()
    p.extrude("RearBumpCrushCut", "8 mm", operation="cut")

    p.assign_material("RearBumper", "TPU_CarbonBlack")
    # Print flat on outer rear impact face X = +12.0 mm — ZERO overhang supports!
    p.print_face("RearBumper", [12, 0, 10])
    p.metadata("D1-17", "Reinforced Angular Rear Impact Bumper (TPU 95A Matte Carbon)")
    return p, ([0.0, -53.5, 0.0], [12.0, 53.5, 19.8])


if __name__ == "__main__":
    with SolidCraftMCPSession() as mcp:
        for fn, pr in [
            (make_front_bumper, True),
            (make_ultrasonic_transducer_ref, False),
            (make_rear_maintenance_panel, True),
            (make_rear_bumper, True),
        ]:
            part, bbox = fn()
            rep = mcp.build_and_verify_part(part, OUT_ROOT, bbox, printable=pr)
            print(f"[D1 Stage 3 OK] {rep['part']}: extents={rep['extents_mm']} sketches={rep['sketch_count']}(dof=0)")
