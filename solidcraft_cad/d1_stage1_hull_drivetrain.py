#!/usr/bin/env python3
"""
Design 1 (Fully Enclosed Rugged 4WD Robotic Rover) — Stage 1:
Ribbed Monocoque Lower Hull, Preserved 4WD N20 Drivetrain (Matte Black / Gunmetal Styling),
Central Low-CoG Adaptable Battery Platform & Placeholder, and Anycubic Kobra X Fit Coupon.
"""
import math
from pathlib import Path

from sc_builder import PartScript, SolidCraftMCPSession, rot_x_matrix, rot_z_matrix

OUT_ROOT = Path(__file__).resolve().parent / "01_Cute_N20_4WD"


def _mat_mul4(a: list, b: list) -> list:
    out = [0.0] * 16
    for r in range(4):
        for c in range(4):
            out[r * 4 + c] = round(sum(a[r * 4 + k] * b[k * 4 + c] for k in range(4)), 12)
    return out


def wheel_world_matrix(sx: int, sy: int, wheelbase: float = 104.0, wheel_inboard_y: float = 55.5,
                       shaft_z: float = 13.0) -> list:
    tx = sx * (wheelbase / 2.0)
    ty = sy * wheel_inboard_y
    if sy == 1:
        return rot_x_matrix(-90.0, tx, ty, shaft_z)
    return _mat_mul4(rot_z_matrix(180.0, tx, ty, shaft_z), rot_x_matrix(-90.0, 0.0, 0.0, 0.0))


