#!/usr/bin/env python3
"""
Step 5 — Adjustable-Tilt Camera Assembly (Vibration-Isolated Base + Hinge Cradle),
Ultrasonic Sensor Bracket (26 mm pitch, Front + Optional Rear compatible),
Modular Future 360-deg LiDAR Expansion Platform, Front & Rear Bumpers, and Protective Side Rails.
"""
from car3_common import OUT_ROOT, PartScript, SolidCraftMCPSession


def make_camera_tilt_base() -> tuple[PartScript, tuple]:
    p = PartScript("camera_tilt_base")
    p.param("BASE_W", "48 mm", "Camera clevis base width", favorite=True)
    p.param("BASE_T", "3.2 mm", "Camera base flange thickness")
    p.param("HINGE_X", "-9 mm", "Tilt hinge axis X offset in base frame")
    p.param("HINGE_Z", "12 mm", "Tilt hinge axis Z height above deck", favorite=True)
    p.param("EAR_H", "16.5 mm", "Clevis ear top height")
    p.param("GROMMET_D", "7 mm", "Vibration-damping O-ring grommet pocket diameter")
    p.param("M3_D", "3.4 mm", "M3 mounting & hinge screw clearance bore")
    p.material("PETG_Orange", 1.27, "#ea580c", metallic=0.08, roughness=0.36)

    # 1. U-shaped baseplate (X = -12.5..+10.0, Y = -24..+24) with central tilt/cable clearance bay
    p.sketch("CamClevisBaseSk", plane="XY")
    p.rounded_rect("-12.5 mm", "-BASE_W/2", "10 mm", "BASE_W/2", "2.5 mm")
    for hx, hy in ((-7, -20.5), (-7, 20.5), (6, -15), (6, 15)):
        p.circle(f"{hx} mm", f"{hy} mm", "M3_D")
    p.end_sketch()
    p.extrude("CamClevisBaseExt", "BASE_T", body_name="CameraTiltBase")

    # Cut open forward U-notch (X = -13.5..-5, Y = -17.5..+17.5) for unrestricted camera downward tilt & ribbon cable
    p.sketch("CamBaseNotchSk", plane="XY")
    p.rect("-13.5 mm", "-17.5 mm", "-5 mm", "17.5 mm")
    p.end_sketch()
    p.extrude("CamBaseNotchCut", "BASE_T + 1 mm", operation="cut")

    # Cut 4x elastomeric vibration-isolation grommet seats on top of mounting holes (depth 1.2 mm)
    p.sketch("CamGrommetSeatSk", plane="XY", offset="BASE_T - 1.2 mm")
    for hx, hy in ((-7, -20.5), (-7, 20.5), (6, -15), (6, 15)):
        p.circle(f"{hx} mm", f"{hy} mm", "GROMMET_D")
    p.end_sketch()
    p.extrude("CamGrommetSeatCut", "2 mm", operation="cut")

    # 2. Twin Hinge Clevis Ears (|Y| = 18.0..22.5 mm, X = -12.5..-5.0 mm, Z = 3.2..16.5 mm)
    p.sketch("CamClevisEarsSk", plane="XY", offset="BASE_T")
    for sy in ("-1", "1"):
        p.rounded_rect("-12.5 mm", f"({sy})*18 mm", "-5 mm", f"({sy})*22.5 mm", "1.2 mm")
    p.end_sketch()
    p.extrude("CamClevisEarsExt", "EAR_H - BASE_T", operation="join")

    # 3. Coaxial M3 Hinge Clamping Bore along Y on XZ plane (sketch x = +X, sketch y = -Z, normal = +Y)
    p.sketch("CamHingeBoreSk", plane="XZ", offset="-25 mm")
    p.circle("HINGE_X", "-HINGE_Z", "M3_D")
    p.end_sketch()
    p.extrude("CamHingeBoreCut", "50 mm", operation="cut")

    p.assign_material("CameraTiltBase", "PETG_Orange")
    p.print_face("CameraTiltBase", [4, 0, 0])
    p.metadata("R3-14", "Independent Vibration-Isolated Camera Tilt Clevis Base")
    return p, ([-12.5, -24.0, 0.0], [10.0, 24.0, 16.5])


