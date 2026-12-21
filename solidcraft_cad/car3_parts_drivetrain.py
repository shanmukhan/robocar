#!/usr/bin/env python3
"""
Step 2 — Lower Chassis, Configurable Reinforced N20 Motor Brackets, N20 Reference Solid,
Positive-Lock D-Bore Wheel Hubs, and All-Terrain Wheels for the Semi-Open Modular 4WD Rover.
"""
import math
from car3_common import OUT_ROOT, PartScript, SolidCraftMCPSession


def make_lower_chassis() -> tuple[PartScript, tuple]:
    p = PartScript("lower_chassis")
    p.param("CHASSIS_L", "150 mm", "Preserved lower chassis length (140..180 mm)", favorite=True)
    p.param("CHASSIS_W", "105 mm", "Preserved lower chassis width (98..130 mm)", favorite=True)
    p.param("CHASSIS_T", "4 mm", "Lower chassis structural plate thickness (3.5..6 mm)", favorite=True)
    p.param("WHEELBASE", "104 mm", "Front-to-rear axle wheelbase (90..130 mm)", favorite=True)
    p.param("CORNER_R", "6 mm", "Rounded protective outer corner radius (4..10 mm)")
    p.param("M3_D", "3.4 mm", "M3 clearance bore diameter")
    p.param("M3_CB_D", "6.4 mm", "Underside flush M3 head/insert recess diameter")
    p.param("M3_CB_H", "1.6 mm", "Underside flush M3 recess depth")
    p.param("MOTOR_BOLT_DX", "11.2 mm", "Motor bracket M3 bolt half-pitch along X")
    p.param("MOTOR_BOLT_Y", "39.5 mm", "Motor bracket M3 bolt Y offset from centerline")
    p.param("STAND_X", "32.5 mm", "Main inter-deck standoff X offset")
    p.param("STAND_Y", "43.5 mm", "Main inter-deck standoff Y offset")
    p.param("RAIL_GUIDE_Y0", "20.3 mm", "Battery drawer guide rail inner Y face")
    p.param("RAIL_GUIDE_W", "1.8 mm", "Battery drawer guide rail width")
    p.param("RAIL_GUIDE_H", "2.5 mm", "Battery drawer guide rail height")
    p.material("PETG_Slate", 1.27, "#1e293b", metallic=0.10, roughness=0.38)

    # 1. Main chassis plate with central cooling vents, Velcro battery strap slots & wire tie slots
    p.sketch("LowerChassisProfileSk", plane="XY")
    p.rounded_rect("-CHASSIS_L/2", "-CHASSIS_W/2", "CHASSIS_L/2", "CHASSIS_W/2", "CORNER_R")
    # Two central under-battery ventilation cutouts (14 x 16 mm)
    for vx in (-16, 16):
        p.center_rect(f"{vx} mm", "0 mm", "14 mm", "16 mm")
    # Four battery Velcro strap pass-through slots (10 x 4.2 mm) inside battery corridor
    for sx in (-16, 16):
        for sy in (-14, 14):
            p.center_rect(f"{sx} mm", f"{sy} mm", "10 mm", "4.2 mm")
    # Eight motor-lead cable-tie anchor slots inboard of each motor wire exit
    for mx in ("-WHEELBASE/2 + 7 mm", "-WHEELBASE/2 - 7 mm", "WHEELBASE/2 - 7 mm", "WHEELBASE/2 + 7 mm"):
        for sy in ("-1", "1"):
            p.center_rect(mx, f"({sy})*23.1 mm", "4.5 mm", "1.6 mm")
    p.end_sketch()
    p.extrude("LowerChassisPlateExt", "CHASSIS_T", body_name="LowerChassis")

    # 2. Integral top longitudinal guide rails for slide-out removable battery tray
    p.sketch("BatteryGuideRailsSk", plane="XY", offset="CHASSIS_T")
    for sy in ("-1", "1"):
        p.rect("-36 mm", f"({sy})*RAIL_GUIDE_Y0", "58 mm", f"({sy})*(RAIL_GUIDE_Y0 + RAIL_GUIDE_W)")
    # Front central battery tray stop bar (X = -38.5..-36.3, Y = -14..+14)
    p.rect("-38.5 mm", "-14 mm", "-36.3 mm", "14 mm")
    p.end_sketch()
    p.extrude("BatteryGuideRailsExt", "RAIL_GUIDE_H", operation="join")

    # 3. All M3 through-holes (motors, standoffs, BMS/power bay, side rails, bumpers, front & opt rear ultrasonic, battery latch)
    hole_coords = []
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            # 8x Motor bracket holes
            for dx in ("-MOTOR_BOLT_DX", "MOTOR_BOLT_DX"):
                hole_coords.append((f"({sx})*(WHEELBASE/2) + ({dx})", f"({sy})*MOTOR_BOLT_Y"))
            # 4x Main deck standoffs
            hole_coords.append((f"({sx})*STAND_X", f"({sy})*STAND_Y"))
            # 4x Protective side rail holes
            hole_coords.append((f"({sx})*15 mm", f"({sy})*47.8 mm"))
            # 4x BMS (right +Y) & lower power-distribution clamp (left -Y) holes
            hole_coords.append((f"({sx})*21 mm", f"({sy})*33.5 mm"))
            # 4x Front & Rear bumper holes
            hole_coords.append((f"({sx})*71 mm", f"({sy})*34 mm"))
            # 4x Front & Optional Rear ultrasonic bracket holes
            hole_coords.append((f"({sx})*69 mm", f"({sy})*17.5 mm"))
    # 2x Rear removable battery tray captive latch holes
    for sy in (-12, 12):
        hole_coords.append(("64 mm", f"{sy} mm"))

    p.sketch("LowerChassisHolesSk", plane="XY", offset="CHASSIS_T")
    for hx, hy in hole_coords:
        p.circle(hx, hy, "M3_D")
    p.end_sketch()
    p.extrude("LowerChassisHolesCut", "CHASSIS_T + 1 mm", operation="cut", direction="negative")

    # 4. Underside flush M3 recesses (Z = 0..1.6 mm) so screw heads / heat-set inserts never protrude below Z=0
    p.sketch("LowerChassisUnderRecessSk", plane="XY")
    for hx, hy in hole_coords:
        p.circle(hx, hy, "M3_CB_D")
    p.end_sketch()
    p.extrude("LowerChassisUnderRecessCut", "M3_CB_H", operation="cut")

    p.assign_material("LowerChassis", "PETG_Slate")
    p.print_face("LowerChassis", [0, 0, 0])
    p.metadata("R3-01", "Semi-Open Modular 4WD Lower Chassis Plate (150x105x4 mm + Battery Drawer Guides)")
    return p, ([-75.0, -52.5, 0.0], [75.0, 52.5, 6.5])