def make_enclosed_lower_hull() -> tuple[PartScript, tuple]:
    p = PartScript("enclosed_lower_hull")
    p.param("HULL_L", "154 mm", "Enclosed lower hull length (<=260 mm Kobra X limit)", favorite=True)
    p.param("HULL_W", "105 mm", "Preserved lower hull width between wheel arches", favorite=True)
    p.param("FLOOR_T", "4 mm", "Armored lower belly plate thickness", favorite=True)
    p.param("SPLIT_Z", "39.5 mm", "Upper body shell mating split-plane height", favorite=True)
    p.param("DECK_LEDGE_Z", "22.5 mm", "Internal ring electronics deck support ledge Z")
    p.param("WHEELBASE", "104 mm", "Preserved 4WD axle wheelbase (X = +-52 mm)", favorite=True)
    p.param("MOTOR_BOLT_DX", "11.2 mm", "Preserved motor bracket M3 bolt half-pitch")
    p.param("MOTOR_BOLT_Y", "39.5 mm", "Preserved motor bracket M3 bolt Y offset")
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.param("M3_INS_D", "4.2 mm", "M3 brass heat-set insert melt bore")
    p.param("M3_CB_D", "6.4 mm", "Flush belly M3 screw head counterbore")
    p.param("M3_CB_H", "1.6 mm", "Flush belly counterbore depth")
    p.material("PETG_MatteGraphite", 1.27, "#18181b", metallic=0.06, roughness=0.58)

    # 1. Armored 4 mm belly plate (154 x 105 x 4 mm, R5 corners, zero belly holes open to dirt!)
    p.sketch("HullFloorSk", plane="XY")
    p.rounded_rect("-HULL_L/2", "-HULL_W/2", "HULL_L/2", "HULL_W/2", "5 mm")
    p.end_sketch()
    p.extrude("HullFloorExt", "FLOOR_T", body_name="EnclosedLowerHull")

    # 2. Monolithic R5 perimeter hull wall (Z = 4.0..39.5 mm) matching the floor profile to 0.000 mm!
    p.sketch("HullPerimeterRingSk", plane="XY", offset="FLOOR_T")
    p.rounded_rect("-HULL_L/2", "-HULL_W/2", "HULL_L/2", "HULL_W/2", "5 mm")
    p.rect("-73.5 mm", "-45.5 mm", "73.5 mm", "45.5 mm")
    p.end_sketch()
    p.extrude("HullPerimeterRingExt", "SPLIT_Z - FLOOR_T", operation="join")

    # 3. Reinforce the 4 Corner Pillars inward to |Y| = 43.5 mm (|X| = 67..73.5) for M3 heat-set inserts
    p.sketch("CornerButtressSk", plane="XY", offset="FLOOR_T")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.rect(f"({sx})*67 mm", f"({sy})*43.5 mm", f"({sx})*73.8 mm", f"({sy})*46 mm")
    p.end_sketch()
    p.extrude("CornerButtressExt", "SPLIT_Z - FLOOR_T", operation="join")

    # 4. Cut the 4 Wheel-Arch Motor Portals (|X| = 36.8..67.0, |Y| = 44..54, Z = 4.0..40.5)
    #    (Upper body shell's 4 downward fender skirts seal Z = 20.0..39.5 when closed!)
    p.sketch("WheelArchPortalsSk", plane="XY", offset="FLOOR_T")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.rect(f"({sx})*36.8 mm", f"({sy})*44 mm", f"({sx})*67 mm", f"({sy})*54 mm")
    p.end_sketch()
    p.extrude("WheelArchPortalsCut", "SPLIT_Z", operation="cut")

    # 5. Cut Left & Right Stepped-Rabbet Side Service Portals (Z = 7.2..40.5 mm, keeping a 3.2 mm bottom dust curb!):
    #    - Outer rabbet seat: X = -25.0..+25.0, |Y| = 49.3..54.0 (leaves 3.8 mm thick rabbet flange |Y| = 45.5..49.3 at |X| = 20.2..25.0!)
    #    - Inner clear service access opening: X = -20.2..+20.2, |Y| = 44.5..54.0
    p.sketch("SideServiceRabbetSk", plane="XY", offset="FLOOR_T + 3.2 mm")
    for sy in ("-1", "1"):
        p.rect("-25 mm", f"({sy})*49.3 mm", "25 mm", f"({sy})*54 mm")
    p.end_sketch()
    p.extrude("SideServiceRabbetCut", "SPLIT_Z", operation="cut")

    p.sketch("SideServiceClearSk", plane="XY", offset="FLOOR_T + 3.2 mm")
    for sy in ("-1", "1"):
        p.rect("-20.2 mm", f"({sy})*44.5 mm", "20.2 mm", f"({sy})*54 mm")
    p.end_sketch()
    p.extrude("SideServiceClearCut", "SPLIT_Z", operation="cut")

    # 6. Cut Rear Maintenance & Connector Portal above Rear Bumper Sill (X = 72..78, Y = -43.5..+43.5, Z = 20.0..40.5)
    p.sketch("RearMaintPortalSk", plane="XY", offset="20 mm")
    p.rect("72 mm", "-43.5 mm", "78 mm", "43.5 mm")
    p.end_sketch()
    p.extrude("RearMaintPortalCut", "SPLIT_Z", operation="cut")

    # 7. Internal Electronics Ring-Deck Support Bosses (Z = 4.0..22.5 mm) at (+-31, +-41.5) and (+-70.5, +-39.0)
    p.sketch("DeckSupportBossesSk", plane="XY", offset="FLOOR_T")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.rounded_rect(f"({sx})*27 mm", f"({sy})*38 mm", f"({sx})*35 mm", f"({sy})*46 mm", "1.5 mm")
            p.rounded_rect(f"({sx})*67.2 mm", f"({sy})*35.5 mm", f"({sx})*74 mm", f"({sy})*44 mm", "1.5 mm")
    p.end_sketch()
    p.extrude("DeckSupportBossesExt", "DECK_LEDGE_Z - FLOOR_T", operation="join")

    # 8. Internal Structural Stiffening Ribs & Protected Cable Channels (Z = 4.0..12.0 mm)
    p.sketch("InternalRibsSk", plane="XY", offset="FLOOR_T")
    for sy in ("-1", "1"):
        p.rect("-74 mm", f"({sy})*22.3 mm", "-35 mm", f"({sy})*24.1 mm")
        p.rect("-27 mm", f"({sy})*22.3 mm", "27 mm", f"({sy})*24.1 mm")
        p.rect("35 mm", f"({sy})*22.3 mm", "74 mm", f"({sy})*24.1 mm")
    for sx in ("-1", "1"):
        p.rect(f"({sx})*38.2 mm", "-22.2 mm", f"({sx})*40.2 mm", "-8 mm")
        p.rect(f"({sx})*38.2 mm", "8 mm", f"({sx})*40.2 mm", "22.2 mm")
    p.end_sketch()
    p.extrude("InternalRibsExt", "8 mm", operation="join")

    # 6. Top M3 Brass Heat-Set Insert Bores:
    #    - 8x at Z = SPLIT_Z (39.5 mm) for Upper Body Shell: (+-72.0, +-48.0) and (+-31.0, +-49.0)
    p.sketch("UpperShellInsertSk", plane="XY", offset="SPLIT_Z")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*72 mm", f"({sy})*48 mm", "M3_INS_D")
            p.circle(f"({sx})*31 mm", f"({sy})*49 mm", "M3_INS_D")
    p.end_sketch()
    p.extrude("UpperShellInsertCut", "8 mm", operation="cut", direction="negative")

    #    - 8x at Z = DECK_LEDGE_Z (22.5 mm) for Internal Electronics Ring-Deck: (+-31.0, +-41.5) and (+-70.5, +-39.0)
    p.sketch("DeckInsertSk", plane="XY", offset="DECK_LEDGE_Z")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*31 mm", f"({sy})*41.5 mm", "M3_INS_D")
            p.circle(f"({sx})*70.5 mm", f"({sy})*39 mm", "M3_INS_D")
    p.end_sketch()
    p.extrude("DeckInsertCut", "7 mm", operation="cut", direction="negative")

    # 7. Belly Mounting Holes (8x preserved N20 motor bolts + 4x central battery platform M3 bolts) + Flush Underside Counterbores
    belly_holes = []
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            for dx in ("-MOTOR_BOLT_DX", "MOTOR_BOLT_DX"):
                belly_holes.append((f"({sx})*(WHEELBASE/2) + ({dx})", f"({sy})*MOTOR_BOLT_Y"))
            # 4x Central battery platform bolts (+-26, +-15)
            belly_holes.append((f"({sx})*26 mm", f"({sy})*15 mm"))

    p.sketch("BellyThroughHolesSk", plane="XY", offset="FLOOR_T")
    for hx, hy in belly_holes:
        p.circle(hx, hy, "M3_D")
    p.end_sketch()
    p.extrude("BellyThroughHolesCut", "FLOOR_T + 1 mm", operation="cut", direction="negative")

    p.sketch("BellyFlushRecessSk", plane="XY")
    for hx, hy in belly_holes:
        p.circle(hx, hy, "M3_CB_D")
    p.end_sketch()
    p.extrude("BellyFlushRecessCut", "M3_CB_H", operation="cut")

    # 8. Horizontal M3 Heat-Set Insert Bores & Ultrasonic Wire Ports on Front (-X) & Rear (+X) Faces (YZ plane: x=+Y, y=+Z)
    # Front bulkhead (-X = -77 mm): 2x Ø19.5 mm ultrasonic barrel/cable pass-throughs at (Y = +-26.5, Z = 13.5)
    # + 4x M3 insert bores for Front Bumper at (Y = +-48.0, Z = 11.0) and (Y = +-11.0, Z = 11.0)
    p.sketch("FrontBulkheadPortsSk", plane="YZ", offset="-HULL_L/2 - 0.5 mm")
    for sy in ("-1", "1"):
        p.circle(f"({sy})*26.5 mm", "13.5 mm", "19.5 mm")
        p.circle(f"({sy})*48 mm", "11 mm", "M3_INS_D")
        p.circle(f"({sy})*8.5 mm", "11 mm", "M3_INS_D")
    p.end_sketch()
    p.extrude("FrontBulkheadPortsCut", "6.5 mm", operation="cut")

    # Rear face (+X = +77 mm):
    # - 4x M3 insert bores for Rear Bumper at (Y = +-48.0, Z = 11.0) and (Y = +-18.0, Z = 11.0)
    # - 4x M3 insert bores for Rear Removable Maintenance Panel at (Y = +-46.5, Z = 24.0) and (Y = +-46.5, Z = 35.5)
    p.sketch("RearBulkheadInsertsSk", plane="YZ", offset="HULL_L/2 + 0.5 mm")
    for sy in ("-1", "1"):
        p.circle(f"({sy})*48 mm", "11 mm", "M3_INS_D")
        p.circle(f"({sy})*18 mm", "11 mm", "M3_INS_D")
        p.circle(f"({sy})*46.5 mm", "24 mm", "M3_INS_D")
        p.circle(f"({sy})*46.5 mm", "35.5 mm", "M3_INS_D")
    p.end_sketch()
    p.extrude("RearBulkheadInsertsCut", "6.5 mm", operation="cut", direction="negative")

    # 9. Horizontal M3 Heat-Set Insert Bores on Left & Right Side-Panel Rabbet Flanges (XZ plane: x=+X, y=-Z, normal=+Y)
    # Flanges sit at |Y| = 49.3 mm; drill inward 4 mm at (X = +-22.5, Z = 22.0)
    for y_off, dirc, idx in (("49.8 mm", "negative", 1), ("-49.8 mm", "positive", 2)):
        p.sketch(f"SidePanelInsertSk{idx}", plane="XZ", offset=y_off)
        for sx in (-22.5, 22.5):
            p.circle(f"{sx} mm", "-22 mm", "M3_INS_D")
        p.end_sketch()
        p.extrude(f"SidePanelInsertCut{idx}", "4.2 mm", operation="cut", direction=dirc)

    p.assign_material("EnclosedLowerHull", "PETG_MatteGraphite")
    p.print_face("EnclosedLowerHull", [0, 0, 0])
    p.metadata("D1-01", "Design 1 Ribbed Enclosed Monocoque Lower Hull (PETG Matte Graphite)")
    return p, ([-77.0, -52.5, 0.0], [77.0, 52.5, 39.5])