def make_camera_tilt_cradle() -> tuple[PartScript, tuple]:
    p = PartScript("camera_tilt_cradle")
    p.param("CRADLE_W", "42 mm", "Universal camera carrier width (supports Pi Cam & ESP32-S3-CAM)", favorite=True)
    p.param("CRADLE_H", "28 mm", "Universal camera carrier height", favorite=True)
    p.param("PICAM_W", "21 mm", "Raspberry Pi Camera v2/v3 M2 horizontal hole spacing")
    p.param("PICAM_H", "12.5 mm", "Raspberry Pi Camera v2/v3 M2 vertical hole spacing")
    p.param("LENS_W", "18 mm", "Optical lens window width", favorite=True)
    p.param("LENS_H", "14 mm", "Optical lens window height", favorite=True)
    p.param("M3_INSERT_D", "4.0 mm", "M3 brass heat-set insert bore in hinge trunnions")
    p.param("M2_D", "2.2 mm", "M2 camera PCB mounting hole diameter")
    p.material("PETG_Orange", 1.27, "#f97316", metallic=0.08, roughness=0.36)

    # Local origin (0, 0, 0) is the hinge axis!
    # 1. Front Camera Carrier Plate (X = -15..-11.5, Y = -21..+21, Z = -14..+14) for full [-25, +35] deg tilt clearance
    p.sketch("CamPlateSk", plane="YZ", offset="-15 mm")
    p.rounded_rect("-CRADLE_W/2", "-CRADLE_H/2", "CRADLE_W/2", "CRADLE_H/2", "2.5 mm")
    p.end_sketch()
    p.extrude("CamPlateExt", "3.5 mm", body_name="CameraTiltCradle")

    # 2. Forward Protective Lens Hood Bezel (X = -17..-15, Y = -13..+13, Z = -10..+10)
    p.sketch("CamBezelSk", plane="YZ", offset="-17 mm")
    p.rounded_rect("-13 mm", "-10 mm", "13 mm", "10 mm", "2 mm")
    p.end_sketch()
    p.extrude("CamBezelExt", "2 mm", operation="join")

    # 3. Twin Hinge Trunnion Arms on XZ plane (sketch x = +X, sketch y = -Z, normal = +Y)
    # Left arm: Y = -17.5..-13.5 (offset -17.5, extrude 4 mm); Right arm: Y = +13.5..+17.5 (offset 13.5, extrude 4 mm)
    for y0, idx in (("-17.5 mm", 1), ("13.5 mm", 2)):
        p.sketch(f"CamTrunnionArmSk{idx}", plane="XZ", offset=y0)
        p.rect("-12 mm", "-4.2 mm", "0 mm", "4.2 mm")
        p.end_sketch()
        p.extrude(f"CamTrunnionArmExt{idx}", "4 mm", operation="join")

        p.sketch(f"CamTrunnionCylSk{idx}", plane="XZ", offset=y0)
        p.circle("0 mm", "0 mm", "8.4 mm")
        p.end_sketch()
        p.extrude(f"CamTrunnionCylExt{idx}", "4 mm", operation="join")

    # 4. Coaxial Hinge Heat-Set Insert / Clamping Bolt Bore along Y at (X=0, Z=0)
    p.sketch("CamTrunnionBoreSk", plane="XZ", offset="-20 mm")
    p.circle("0 mm", "0 mm", "M3_INSERT_D")
    p.end_sketch()
    p.extrude("CamTrunnionBoreCut", "40 mm", operation="cut")

    # 5. Cut Optical Lens Window, 4x Pi Cam M2 Holes, S3-CAM Retention Slots & Bottom Ribbon Notch
    p.sketch("CamFrontFeaturesSk", plane="YZ", offset="-18 mm")
    p.center_rect("0 mm", "0 mm", "LENS_W", "LENS_H")
    for sy in ("-1", "1"):
        for sz in ("-1", "1"):
            p.circle(f"({sy})*(PICAM_W/2)", f"({sz})*(PICAM_H/2)", "M2_D")
        # Flanking retention slots for ESP32-S3-CAM modules
        p.center_rect(f"({sy})*17.5 mm", "0 mm", "2.4 mm", "16 mm")
    p.end_sketch()
    p.extrude("CamFrontFeaturesCut", "8 mm", operation="cut")

    # Protected CSI ribbon / cable guide notch at bottom rear of carrier plate (X = -13.5..-11.0, Y = -9..+9, Z = -14.5..-11.2)
    p.sketch("CamRibbonNotchSk", plane="YZ", offset="-13.5 mm")
    p.rect("-9 mm", "-14.5 mm", "9 mm", "-11.2 mm")
    p.end_sketch()
    p.extrude("CamRibbonNotchCut", "3 mm", operation="cut")

    p.assign_material("CameraTiltCradle", "PETG_Orange")
    # Print flat on front bezel face X = -17 mm — zero supports!
    p.print_face("CameraTiltCradle", [-17, 0, 8.5])
    p.metadata("R3-15", "Adjustable-Tilt Universal Camera Cradle (Pi Cam v2/v3 & ESP32-S3-CAM)")
    return p, ([-17.0, -21.0, -14.0], [4.2, 21.0, 14.0])