def make_n20_motor_bracket() -> tuple[PartScript, tuple]:
    p = PartScript("n20_motor_bracket")
    p.param("N20_GBOX_L", "9 mm", "Configurable N20 gearbox length (6..13 mm)", favorite=True)
    p.param("N20_GBOX_W", "12 mm", "Configurable N20 gearbox width (11.8..12.6 mm)", favorite=True)
    p.param("N20_GBOX_H", "10 mm", "Configurable N20 gearbox height (10..12 mm)", favorite=True)
    p.param("N20_CAN_L", "16 mm", "Configurable N20 motor can length (14..26 mm)", favorite=True)
    p.param("N20_CAN_W", "12 mm", "Configurable N20 motor can width", favorite=True)
    p.param("N20_CAN_H", "10 mm", "Configurable N20 motor can height", favorite=True)
    p.param("SIDE_CLR", "0.25 mm", "Per-side lateral FDM fit clearance")
    p.param("AXIAL_CLR", "0.4 mm", "Axial motor length fit clearance")
    p.param("FRONT_FACE_Y", "1 mm", "Outboard front datum faceplate Y")
    p.param("FRONT_WALL", "1.8 mm", "Front gearbox register wall thickness")
    p.param("REAR_WALL", "2 mm", "Rear motor stop & wire-hood wall thickness")
    p.param("SIDE_WALL", "3 mm", "Reinforced saddle sidewall thickness")
    p.param("FLANGE_W", "29 mm", "Base mounting flange width along X", favorite=True)
    p.param("FLANGE_T", "3.2 mm", "Base mounting flange thickness")
    p.param("AXIS_Z", "9 mm", "Motor shaft centerline Z above chassis top", favorite=True)
    p.param("WALL_TOP_Z", "15.5 mm", "Sidewall top height (encloses motor top + strap retention)")
    p.param("BOLT_X", "11.2 mm", "Top-accessible M3 mounting screw X offset")
    p.param("BOLT_Y", "-13 mm", "Top-accessible M3 mounting screw Y coordinate")
    p.param("M3_D", "3.4 mm", "M3 mounting screw clearance diameter")
    p.material("PETG_Amber", 1.27, "#d97706", metallic=0.10, roughness=0.35)

    total_back = "-(FRONT_WALL - FRONT_FACE_Y + N20_GBOX_L + N20_CAN_L + AXIAL_CLR + REAR_WALL)"
    # With defaults: -(1.8 - 1.0 + 9 + 16 + 0.4 + 2.0) = -28.2 mm
    housing_hw = "(N20_GBOX_W/2 + SIDE_CLR + SIDE_WALL)"  # 6 + 0.25 + 3.0 = 9.25 mm

    # 1. Base mounting flange
    p.sketch("BracketFlangeSk", plane="XY")
    p.rounded_rect("-FLANGE_W/2", total_back, "FLANGE_W/2", "FRONT_FACE_Y", "2 mm")
    p.end_sketch()
    p.extrude("BracketFlangeExt", "FLANGE_T", body_name="N20MotorBracket")

    # 2. Reinforced full-height motor housing block
    p.sketch("BracketHousingSk", plane="XY")
    p.rect(f"-{housing_hw}", total_back, housing_hw, "FRONT_FACE_Y")
    p.end_sketch()
    p.extrude("BracketHousingExt", "WALL_TOP_Z", operation="join")

    # 3. Dual lateral stiffening gussets on XZ plane (sketch x = +X, sketch y = -Z, normal = +Y)
    # Placed at Y = -5.5..-2.5 mm (clear of M3 bolt heads at Y = -13 mm!)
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

    # 4. Gearbox & Can internal pocket cut (bottom at AXIS_Z - max(GBOX_H, CAN_H)/2 - 0.2 mm)
    # Front register seat is at Y = FRONT_FACE_Y - FRONT_WALL = -0.8 mm
    cav_back = "-(FRONT_WALL - FRONT_FACE_Y + N20_GBOX_L + N20_CAN_L + AXIAL_CLR)"
    p.sketch("MotorCavitySk", plane="XY", offset="AXIS_Z - N20_GBOX_H/2 - 0.2 mm")
    p.rect("-(N20_GBOX_W/2 + SIDE_CLR)", cav_back, "N20_GBOX_W/2 + SIDE_CLR", "FRONT_FACE_Y - FRONT_WALL")
    p.end_sketch()
    p.extrude("MotorCavityCut", "WALL_TOP_Z", operation="cut")

    # 5. Top retention lips: narrow the top opening above Z = 14.3 mm slightly? No — open top (width = 12.5 mm)
    # allows vertical drop-in of any 10..12 mm tall gearbox! Plus front U-slot for Ø4 mm bearing boss & Ø3 mm shaft:
    p.sketch("FrontShaftSlotSk", plane="XY", offset="AXIS_Z - 2.8 mm")
    p.rect("-2.8 mm", "FRONT_FACE_Y - FRONT_WALL - 0.5 mm", "2.8 mm", "FRONT_FACE_Y + 0.5 mm")
    p.end_sketch()
    p.extrude("FrontShaftSlotCut", "WALL_TOP_Z", operation="cut")

    # 6. Rear protected solder-tab & motor-wire exit window (7.0 mm wide, Z = 5.0..15.5 mm)
    p.sketch("RearWireSlotSk", plane="XY", offset="AXIS_Z - 4 mm")
    p.rect("-3.5 mm", f"{total_back} - 0.5 mm", "3.5 mm", f"{cav_back} + 0.5 mm")
    p.end_sketch()
    p.extrude("RearWireSlotCut", "WALL_TOP_Z", operation="cut")

    # 7. Dual transverse zip-tie / clamp-strap tunnels under the motor (YZ plane: x = +Y, y = +Z)
    p.sketch("StrapTunnelsSk", plane="YZ", offset="-FLANGE_W/2 - 1 mm")
    p.rect("-8 mm", "1.2 mm", "-4.8 mm", "3.0 mm")
    p.rect("-22 mm", "1.2 mm", "-18.8 mm", "3.0 mm")
    p.end_sketch()
    p.extrude("StrapTunnelsCut", "FLANGE_W + 2 mm", operation="cut")

    # 8. Top-accessible vertical M3 mounting holes (100% clear vertical hex-driver access!)
    p.sketch("BracketBoltSk", plane="XY", offset="FLANGE_T")
    for sx in ("-1", "1"):
        p.circle(f"({sx})*BOLT_X", "BOLT_Y", "M3_D")
    p.end_sketch()
    p.extrude("BracketBoltCut", "FLANGE_T + 1 mm", operation="cut", direction="negative")

    p.assign_material("N20MotorBracket", "PETG_Amber")
    p.print_face("N20MotorBracket", [0, -13, 0])
    p.metadata("R3-02", "Configurable Reinforced N20 Motor Bracket with Front Datum Stop & Wire Guard")
    return p, ([-14.5, -28.2, 0.0], [14.5, 1.0, 15.5])