def make_n20_motor_bracket() -> tuple[PartScript, tuple]:
    """100% preserved drivetrain mounting geometry; restyled in industrial dark gunmetal PETG."""
    p = PartScript("n20_motor_bracket")
    p.param("N20_GBOX_L", "9 mm", "Configurable N20 gearbox length (6..13 mm)", favorite=True)
    p.param("N20_GBOX_W", "12 mm", "Configurable N20 gearbox width", favorite=True)
    p.param("N20_GBOX_H", "10 mm", "Configurable N20 gearbox height", favorite=True)
    p.param("N20_CAN_L", "16 mm", "Configurable N20 motor can length", favorite=True)
    p.param("SIDE_CLR", "0.25 mm", "Per-side lateral FDM fit clearance")
    p.param("AXIAL_CLR", "0.4 mm", "Axial motor length fit clearance")
    p.param("FRONT_FACE_Y", "1 mm", "Outboard front datum faceplate Y")
    p.param("FRONT_WALL", "1.8 mm", "Front gearbox register wall thickness")
    p.param("REAR_WALL", "2 mm", "Rear motor stop & wire-hood wall thickness")
    p.param("SIDE_WALL", "3 mm", "Reinforced saddle sidewall thickness")
    p.param("FLANGE_W", "29 mm", "Base mounting flange width along X", favorite=True)
    p.param("FLANGE_T", "3.2 mm", "Base mounting flange thickness")
    p.param("AXIS_Z", "9 mm", "Preserved motor shaft Z above hull floor (world Z=13.0 mm)", favorite=True)
    p.param("WALL_TOP_Z", "15.5 mm", "Sidewall top height")
    p.param("BOLT_X", "11.2 mm", "Preserved top-accessible M3 bolt X offset")
    p.param("BOLT_Y", "-13 mm", "Preserved top-accessible M3 bolt Y coordinate")
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.material("PETG_Gunmetal", 1.27, "#374151", metallic=0.12, roughness=0.45)

    total_back = "-(FRONT_WALL - FRONT_FACE_Y + N20_GBOX_L + N20_CAN_L + AXIAL_CLR + REAR_WALL)"
    housing_hw = "(N20_GBOX_W/2 + SIDE_CLR + SIDE_WALL)"
    cav_back = "-(FRONT_WALL - FRONT_FACE_Y + N20_GBOX_L + N20_CAN_L + AXIAL_CLR)"

    p.sketch("BracketFlangeSk", plane="XY")
    p.rounded_rect("-FLANGE_W/2", total_back, "FLANGE_W/2", "FRONT_FACE_Y", "2 mm")
    p.end_sketch()
    p.extrude("BracketFlangeExt", "FLANGE_T", body_name="N20MotorBracket")

    p.sketch("BracketHousingSk", plane="XY")
    p.rect(f"-{housing_hw}", total_back, housing_hw, "FRONT_FACE_Y")
    p.end_sketch()
    p.extrude("BracketHousingExt", "WALL_TOP_Z", operation="join")

    p.sketch("BracketGussetSk", plane="XZ", offset="-5.5 mm")
    p.closed_poly([
        (housing_hw, "-FLANGE_T"),
        ("FLANGE_W/2 - 0.5 mm", "-FLANGE_T"),
        (housing_hw, "-WALL_TOP_Z + 1.5 mm"),
    ])
    p.closed_poly([
        (f"-{housing_hw}", "-FLANGE_T"),
        ("-FLANGE_W/2 + 0.5 mm", "-FLANGE_T"),
        (f"-{housing_hw}", "-WALL_TOP_Z + 1.5 mm"),
    ])
    p.end_sketch()
    p.extrude("BracketGussetExt", "3 mm", operation="join")

    p.sketch("MotorCavitySk", plane="XY", offset="AXIS_Z - N20_GBOX_H/2 - 0.2 mm")
    p.rect("-(N20_GBOX_W/2 + SIDE_CLR)", cav_back, "N20_GBOX_W/2 + SIDE_CLR", "FRONT_FACE_Y - FRONT_WALL")
    p.end_sketch()
    p.extrude("MotorCavityCut", "WALL_TOP_Z", operation="cut")

    p.sketch("FrontShaftSlotSk", plane="XY", offset="AXIS_Z - 2.8 mm")
    p.rect("-2.8 mm", "FRONT_FACE_Y - FRONT_WALL - 0.5 mm", "2.8 mm", "FRONT_FACE_Y + 0.5 mm")
    p.end_sketch()
    p.extrude("FrontShaftSlotCut", "WALL_TOP_Z", operation="cut")

    p.sketch("RearWireSlotSk", plane="XY", offset="AXIS_Z - 4 mm")
    p.rect("-3.5 mm", f"{total_back} - 0.5 mm", "3.5 mm", f"{cav_back} + 0.5 mm")
    p.end_sketch()
    p.extrude("RearWireSlotCut", "WALL_TOP_Z", operation="cut")

    p.sketch("StrapTunnelsSk", plane="YZ", offset="-FLANGE_W/2 - 1 mm")
    p.rect("-8 mm", "1.2 mm", "-4.8 mm", "3.0 mm")
    p.rect("-22 mm", "1.2 mm", "-18.8 mm", "3.0 mm")
    p.end_sketch()
    p.extrude("StrapTunnelsCut", "FLANGE_W + 2 mm", operation="cut")

    p.sketch("BracketBoltSk", plane="XY", offset="FLANGE_T")
    for sx in ("-1", "1"):
        p.circle(f"({sx})*BOLT_X", "BOLT_Y", "M3_D")
    p.end_sketch()
    p.extrude("BracketBoltCut", "FLANGE_T + 1 mm", operation="cut", direction="negative")

    p.assign_material("N20MotorBracket", "PETG_Gunmetal")
    p.print_face("N20MotorBracket", [0, -13, 0])
    p.metadata("D1-02", "Preserved Configurable N20 Motor Bracket (PETG Dark Gunmetal)")
    return p, ([-14.5, -28.2, 0.0], [14.5, 1.0, 15.5])