def make_ultrasonic_bracket() -> tuple[PartScript, tuple]:
    p = PartScript("ultrasonic_bracket")
    p.param("US_PITCH", "26 mm", "Ultrasonic dual-transducer center-to-center spacing (HC-SR04 / RCWL-1601)", favorite=True)
    p.param("US_BORE_D", "16.6 mm", "Transducer aperture clearance diameter (16.0 mm can + 0.6 mm)", favorite=True)
    p.param("FACE_W", "54 mm", "Sensor bracket faceplate width", favorite=True)
    p.param("FACE_H", "25 mm", "Sensor bracket overall height")
    p.param("FOOT_W", "45 mm", "Chassis mounting foot width (clears front & rear motor brackets)")
    p.param("BOLT_Y", "17.5 mm", "M3 mounting bolt Y offset (front & optional rear compatible)")
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.material("PETG_Orange", 1.27, "#ea580c", metallic=0.08, roughness=0.36)

    # 1. Base mounting foot (X = -6.0..+4.0 -> world -75.0..-65.0, flush with chassis edge, clear of bumper!)
    p.sketch("UsFootSk", plane="XY")
    p.rounded_rect("-6 mm", "-FOOT_W/2", "4 mm", "FOOT_W/2", "2 mm")
    for sy in ("-1", "1"):
        p.circle("0 mm", f"({sy})*BOLT_Y", "M3_D")
    p.end_sketch()
    p.extrude("UsFootExt", "3.5 mm", body_name="UltrasonicBracket")

    # 2. Forward vertical faceplate (X = -6.0..-2.5, Y = -27..+27, Z = 3.5..25.0 + central base web Z = 0..25)
    p.sketch("UsFaceWebSk", plane="XY")
    p.rounded_rect("-6 mm", "-FOOT_W/2", "-2.5 mm", "FOOT_W/2", "1.5 mm")
    p.end_sketch()
    p.extrude("UsFaceWebExt", "FACE_H", operation="join")

    p.sketch("UsFaceUpperSk", plane="XY", offset="3.5 mm")
    p.rounded_rect("-6 mm", "-FACE_W/2", "-2.5 mm", "FACE_W/2", "1.7 mm")
    p.end_sketch()
    p.extrude("UsFaceUpperExt", "FACE_H - 3.5 mm", operation="join")

    # 3. Center stiffening gusset on XZ plane at Y = -1.5..+1.5 mm (between the two transducers!)
    p.sketch("UsCenterGussetSk", plane="XZ", offset="-1.5 mm")
    p.closed_poly([
        ("-2.5 mm", "-3.5 mm"),
        ("3.2 mm", "-3.5 mm"),
        ("-2.5 mm", "-16 mm"),
    ])
    p.end_sketch()
    p.extrude("UsCenterGussetExt", "3 mm", operation="join")

    # 4. Dual Ø16.6 mm transducer bores at Y = +-13.0 mm, Z = 14.5 mm + flanking retention tie slots
    p.sketch("UsAperturesSk", plane="YZ", offset="-7 mm")
    for sy in ("-1", "1"):
        p.circle(f"({sy})*(US_PITCH/2)", "14.5 mm", "US_BORE_D")
        p.center_rect(f"({sy})*23.8 mm", "14.5 mm", "2.4 mm", "12 mm")
    p.end_sketch()
    p.extrude("UsAperturesCut", "6 mm", operation="cut")

    p.assign_material("UltrasonicBracket", "PETG_Orange")
    # Print flat on front faceplate X = -6.0 mm — zero overhang supports!
    p.print_face("UltrasonicBracket", [-6, 0, 14.5])
    p.metadata("R3-16", "Replaceable Ultrasonic Obstacle Sensor Bracket (26mm Pitch, Front/Rear Compatible)")
    return p, ([-6.0, -27.0, 0.0], [4.0, 27.0, 25.0])