def make_n20_motor_ref() -> tuple[PartScript, tuple]:
    p = PartScript("n20_motor_ref")
    p.param("N20_GBOX_L", "9 mm", "N20 gearbox length", favorite=True)
    p.param("N20_GBOX_W", "12 mm", "N20 gearbox width")
    p.param("N20_GBOX_H", "10 mm", "N20 gearbox height")
    p.param("N20_CAN_L", "16 mm", "N20 motor can length", favorite=True)
    p.param("SHAFT_D", "3 mm", "N20 output shaft diameter")
    p.param("SHAFT_L", "8.5 mm", "N20 output shaft projection past pilot boss")
    p.param("AXIS_Z", "9 mm", "Shaft axis Z in bracket frame")

    # Gearbox + Can seated 0.2 mm behind bracket front wall (-0.8 mm -> front face at -1.0 mm)
    p.sketch("MotorBodySk", plane="XY", offset="AXIS_Z - N20_GBOX_H/2")
    p.rect("-N20_GBOX_W/2", "-1 mm - N20_GBOX_L - N20_CAN_L", "N20_GBOX_W/2", "-1 mm")
    p.end_sketch()
    p.extrude("MotorBodyExt", "N20_GBOX_H", body_name="N20MotorRef")

    # Front bearing pilot boss (Ø4.0 mm, Y = -1.0..0.0)
    p.sketch("PilotBossSk", plane="XZ", offset="-1 mm")
    p.circle("0 mm", "-AXIS_Z", "4 mm")
    p.end_sketch()
    p.extrude("PilotBossExt", "1 mm", operation="join")

    # Ø3.0 mm output shaft (Y = 0.0..+8.5 mm)
    p.sketch("ShaftCylSk", plane="XZ", offset="0 mm")
    p.circle("0 mm", "-AXIS_Z", "SHAFT_D")
    p.end_sketch()
    p.extrude("ShaftCylExt", "SHAFT_L", operation="join")

    # True 2.5 mm D-flat on +X side (X > 1.0 mm cut away along shaft Y = 0.5..8.5 mm)
    p.sketch("ShaftDFlatSk", plane="XY", offset="AXIS_Z - 2 mm")
    p.rect("1.0 mm", "0.5 mm", "2.0 mm", "SHAFT_L + 0.5 mm")
    p.end_sketch()
    p.extrude("ShaftDFlatCut", "4 mm", operation="cut")

    p.assign_material("N20MotorRef", "Steel")
    p.appearance("N20MotorRef", "#94a3b8", metallic=0.82, roughness=0.26)
    p.metadata("R3-03", "12V N20 Geared DC Motor Envelope with 3mm D-Shaft (Reference Only — Do Not Print)")
    return p, ([-6.0, -26.0, 4.0], [6.0, 8.5, 14.0])