def make_n20_motor_ref() -> tuple[PartScript, tuple]:
    p = PartScript("n20_motor_ref")
    p.param("N20_GBOX_L", "9 mm", "N20 gearbox length", favorite=True)
    p.param("N20_GBOX_W", "12 mm", "N20 gearbox width")
    p.param("N20_GBOX_H", "10 mm", "N20 gearbox height")
    p.param("N20_CAN_L", "16 mm", "N20 motor can length", favorite=True)
    p.param("SHAFT_D", "3 mm", "N20 output shaft diameter")
    p.param("SHAFT_L", "8.5 mm", "N20 output shaft projection")
    p.param("AXIS_Z", "9 mm", "Shaft axis Z in bracket frame")

    p.sketch("MotorBodySk", plane="XY", offset="AXIS_Z - N20_GBOX_H/2")
    p.rect("-N20_GBOX_W/2", "-1 mm - N20_GBOX_L - N20_CAN_L", "N20_GBOX_W/2", "-1 mm")
    p.end_sketch()
    p.extrude("MotorBodyExt", "N20_GBOX_H", body_name="N20MotorRef")

    p.sketch("PilotBossSk", plane="XZ", offset="-1 mm")
    p.circle("0 mm", "-AXIS_Z", "4 mm")
    p.end_sketch()
    p.extrude("PilotBossExt", "1 mm", operation="join")

    p.sketch("ShaftCylSk", plane="XZ", offset="0 mm")
    p.circle("0 mm", "-AXIS_Z", "SHAFT_D")
    p.end_sketch()
    p.extrude("ShaftCylExt", "SHAFT_L", operation="join")

    p.sketch("ShaftDFlatSk", plane="XY", offset="AXIS_Z - 2 mm")
    p.rect("1.0 mm", "0.5 mm", "2.0 mm", "SHAFT_L + 0.5 mm")
    p.end_sketch()
    p.extrude("ShaftDFlatCut", "4 mm", operation="cut")

    p.assign_material("N20MotorRef", "Steel")
    p.appearance("N20MotorRef", "#64748b", metallic=0.80, roughness=0.28)
    p.metadata("D1-03", "12V N20 Geared DC Motor Envelope (Reference Only — Do Not Print)")
    return p, ([-6.0, -26.0, 4.0], [6.0, 8.5, 14.0])