def make_lidar_riser() -> tuple[PartScript, tuple]:
    p = PartScript("lidar_riser")
    p.param("RISER_D", "8 mm", "LiDAR riser outer diameter")
    p.param("RISER_H", "10 mm", "LiDAR platform elevation above upper cover", favorite=True)
    p.param("M3_D", "3.4 mm", "M3 through-bore")
    p.material("PETG_Amber", 1.27, "#d97706", metallic=0.18, roughness=0.36)

    p.sketch("LidarRiserSk", plane="XY")
    p.circle("0 mm", "0 mm", "RISER_D")
    p.circle("0 mm", "0 mm", "M3_D")
    p.end_sketch()
    p.extrude("LidarRiserExt", "RISER_H", body_name="LidarRiser")

    p.assign_material("LidarRiser", "PETG_Amber")
    p.print_face("LidarRiser", [2.8, 0, 0])
    p.metadata("R3-17", "10 mm Modular LiDAR Expansion Riser Spacer (Qty 4)")
    return p, ([-4.0, -4.0, 0.0], [4.0, 4.0, 10.0])


def make_lidar_expansion_plate() -> tuple[PartScript, tuple]:
    p = PartScript("lidar_expansion_plate")
    p.param("PLATE_SIZE", "86 mm", "Modular 360-deg LiDAR platform width/length", favorite=True)
    p.param("PLATE_T", "4 mm", "LiDAR platform structural thickness")
    p.param("LIDAR_SPAN", "40 mm", "4x M3 riser bolt square pitch (40x40 mm)", favorite=True)
    p.param("CABLE_PORT_D", "18 mm", "Central cable pass-through bore to electronics deck", favorite=True)
    p.param("SLOT_R_IN", "15 mm", "Universal radial slot inner radius (30 mm BCD)")
    p.param("SLOT_R_OUT", "36 mm", "Universal radial slot outer radius (72 mm BCD)", favorite=True)
    p.param("M3_D", "3.5 mm", "Universal M3 sensor slot & hole width")
    p.material("PETG_Slate", 1.27, "#1e293b", metallic=0.12, roughness=0.34)

    p.sketch("LidarPlateSk", plane="XY")
    p.rounded_rect("-PLATE_SIZE/2", "-PLATE_SIZE/2", "PLATE_SIZE/2", "PLATE_SIZE/2", "10 mm")
    # Central cable conduit bore
    p.circle("0 mm", "0 mm", "CABLE_PORT_D")
    # 4x M3 riser mounting holes (+-20, +-20) + 4x outer diagonal M3 holes (+-27, +-27 -> 76.4 mm BCD)
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*(LIDAR_SPAN/2)", f"({sy})*(LIDAR_SPAN/2)", "3.4 mm")
            p.circle(f"({sx})*27 mm", f"({sy})*27 mm", "M3_D")
            # Off-axis adapter grid (+-15, +-30) & (+-30, +-15)
            p.circle(f"({sx})*15 mm", f"({sy})*30 mm", "M3_D")
            p.circle(f"({sx})*30 mm", f"({sy})*15 mm", "M3_D")
    # 4x Cardinal universal radial mounting slots (+X, -X, +Y, -Y covering Ø30..Ø72 mm bolt circles!)
    p.rect("SLOT_R_IN", "-M3_D/2", "SLOT_R_OUT", "M3_D/2")
    p.rect("-SLOT_R_OUT", "-M3_D/2", "-SLOT_R_IN", "M3_D/2")
    p.rect("-M3_D/2", "SLOT_R_IN", "M3_D/2", "SLOT_R_OUT")
    p.rect("-M3_D/2", "-SLOT_R_OUT", "M3_D/2", "-SLOT_R_IN")
    p.end_sketch()
    p.extrude("LidarPlateExt", "PLATE_T", body_name="LidarExpansionPlate")

    p.assign_material("LidarExpansionPlate", "PETG_Slate")
    p.print_face("LidarExpansionPlate", [28, 0, 0])
    p.metadata("R3-18", "Removable Universal 360-deg LiDAR Expansion Platform (Ø30-76mm Multi-Pattern)")
    return p, ([-43.0, -43.0, 0.0], [43.0, 43.0, 4.0])