def make_wheel_hub() -> tuple[PartScript, tuple]:
    p = PartScript("wheel_hub")
    p.param("FLANGE_D", "30 mm", "Hub flange outer diameter", favorite=True)
    p.param("FLANGE_H", "8.5 mm", "Hub flange axial thickness")
    p.param("BOSS_D", "15 mm", "Wheel locating boss outer diameter")
    p.param("HUB_H", "10.5 mm", "Overall hub axial height")
    p.param("SHAFT_BORE_D", "3.24 mm", "D-shaft round bore clearance diameter", favorite=True)
    p.param("D_FLAT_X", "1.14 mm", "D-bore flat X coordinate (0.14 mm clear of 1.00 mm motor flat)", favorite=True)
    p.param("BOLT_R", "9.5 mm", "3x M3 axial wheel bolt circle radius")
    p.param("M3_D", "3.4 mm", "M3 bolt clearance diameter")
    p.param("NUT_AF", "5.7 mm", "M3 captured hex nut across-flats")
    p.param("NUT_H", "2.6 mm", "M3 captured hex nut pocket depth")
    p.material("PETG_Amber", 1.27, "#d97706", metallic=0.12, roughness=0.34)

    # 1. Solid flange + boss
    p.sketch("HubFlangeSk", plane="XY")
    p.circle("0 mm", "0 mm", "FLANGE_D")
    p.end_sketch()
    p.extrude("HubFlangeExt", "FLANGE_H", body_name="WheelHub")

    p.sketch("HubBossSk", plane="XY")
    p.circle("0 mm", "0 mm", "BOSS_D")
    p.end_sketch()
    p.extrude("HubBossExt", "HUB_H", operation="join")

    # 2. Through round bore + joined analytical D-flat key segment
    p.sketch("HubRoundBoreSk", plane="XY", offset="HUB_H")
    p.circle("0 mm", "0 mm", "SHAFT_BORE_D")
    p.end_sketch()
    p.extrude("HubRoundBoreCut", "HUB_H + 1 mm", operation="cut", direction="negative")

    p.sketch("HubDFlatKeySk", plane="XY")
    p.rect("D_FLAT_X", "-1.3 mm", "2.5 mm", "1.3 mm")
    p.end_sketch()
    p.extrude("HubDFlatKeyJoin", "HUB_H", operation="join")

    # 3. 3x Axial M3 bolt holes & inboard hex-nut traps at 90, 210, 330 deg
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

    # 4. Radial M3 grub-screw bore along +X (0 deg, directly onto D-flat!) at Z = 4.0 mm
    p.sketch("RadialGrubBoreSk", plane="YZ", offset="0 mm")
    p.circle("0 mm", "4 mm", "M3_D")
    p.end_sketch()
    p.extrude("RadialGrubBoreCut", "FLANGE_D/2 + 1 mm", operation="cut")

    # Top-loaded captured M3 nut slot at X = 6.5..9.1 mm, centered on Y = 0, Z = 4.0 mm up through Z = 8.5 mm flange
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

    p.assign_material("WheelHub", "PETG_Amber")
    p.print_face("WheelHub", [11, 0, 0])
    p.metadata("R3-04", "Positive-Lock N20 3mm D-Bore Wheel Hub with 0-deg Radial M3 Grub Lock")
    return p, ([-15.0, -15.0, 0.0], [15.0, 15.0, 10.5])