def make_wheel_hub() -> tuple[PartScript, tuple]:
    p = PartScript("wheel_hub")
    p.param("FLANGE_D", "30 mm", "Hub flange outer diameter", favorite=True)
    p.param("FLANGE_H", "8.5 mm", "Hub flange thickness")
    p.param("BOSS_D", "15 mm", "Wheel locating boss diameter")
    p.param("HUB_H", "10.5 mm", "Overall hub height")
    p.param("SHAFT_BORE_D", "3.24 mm", "D-shaft round bore clearance diameter", favorite=True)
    p.param("D_FLAT_X", "1.14 mm", "D-bore flat X coordinate", favorite=True)
    p.param("BOLT_R", "9.5 mm", "3x M3 axial wheel bolt circle radius")
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.param("NUT_AF", "5.7 mm", "M3 captured hex nut across-flats")
    p.param("NUT_H", "2.6 mm", "M3 captured hex nut pocket depth")
    p.material("PETG_DarkGrey", 1.27, "#3f3f46", metallic=0.15, roughness=0.42)

    p.sketch("HubFlangeSk", plane="XY")
    p.circle("0 mm", "0 mm", "FLANGE_D")
    p.end_sketch()
    p.extrude("HubFlangeExt", "FLANGE_H", body_name="WheelHub")

    p.sketch("HubBossSk", plane="XY")
    p.circle("0 mm", "0 mm", "BOSS_D")
    p.end_sketch()
    p.extrude("HubBossExt", "HUB_H", operation="join")

    p.sketch("HubRoundBoreSk", plane="XY", offset="HUB_H")
    p.circle("0 mm", "0 mm", "SHAFT_BORE_D")
    p.end_sketch()
    p.extrude("HubRoundBoreCut", "HUB_H + 1 mm", operation="cut", direction="negative")

    p.sketch("HubDFlatKeySk", plane="XY")
    p.rect("D_FLAT_X", "-1.3 mm", "2.5 mm", "1.3 mm")
    p.end_sketch()
    p.extrude("HubDFlatKeyJoin", "HUB_H", operation="join")

    p.sketch("HubAxialHoleSk", plane="XY", offset="FLANGE_H")
    p.circle("0 mm", "BOLT_R", "M3_D")
    p.end_sketch()
    p.extrude("HubAxialHole1", "FLANGE_H + 1 mm", operation="cut", direction="negative")
    p.circular_pattern("HubAxialHolePat", ["HubAxialHole1"], count=3, axis="Z")

    p.sketch("HubAxialNutSk", plane="XY")
    p.hex_af("0 mm", "BOLT_R", "NUT_AF", flat_horizontal=True, first_line_id="l1")
    p.end_sketch()
    p.extrude("HubAxialNut1", "NUT_H", operation="cut")
    p.circular_pattern("HubAxialNutPat", ["HubAxialNut1"], count=3, axis="Z")

    p.sketch("RadialGrubBoreSk", plane="YZ", offset="0 mm")
    p.circle("0 mm", "4 mm", "M3_D")
    p.end_sketch()
    p.extrude("RadialGrubBoreCut", "FLANGE_D/2 + 1 mm", operation="cut")

    hw = round(5.7 / math.sqrt(3), 4)
    p.sketch("RadialNutSlotSk", plane="YZ", offset="6.5 mm")
    p.closed_poly([
        (f"-{hw} mm", "4 mm"),
        (f"-{round(hw/2, 4)} mm", "4 mm - NUT_AF/2"),
        (f"{round(hw/2, 4)} mm", "4 mm - NUT_AF/2"),
        (f"{hw} mm", "4 mm"),
        (f"{hw} mm", "9 mm"),
        (f"-{hw} mm", "9 mm"),
    ])
    p.end_sketch()
    p.extrude("RadialNutSlotCut", "NUT_H", operation="cut")

    p.assign_material("WheelHub", "PETG_DarkGrey")
    p.print_face("WheelHub", [11, 0, 0])
    p.metadata("D1-04", "Preserved Positive-Lock 3mm D-Bore Wheel Hub (PETG Gunmetal)")
    return p, ([-15.0, -15.0, 0.0], [15.0, 15.0, 10.5])