def make_front_bumper() -> tuple[PartScript, tuple]:
    p = PartScript("front_bumper")
    p.param("BUMP_W", "106 mm", "Front bumper overall width (protects chassis, clears tyres)", favorite=True)
    p.param("BUMP_D", "12 mm", "Bumper energy-absorbing depth along X", favorite=True)
    p.param("BUMP_H", "18 mm", "Outer corner bumper height", favorite=True)
    p.param("SADDLE_H", "7.5 mm", "Lowered central acoustic clear saddle height below ultrasonic cones")
    p.param("BOLT_Y", "34 mm", "Chassis mounting tab M3 bolt Y offset")
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.material("TPU_Amber", 1.21, "#eab308", metallic=0.06, roughness=0.52)

    # 1. Main impact beam (X = -12..0, Y = -53..+53, Z = 0..18)
    p.sketch("FrontBumpBeamSk", plane="XY")
    p.rounded_rect("-BUMP_D", "-BUMP_W/2", "0 mm", "BUMP_W/2", "4 mm")
    p.end_sketch()
    p.extrude("FrontBumpBeamExt", "BUMP_H", body_name="FrontBumper")

    # 2. Central ultrasonic acoustic clear saddle cut (Y = -27.5..+27.5, Z = 7.5..19)
    p.sketch("FrontBumpSaddleSk", plane="XY", offset="SADDLE_H")
    p.rect("-BUMP_D - 1 mm", "-27.5 mm", "1 mm", "27.5 mm")
    p.end_sketch()
    p.extrude("FrontBumpSaddleCut", "BUMP_H", operation="cut")

    # 3. Twin top chassis mounting tabs (X = -3..+7.5, |Y| = 28.5..39.5, Z = 4.0..7.5)
    p.sketch("FrontBumpTabsSk", plane="XY", offset="4 mm")
    for sy in ("-1", "1"):
        p.rounded_rect("-3 mm", f"({sy})*28.5 mm", "7.5 mm", f"({sy})*39.5 mm", "1.5 mm")
    p.end_sketch()
    p.extrude("FrontBumpTabsExt", "3.5 mm", operation="join")

    # 4. Tab M3 bolt holes at X = +4.0 mm, Y = +-34.0 mm
    p.sketch("FrontBumpHolesSk", plane="XY", offset="8 mm")
    for sy in ("-1", "1"):
        p.circle("4 mm", f"({sy})*BOLT_Y", "M3_D")
    p.end_sketch()
    p.extrude("FrontBumpHolesCut", "5 mm", operation="cut", direction="negative")

    # 5. Rear-open horizontal impact crush/flex pockets in outer wings (YZ plane at X = +0.5 mm, cut -9 mm along -X)
    p.sketch("FrontBumpCrushSk", plane="YZ", offset="0.5 mm")
    for sy in ("-1", "1"):
        p.rounded_rect(f"({sy})*31 mm", "9.5 mm", f"({sy})*48 mm", "15 mm", "1.5 mm")
    p.end_sketch()
    p.extrude("FrontBumpCrushCut", "9 mm", operation="cut", direction="negative")

    p.assign_material("FrontBumper", "TPU_Amber")
    # Print flat on front impact face X = -12 mm — zero overhang supports!
    p.print_face("FrontBumper", [-12, 0, 3.5])
    p.metadata("R3-19", "Energy-Absorbing Front Impact Bumper with Ultrasonic Acoustic Saddle")
    return p, ([-12.0, -53.0, 0.0], [7.5, 53.0, 18.0])