def make_wheel_tyre() -> tuple[PartScript, tuple]:
    p = PartScript("wheel_tyre")
    p.param("WHEEL_D", "50 mm", "Configurable wheel outer diameter (45..60 mm)", favorite=True)
    p.param("WHEEL_W", "16 mm", "Configurable wheel axial width (14..22 mm)", favorite=True)
    p.param("POCKET_CLR", "0.4 mm", "Diametral hub mating pocket clearance")
    p.param("FLANGE_D", "30 mm", "Mating hub flange diameter")
    p.param("FLANGE_H", "8.7 mm", "Mating hub flange pocket depth")
    p.param("BOSS_D", "15 mm", "Mating hub boss diameter")
    p.param("BOSS_H", "10.8 mm", "Mating hub boss pocket depth")
    p.param("BOLT_R", "9.5 mm", "3x M3 axial bolt circle radius")
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.param("DRIVER_D", "4.5 mm", "Radial hex-driver access port diameter")
    p.material("TPU_Tyre", 1.22, "#0f172a", metallic=0.05, roughness=0.80)

    # 1. Main wheel cylinder with central shaft clearance bore
    p.sketch("WheelMainSk", plane="XY")
    p.circle("0 mm", "0 mm", "WHEEL_D")
    p.circle("0 mm", "0 mm", "4 mm")
    p.end_sketch()
    p.extrude("WheelMainExt", "WHEEL_W", body_name="WheelTyre")

    # 2. Stepped inboard hub mating pocket
    p.sketch("WheelFlangePocketSk", plane="XY")
    p.circle("0 mm", "0 mm", "FLANGE_D + POCKET_CLR")
    p.end_sketch()
    p.extrude("WheelFlangePocketCut", "FLANGE_H", operation="cut")

    p.sketch("WheelBossPocketSk", plane="XY")
    p.circle("0 mm", "0 mm", "BOSS_D + POCKET_CLR")
    p.end_sketch()
    p.extrude("WheelBossPocketCut", "BOSS_H", operation="cut")

    # 3. 3x Axial M3 bolt holes + outboard socket-head counterbores at 90, 210, 330 deg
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

    # 4. 6x Mud-clearing / weight-relief rim ports (Ø4.0 mm on R = 19.0 mm)
    p.sketch("RimPortSk", plane="XY", offset="WHEEL_W")
    p.circle("0 mm", "19 mm", "4 mm")
    p.end_sketch()
    p.extrude("RimPort1", "WHEEL_W + 1 mm", operation="cut", direction="negative")
    p.circular_pattern("RimPortPat", ["RimPort1"], count=6, axis="Z")

    # 5. 12x All-terrain tread grooves rotated 15 deg so 0/90/180/270 keep exact Ø50.000 mm contact
    c15, s15 = math.cos(math.radians(15)), math.sin(math.radians(15))
    ux, uy = -s15, c15
    # Groove extends from R_inner = WHEEL_D/2 - 2.2 mm outwards by 3.5 mm
    # Use parametric or anchored expressions around 15-deg unit vectors!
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

    # 6. Radial Allen-driver access window along +X (0 deg) at Z = 4.0 mm
    p.sketch("WheelDriverPortSk", plane="YZ", offset="0 mm")
    p.circle("0 mm", "4 mm", "DRIVER_D")
    p.end_sketch()
    p.extrude("WheelDriverPortCut", "WHEEL_D/2 + 2 mm", operation="cut")

    p.assign_material("WheelTyre", "TPU_Tyre")
    p.print_face("WheelTyre", [19, 5, 16])
    p.metadata("R3-05", "All-Terrain 50x16 mm 12-Lug Wheel with Mud-Clearing Ports & Hub Recess")
    return p, ([-25.0, -25.0, 0.0], [25.0, 25.0, 16.0])


if __name__ == "__main__":
    with SolidCraftMCPSession() as mcp:
        for fn, pr in [
            (make_lower_chassis, True),
            (make_n20_motor_bracket, True),
            (make_n20_motor_ref, False),
            (make_wheel_hub, True),
            (make_wheel_tyre, True),
        ]:
            part, bbox = fn()
            rep = mcp.build_and_verify_part(part, OUT_ROOT, bbox, printable=pr)
            print(f"[Stage 1 OK] {rep['part']}: extents={rep['extents_mm']} sketches={rep['sketch_count']}(dof=0) print_face={rep['print_face']}")