def make_wheel_tyre() -> tuple[PartScript, tuple]:
    p = PartScript("wheel_tyre")
    p.param("WHEEL_D", "50 mm", "Preserved rugged wheel diameter", favorite=True)
    p.param("WHEEL_W", "16 mm", "Preserved rugged wheel width", favorite=True)
    p.param("POCKET_CLR", "0.4 mm", "Diametral hub pocket clearance")
    p.param("FLANGE_D", "30 mm", "Mating hub flange diameter")
    p.param("FLANGE_H", "8.7 mm", "Mating hub flange pocket depth")
    p.param("BOSS_D", "15 mm", "Mating hub boss diameter")
    p.param("BOSS_H", "10.8 mm", "Mating hub boss pocket depth")
    p.param("BOLT_R", "9.5 mm", "3x M3 axial bolt circle radius")
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.param("DRIVER_D", "4.5 mm", "Radial hex-driver access window")
    p.material("TPU_MatteBlack", 1.21, "#111827", metallic=0.04, roughness=0.82)

    p.sketch("WheelMainSk", plane="XY")
    p.circle("0 mm", "0 mm", "WHEEL_D")
    p.circle("0 mm", "0 mm", "4 mm")
    p.end_sketch()
    p.extrude("WheelMainExt", "WHEEL_W", body_name="WheelTyre")

    p.sketch("WheelFlangePocketSk", plane="XY")
    p.circle("0 mm", "0 mm", "FLANGE_D + POCKET_CLR")
    p.end_sketch()
    p.extrude("WheelFlangePocketCut", "FLANGE_H", operation="cut")

    p.sketch("WheelBossPocketSk", plane="XY")
    p.circle("0 mm", "0 mm", "BOSS_D + POCKET_CLR")
    p.end_sketch()
    p.extrude("WheelBossPocketCut", "BOSS_H", operation="cut")

    p.sketch("WheelBoltSk", plane="XY", offset="WHEEL_W")
    p.circle("0 mm", "BOLT_R", "M3_D")
    p.end_sketch()
    p.extrude("WheelBolt1", "WHEEL_W + 1 mm", operation="cut", direction="negative")
    p.circular_pattern("WheelBoltPat", ["WheelBolt1"], count=3, axis="Z")

    p.sketch("WheelBoltCbSk", plane="XY", offset="WHEEL_W")
    p.circle("0 mm", "BOLT_R", "6.2 mm")
    p.end_sketch()
    p.extrude("WheelBoltCb1", "2.6 mm", operation="cut", direction="negative")
    p.circular_pattern("WheelBoltCbPat", ["WheelBoltCb1"], count=3, axis="Z")

    p.sketch("RimPortSk", plane="XY", offset="WHEEL_W")
    p.circle("0 mm", "19 mm", "4 mm")
    p.end_sketch()
    p.extrude("RimPort1", "WHEEL_W + 1 mm", operation="cut", direction="negative")
    p.circular_pattern("RimPortPat", ["RimPort1"], count=6, axis="Z")

    c15, s15 = math.cos(math.radians(15)), math.sin(math.radians(15))
    ux, uy = -s15, c15
    p.sketch("TreadLugGrooveSk", plane="XY")
    r_in = "(WHEEL_D/2 - 2.2 mm)"
    r_out = "(WHEEL_D/2 + 1.5 mm)"
    hw = "1.7 mm"
    pts = [
        (f"{r_in}*{round(c15,6)} - {hw}*{round(ux,6)}", f"{r_in}*{round(s15,6)} - {hw}*{round(uy,6)}"),
        (f"{r_out}*{round(c15,6)} - {hw}*{round(ux,6)}", f"{r_out}*{round(s15,6)} - {hw}*{round(uy,6)}"),
        (f"{r_out}*{round(c15,6)} + {hw}*{round(ux,6)}", f"{r_out}*{round(s15,6)} + {hw}*{round(uy,6)}"),
        (f"{r_in}*{round(c15,6)} + {hw}*{round(ux,6)}", f"{r_in}*{round(s15,6)} + {hw}*{round(uy,6)}"),
    ]
    p.closed_poly(pts)
    p.end_sketch()
    p.extrude("TreadLugGroove1", "WHEEL_W", operation="cut")
    p.circular_pattern("TreadLugGroovePat", ["TreadLugGroove1"], count=12, axis="Z")

    p.sketch("WheelDriverPortSk", plane="YZ", offset="0 mm")
    p.circle("0 mm", "4 mm", "DRIVER_D")
    p.end_sketch()
    p.extrude("WheelDriverPortCut", "WHEEL_D/2 + 2 mm", operation="cut")

    p.assign_material("WheelTyre", "TPU_MatteBlack")
    p.print_face("WheelTyre", [19, 5, 16])
    p.metadata("D1-05", "Preserved Rugged 50x16 mm 12-Lug Wheel (TPU 95A Matte Carbon)")
    return p, ([-25.0, -25.0, 0.0], [25.0, 25.0, 16.0])