def make_rear_bumper() -> tuple[PartScript, tuple]:
    p = PartScript("rear_bumper")
    p.param("BUMP_W", "106 mm", "Rear bumper overall width", favorite=True)
    p.param("BUMP_D", "12 mm", "Rear bumper impact depth along X", favorite=True)
    p.param("BUMP_H", "18 mm", "Outer corner bumper height", favorite=True)
    p.param("SILL_H", "4 mm", "Flush central sill height for rear slide-out battery drawer extraction")
    p.param("BOLT_Y", "34 mm", "Chassis mounting tab M3 bolt Y offset")
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.material("TPU_Amber", 1.21, "#eab308", metallic=0.06, roughness=0.52)

    # 1. Main rear impact beam (X = 0..+12, Y = -53..+53, Z = 0..18)
    p.sketch("RearBumpBeamSk", plane="XY")
    p.rounded_rect("0 mm", "-BUMP_W/2", "BUMP_D", "BUMP_W/2", "4 mm")
    p.end_sketch()
    p.extrude("RearBumpBeamExt", "BUMP_H", body_name="RearBumper")

    # 2. Central battery-drawer slide-out sill & optional rear ultrasonic clear bay (Y = -22.5..+22.5, Z = 4..19)
    p.sketch("RearBumpSillSk", plane="XY", offset="SILL_H")
    p.rect("-1 mm", "-22.5 mm", "BUMP_D + 1 mm", "22.5 mm")
    p.end_sketch()
    p.extrude("RearBumpSillCut", "BUMP_H", operation="cut")

    # 3. Twin top chassis mounting tabs (X = -7.5..+3, |Y| = 28.5..39.5, Z = 4.0..7.5)
    p.sketch("RearBumpTabsSk", plane="XY", offset="4 mm")
    for sy in ("-1", "1"):
        p.rounded_rect("-7.5 mm", f"({sy})*28.5 mm", "3 mm", f"({sy})*39.5 mm", "1.5 mm")
    p.end_sketch()
    p.extrude("RearBumpTabsExt", "3.5 mm", operation="join")

    # 4. Tab M3 bolt holes at X = -4.0 mm, Y = +-34.0 mm
    p.sketch("RearBumpHolesSk", plane="XY", offset="8 mm")
    for sy in ("-1", "1"):
        p.circle("-4 mm", f"({sy})*BOLT_Y", "M3_D")
    p.end_sketch()
    p.extrude("RearBumpHolesCut", "5 mm", operation="cut", direction="negative")

    # 5. Inner horizontal crush/flex pockets in outer wings (YZ plane at X = -0.5 mm, cut +9 mm along +X)
    p.sketch("RearBumpCrushSk", plane="YZ", offset="-0.5 mm")
    for sy in ("-1", "1"):
        p.rounded_rect(f"({sy})*31 mm", "9.5 mm", f"({sy})*48 mm", "15 mm", "1.5 mm")
    p.end_sketch()
    p.extrude("RearBumpCrushCut", "9 mm", operation="cut")

    p.assign_material("RearBumper", "TPU_Amber")
    # Print flat on outer rear impact face X = +12 mm — zero overhang supports!
    p.print_face("RearBumper", [12, 0, 2])
    p.metadata("R3-20", "Energy-Absorbing Rear Impact Bumper with Flush Battery-Drawer Extraction Sill")
    return p, ([-7.5, -53.0, 0.0], [12.0, 53.0, 18.0])