def make_battery_platform() -> tuple[PartScript, tuple]:
    """
    Central low-CoG flat battery mounting platform with multi-position adjustable
    retention strap slots and end space for connectors/wiring (does not lock fixed battery dimensions).
    """
    p = PartScript("battery_platform")
    p.param("PLAT_L", "74 mm", "Adaptable flat battery platform length", favorite=True)
    p.param("PLAT_W", "43 mm", "Adaptable flat battery platform width", favorite=True)
    p.param("FLOOR_T", "2.6 mm", "Flat battery bed thickness")
    p.param("GUIDE_H", "5.5 mm", "Low-profile anti-shift side curb height")
    p.param("BOLT_X", "26 mm", "Hull floor M3 bolt X offset")
    p.param("BOLT_Y", "15 mm", "Hull floor M3 bolt Y offset")
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.material("PETG_DarkGrey", 1.27, "#27272a", metallic=0.08, roughness=0.48)

    # 1. Flat platform bed (74 x 43 x 2.6 mm)
    p.sketch("BattPlatBaseSk", plane="XY")
    p.rounded_rect("-PLAT_L/2", "-PLAT_W/2", "PLAT_L/2", "PLAT_W/2", "2.5 mm")
    p.end_sketch()
    p.extrude("BattPlatBaseExt", "FLOOR_T", body_name="BatteryPlatform")

    # 2. Segmented low-profile side curbs (open ends for battery connectors & multi-width strap pass-throughs)
    p.sketch("BattPlatCurbsSk", plane="XY", offset="FLOOR_T")
    for sy in ("-1", "1"):
        p.rect("-30 mm", f"({sy})*(PLAT_W/2 - 2 mm)", "-6 mm", f"({sy})*(PLAT_W/2)")
        p.rect("6 mm", f"({sy})*(PLAT_W/2 - 2 mm)", "30 mm", f"({sy})*(PLAT_W/2)")
    p.end_sketch()
    p.extrude("BattPlatCurbsExt", "GUIDE_H - FLOOR_T", operation="join")

    # 3. 3 Pairs of Multi-Width Adjustable Velcro Strap Slots (Y = +-12 mm and +-18.5 mm at X = -18, 0, +18 mm)
    #    + 4x Counterbored M3 floor mounting holes so screw heads sit 100% flush below flat battery bed!
    p.sketch("BattPlatHolesSlotsSk", plane="XY", offset="GUIDE_H")
    for sx in (-18, 0, 18):
        for sy in (-18.5, -11.5, 11.5, 18.5):
            p.center_rect(f"{sx} mm", f"{sy} mm", "11 mm", "2.6 mm")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*BOLT_X", f"({sy})*BOLT_Y", "M3_D")
    p.end_sketch()
    p.extrude("BattPlatHolesSlotsCut", "GUIDE_H + 1 mm", operation="cut", direction="negative")

    # Recessed M3 head pockets on top of floor + under-bed strap tunnels (Z = 0..1.2 mm) so straps wrap freely!
    p.sketch("BattPlatHeadRecessSk", plane="XY", offset="FLOOR_T - 1.3 mm")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*BOLT_X", f"({sy})*BOLT_Y", "6.2 mm")
    p.end_sketch()
    p.extrude("BattPlatHeadRecessCut", "2 mm", operation="cut")

    p.sketch("BattUnderStrapTunnelsSk", plane="XY")
    for sx in (-18, 0, 18):
        p.center_rect(f"{sx} mm", "0 mm", "11.6 mm", "39 mm")
    p.end_sketch()
    p.extrude("BattUnderStrapTunnelsCut", "1.2 mm", operation="cut")

    p.assign_material("BatteryPlatform", "PETG_DarkGrey")
    p.print_face("BatteryPlatform", [26, 0, 0])
    p.metadata("D1-06", "Central Low-CoG Flat Adaptable Battery Platform with Multi-Position Strap Slots")
    return p, ([-37.0, -21.5, 0.0], [37.0, 21.5, 5.5])


def make_battery_pack_ref() -> tuple[PartScript, tuple]:
    p = PartScript("battery_pack_ref")
    p.param("BATT_PH_L", "66 mm", "Adaptable placeholder flat battery length", favorite=True)
    p.param("BATT_PH_W", "36 mm", "Adaptable placeholder flat battery width", favorite=True)
    p.param("BATT_PH_H", "18 mm", "Adaptable placeholder flat battery thickness", favorite=True)
    p.material("Battery_Placeholder", 1.85, "#334155", metallic=0.18, roughness=0.40)

    p.sketch("BattRefSk", plane="XY")
    p.rounded_rect("-BATT_PH_L/2", "-BATT_PH_W/2", "BATT_PH_L/2", "BATT_PH_W/2", "2.5 mm")
    p.end_sketch()
    p.extrude("BattRefExt", "BATT_PH_H", body_name="BatteryPackRef")

    p.assign_material("BatteryPackRef", "Battery_Placeholder")
    p.metadata("D1-07", "Adaptable Flat Battery Pack Envelope (Reference Placeholder — Do Not Print)")
    return p, ([-33.0, -18.0, 0.0], [33.0, 18.0, 18.0])


def make_fit_calibration_coupon() -> tuple[PartScript, tuple]:
    p = PartScript("fit_calibration_coupon")
    p.param("COUPON_L", "68 mm", "Calibration coupon length")
    p.param("COUPON_W", "22 mm", "Calibration coupon width")
    p.param("COUPON_T", "6 mm", "Calibration coupon thickness")
    p.material("PETG_Gunmetal", 1.27, "#374151", metallic=0.10, roughness=0.45)

    p.sketch("CouponSk", plane="XY")
    p.rounded_rect("-COUPON_L/2", "-COUPON_W/2", "COUPON_L/2", "COUPON_W/2", "2.5 mm")
    # Top row: M3 clearance (3.4), M4 clearance (4.4), N20 3mm D-shaft (3.24)
    p.circle("-20 mm", "5 mm", "3.4 mm")
    p.circle("-4 mm", "5 mm", "4.4 mm")
    p.circle("20 mm", "0 mm", "3.24 mm")
    # Bottom row: M3 heat-set insert (4.2) & M4 heat-set insert (5.6)
    p.circle("-20 mm", "-5 mm", "4.2 mm")
    p.circle("-4 mm", "-5 mm", "5.6 mm")
    p.end_sketch()
    p.extrude("CouponExt", "COUPON_T", body_name="FitCalibrationCoupon")

    p.sketch("CouponDFlatSk", plane="XY")
    p.rect("21.14 mm", "-1.3 mm", "22.5 mm", "1.3 mm")
    p.end_sketch()
    p.extrude("CouponDFlatJoin", "COUPON_T", operation="join")

    p.assign_material("FitCalibrationCoupon", "PETG_Gunmetal")
    p.print_face("FitCalibrationCoupon", [0, 0, 0])
    p.metadata("D1-18", "Anycubic Kobra X Fit Coupon (M3/M4 Clearance, M3/M4 Heat-Set Inserts & 3mm D-Shaft)")
    return p, ([-34.0, -11.0, 0.0], [34.0, 11.0, 6.0])


if __name__ == "__main__":
    with SolidCraftMCPSession() as mcp:
        for fn, pr in [
            (make_enclosed_lower_hull, True),
            (make_n20_motor_bracket, True),
            (make_n20_motor_ref, False),
            (make_wheel_hub, True),
            (make_wheel_tyre, True),
            (make_battery_platform, True),
            (make_battery_pack_ref, False),
            (make_fit_calibration_coupon, True),
        ]:
            part, bbox = fn()
            rep = mcp.build_and_verify_part(part, OUT_ROOT, bbox, printable=pr)
            print(f"[D1 Stage 1 OK] {rep['part']}: extents={rep['extents_mm']} sketches={rep['sketch_count']}(dof=0)")