def make_side_rail_guard() -> tuple[PartScript, tuple]:
    p = PartScript("side_rail_guard")
    p.param("RAIL_L", "45 mm", "Side rail rock-slider length between front & rear tyres", favorite=True)
    p.param("GUARD_OUT", "5.5 mm", "Outboard protective projection past chassis edge", favorite=True)
    p.param("LIP_IN", "7.5 mm", "Inboard top mounting flange overlap onto lower chassis")
    p.param("GUARD_H", "18 mm", "Side rail vertical armor height", favorite=True)
    p.param("BOLT_X", "15 mm", "M3 chassis bolt X offset")
    p.param("BOLT_Y", "-4.7 mm", "M3 chassis bolt local Y coordinate (world +-47.8 mm)")
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.material("TPU_Amber", 1.21, "#d97706", metallic=0.08, roughness=0.45)

    # 1. Outboard full-height protective side rail (X = -22.5..+22.5, Y = 0..+5.5, Z = 0..18)
    p.sketch("SideRailBeamSk", plane="XY")
    p.rounded_rect("-RAIL_L/2", "0 mm", "RAIL_L/2", "GUARD_OUT", "2.5 mm")
    p.end_sketch()
    p.extrude("SideRailBeamExt", "GUARD_H", body_name="SideRailGuard")

    # 2. Inboard chassis-top mounting lip (X = -22.5..+22.5, Y = -7.5..+3.0, Z = 4.0..7.2)
    p.sketch("SideRailLipSk", plane="XY", offset="4 mm")
    p.rounded_rect("-RAIL_L/2", "-LIP_IN", "RAIL_L/2", "3 mm", "2.5 mm")
    p.end_sketch()
    p.extrude("SideRailLipExt", "3.2 mm", operation="join")

    # 3. 2x M3 mounting holes + 2x cable-protection tie slots
    p.sketch("SideRailHolesSk", plane="XY", offset="8 mm")
    for sx in ("-1", "1"):
        p.circle(f"({sx})*BOLT_X", "BOLT_Y", "M3_D")
        p.center_rect(f"({sx})*6 mm", "-3 mm", "4.5 mm", "1.8 mm")
    p.end_sketch()
    p.extrude("SideRailHolesCut", "5 mm", operation="cut", direction="negative")

    p.assign_material("SideRailGuard", "TPU_Amber")
    # Print flat on outboard armor face Y = +5.5 mm — zero overhang supports!
    p.print_face("SideRailGuard", [0, 5.5, 9])
    p.metadata("R3-21", "Protective Side Rail & Lower Cable Guard (Qty 2 — Left & Right)")
    return p, ([-22.5, -7.5, 0.0], [22.5, 5.5, 18.0])


if __name__ == "__main__":
    with SolidCraftMCPSession() as mcp:
        for fn, pr in [
            (make_camera_tilt_base, True),
            (make_camera_tilt_cradle, True),
            (make_ultrasonic_bracket, True),
            (make_lidar_riser, True),
            (make_lidar_expansion_plate, True),
            (make_front_bumper, True),
            (make_rear_bumper, True),
            (make_side_rail_guard, True),
        ]:
            part, bbox = fn()
            rep = mcp.build_and_verify_part(part, OUT_ROOT, bbox, printable=pr)
            print(f"[Stage 4 OK] {rep['part']}: extents={rep['extents_mm']} sketches={rep['sketch_count']}(dof=0) print_face={rep['print_face']}")
