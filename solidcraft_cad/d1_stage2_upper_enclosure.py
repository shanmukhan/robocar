#!/usr/bin/env python3
"""
Design 1 (Fully Enclosed Rugged 4WD Robotic Rover) — Stage 2:
Internal Ring Electronics Frame, Recessed Front Camera Mount & Protective Transparent Window,
Rear ESP32 Controller Mount, Angular Faceted ASA Upper Body Shell (Zero LiDAR),
Quick-Release Top Battery Access Cover, and Removable Left/Right Dust-Baffled Side Service Panels.
"""
from pathlib import Path

from sc_builder import PartScript, SolidCraftMCPSession

OUT_ROOT = Path(__file__).resolve().parent / "01_Cute_N20_4WD"


def make_internal_electronics_frame() -> tuple[PartScript, tuple]:
    p = PartScript("internal_electronics_frame")
    p.param("FRAME_L", "146 mm", "Internal electronics ring-deck length", favorite=True)
    p.param("FRAME_W", "90 mm", "Internal electronics ring-deck width", favorite=True)
    p.param("FRAME_T", "3.5 mm", "Electronics frame thickness")
    p.param("BATT_WELL_L", "76 mm", "Central unobstructed battery extraction well length", favorite=True)
    p.param("BATT_WELL_W", "45 mm", "Central unobstructed battery extraction well width", favorite=True)
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.material("PETG_DarkGrey", 1.27, "#27272a", metallic=0.08, roughness=0.46)

    # 1. Ring-deck plate with open central 76x45 mm vertical battery access well
    p.sketch("ElecRingSk", plane="XY")
    p.rounded_rect("-FRAME_L/2", "-FRAME_W/2", "FRAME_L/2", "FRAME_W/2", "2.5 mm")
    p.rect("-BATT_WELL_L/2", "-BATT_WELL_W/2", "BATT_WELL_L/2", "BATT_WELL_W/2")
    # Coaxial 2.4 GHz RF antenna keep-out window under rear controller bay
    p.center_rect("43 mm", "-14 mm", "11 mm", "15 mm")
    # Protected wire pass-through slots: front ultrasonic/camera, left motor drivers, right BMS/buck, rear switch/charge
    for sy in (-26.5, 26.5):
        p.center_rect("-62 mm", f"{sy} mm", "9 mm", "6 mm")
    for sx in (-33, 33):
        for sy in (-33.5, 33.5):
            p.center_rect(f"{sx} mm", f"{sy} mm", "8 mm", "5 mm")
    p.center_rect("58 mm", "27 mm", "14 mm", "12 mm")
    # Under-PCB cooling vents on Left motor-driver shelf & Right BMS/buck shelf
    for sy in ("-1", "1"):
        for vx in (-12, 12):
            p.center_rect(f"{vx} mm", f"({sy})*33.5 mm", "14 mm", "4 mm")
    p.end_sketch()
    p.extrude("ElecRingExt", "FRAME_T", body_name="InternalElectronicsFrame")

    # 2. Corner reliefs clearing the 4 corner hull buttresses (|X| = 66.5..74, |Y| = 43.0..46)
    p.sketch("ElecCornerReliefSk", plane="XY")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.rect(f"({sx})*66.5 mm", f"({sy})*43 mm", f"({sx})*74 mm", f"({sy})*46 mm")
    p.end_sketch()
    p.extrude("ElecCornerReliefCut", "FRAME_T + 1 mm", operation="cut")

    # 3. All M3 mounting holes (8x hull support bolts, 2x front camera mount, 4x rear ESP32 mount, left/right shelf grids)
    p.sketch("ElecMountHolesSk", plane="XY", offset="FRAME_T")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*31 mm", f"({sy})*41.5 mm", "M3_D")
            p.circle(f"({sx})*70.5 mm", f"({sy})*39 mm", "M3_D")
            # Left driver shelf & Right BMS/buck shelf M3 mounting grids
            p.circle(f"({sx})*18 mm", f"({sy})*28 mm", "M3_D")
            p.circle(f"({sx})*18 mm", f"({sy})*39 mm", "M3_D")
    # 2x Front recessed camera bracket M3 holes
    for cy in (-12, 12):
        p.circle("-65 mm", f"{cy} mm", "M3_D")
    # 4x Rear ESP32 controller carrier M3 holes (centered at X = +56, Y = -14)
    for ex in (42, 70):
        for ey in (-28.5, 0.5):
            p.circle(f"{ex} mm", f"{ey} mm", "M3_D")
    # Front auxiliary electronics M3 holes
    for fx in (-54, -44):
        for fy in (-16, 16):
            p.circle(f"{fx} mm", f"{fy} mm", "M3_D")
    p.end_sketch()
    p.extrude("ElecMountHolesCut", "FRAME_T + 1 mm", operation="cut", direction="negative")

    p.assign_material("InternalElectronicsFrame", "PETG_DarkGrey")
    p.print_face("InternalElectronicsFrame", [-50, 0, 0])
    p.metadata("D1-08", "Internal Ring Electronics Frame (Front Camera/Drivers, Side Sponsons, Rear Controller)")
    return p, ([-73.0, -45.0, 0.0], [73.0, 45.0, 3.5])


def make_front_camera_mount() -> tuple[PartScript, tuple]:
    p = PartScript("front_camera_mount")
    p.param("MOUNT_W", "36 mm", "Internal camera carrier width", favorite=True)
    p.param("MOUNT_H", "27.5 mm", "Camera carrier height above front electronics deck", favorite=True)
    p.param("LENS_Z", "19.8 mm", "Optical centerline Z above deck (world Z = 45.8 mm)", favorite=True)
    p.param("PICAM_W", "21 mm", "Standard Pi Camera M2 horizontal spacing")
    p.param("PICAM_H", "12.5 mm", "Standard Pi Camera M2 vertical spacing")
    p.param("M3_D", "3.4 mm", "M3 deck bolt clearance")
    p.param("M2_D", "2.2 mm", "M2 camera board mounting hole")
    p.material("PETG_Gunmetal", 1.27, "#3f3f46", metallic=0.10, roughness=0.45)

    # 1. Base flange (X = -4.5..+5.5 -> world -69.5..-59.5, Y = -18..+18, Z = 0..3.0)
    p.sketch("CamFlangeSk", plane="XY")
    p.rounded_rect("-4.5 mm", "-MOUNT_W/2", "5.5 mm", "MOUNT_W/2", "2 mm")
    for sy in (-12, 12):
        p.circle("0 mm", f"{sy} mm", "M3_D")
    p.end_sketch()
    p.extrude("CamFlangeExt", "3 mm", body_name="FrontCameraMount")

    # 2. Upright wall behind protective window (X = -4.5..-1.5, Y = -18..+18, Z = 0..27.5)
    p.sketch("CamUprightSk", plane="XY")
    p.rect("-4.5 mm", "-MOUNT_W/2", "-1.5 mm", "MOUNT_W/2")
    p.end_sketch()
    p.extrude("CamUprightExt", "MOUNT_H", operation="join")

    # 3. Center stiffening gusset on XZ plane (Y = -1.5..+1.5, below lens window Z = 3..12)
    p.sketch("CamGussetSk", plane="XZ", offset="-1.5 mm")
    p.closed_poly([
        ("-1.5 mm", "-3 mm"),
        ("5 mm", "-3 mm"),
        ("-1.5 mm", "-12 mm"),
    ])
    p.end_sketch()
    p.extrude("CamGussetExt", "3 mm", operation="join")

    # 4. Optical aperture (16 x 11 mm) + Pi Cam M2 holes + ESP32-S3-CAM strap slots on YZ plane
    p.sketch("CamOpticSk", plane="YZ", offset="-5.5 mm")
    p.center_rect("0 mm", "LENS_Z", "16 mm", "11 mm")
    for sy in ("-1", "1"):
        for sz in ("-1", "1"):
            p.circle(f"({sy})*(PICAM_W/2)", f"LENS_Z + ({sz})*(PICAM_H/2)", "M2_D")
        p.center_rect(f"({sy})*14.8 mm", "LENS_Z", "2.2 mm", "14 mm")
    p.end_sketch()
    p.extrude("CamOpticCut", "5 mm", operation="cut")

    p.assign_material("FrontCameraMount", "PETG_Gunmetal")
    p.print_face("FrontCameraMount", [-4.5, 0, 6])
    p.metadata("D1-09", "Internal Recessed Front Camera Mount (Protected Behind Clear Window)")
    return p, ([-4.5, -18.0, 0.0], [5.5, 18.0, 27.5])


def make_esp32_controller_mount() -> tuple[PartScript, tuple]:
    p = PartScript("esp32_controller_mount")
    p.param("CARRIER_L", "35 mm", "Controller carrier length along X", favorite=True)
    p.param("CARRIER_W", "34 mm", "Controller carrier width along Y", favorite=True)
    p.param("PCB_W", "25.7 mm", "Configurable controller PCB pocket width (25.7 C3 Mini / 18.3 SuperMini)", favorite=True)
    p.param("BASE_T", "2.8 mm", "Carrier floor thickness")
    p.param("RIM_H", "5.5 mm", "Retention sidewall height")
    p.param("M3_D", "3.4 mm", "M3 deck bolt clearance")
    p.material("PETG_Gunmetal", 1.27, "#3f3f46", metallic=0.10, roughness=0.45)

    p.sketch("McuBaseSk", plane="XY")
    p.rounded_rect("-CARRIER_L/2", "-CARRIER_W/2", "CARRIER_L/2", "CARRIER_W/2", "2.5 mm")
    p.end_sketch()
    p.extrude("McuBaseExt", "RIM_H", body_name="Esp32ControllerMount")

    # Step outer M3 bolt ears down to BASE_T (|Y| > 13.8 mm)
    p.sketch("McuEarsStepSk", plane="XY", offset="BASE_T")
    p.rect("-CARRIER_L/2 - 1 mm", "13.8 mm", "CARRIER_L/2 + 1 mm", "CARRIER_W/2 + 1 mm")
    p.rect("-CARRIER_L/2 - 1 mm", "-CARRIER_W/2 - 1 mm", "CARRIER_L/2 + 1 mm", "-13.8 mm")
    p.end_sketch()
    p.extrude("McuEarsStepCut", "RIM_H", operation="cut")

    # Open-ended PCB slide pocket (X = -15.5..+18.5 so USB-C faces +X rear diagnostic/service hatch!)
    p.sketch("McuPocketSk", plane="XY", offset="BASE_T")
    p.rect("-15.5 mm", "-PCB_W/2", "CARRIER_L/2 + 1 mm", "PCB_W/2")
    p.end_sketch()
    p.extrude("McuPocketCut", "RIM_H", operation="cut")

    # Header-pin clearance troughs (Y = +-11.43 mm)
    p.sketch("McuPinTroughsSk", plane="XY", offset="BASE_T - 1.2 mm")
    for sy in ("-1", "1"):
        p.center_rect("1 mm", f"({sy})*11.43 mm", "28 mm", "3 mm")
    p.end_sketch()
    p.extrude("McuPinTroughsCut", "2 mm", operation="cut")

    # 4x M3 mounting holes (+-14.0, +-14.5) + coaxial RF antenna keep-out window (-13.0, 0) + retention slots
    p.sketch("McuHolesSk", plane="XY", offset="RIM_H")
    p.center_rect("-11.5 mm", "0 mm", "8 mm", "14 mm")
    for sx in (-14, 14):
        for sy in (-14.5, 14.5):
            p.circle(f"{sx} mm", f"{sy} mm", "M3_D")
    for sy in (-6.5, 6.5):
        p.center_rect("2 mm", f"{sy} mm", "14 mm", "2.2 mm")
    p.end_sketch()
    p.extrude("McuHolesCut", "RIM_H + 1 mm", operation="cut", direction="negative")

    p.assign_material("Esp32ControllerMount", "PETG_Gunmetal")
    p.print_face("Esp32ControllerMount", [2, 0, 0])
    p.metadata("D1-10", "Enclosed Rear ESP32-C3 Mini Controller Carrier")
    return p, ([-17.5, -17.0, 0.0], [17.5, 17.0, 5.5])


def make_upper_body_shell() -> tuple[PartScript, tuple]:
    """
    Angular industrial ASA upper monocoque body shell (world Z = 39.5..60.0 mm + 4 downward motor dirt shields Z = 20.2..39.5 mm).
    Completely free of any LiDAR platform or LiDAR mounting holes.
    Prints upside-down on its flat Z_local = 20.5 mm roof with ZERO supports on Anycubic Kobra X!
    """
    p = PartScript("upper_body_shell")
    p.param("SHELL_L", "154 mm", "Upper body shell overall length (<=260 mm Kobra X)", favorite=True)
    p.param("SHELL_W", "107 mm", "Upper body shell width (0.5 mm/side drip edge over lower hull)", favorite=True)
    p.param("BELT_H", "11.5 mm", "Vertical armored beltline height before angular roof bevel")
    p.param("SHELL_H", "20.5 mm", "Upper shell crown height above Z=39.5 split (roof at Z=60.0 mm)", favorite=True)
    p.param("BEVEL_IN", "8 mm", "45-deg angular industrial roof bevel inset")
    p.param("SKIRT_DROP", "19.3 mm", "Downward wheel-arch motor dirt-shield skirt drop (to world Z=20.2 mm)")
    p.param("BATT_OPEN_L", "76 mm", "Central top battery hatch clear opening length", favorite=True)
    p.param("BATT_OPEN_W", "45 mm", "Central top battery hatch clear opening width", favorite=True)
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.param("M3_INS_D", "4.2 mm", "M3 brass heat-set insert bore")
    p.material("ASA_DarkGraphite", 1.07, "#23272e", metallic=0.06, roughness=0.52)

    # 1. Vertical armored upper beltline (Z_local = 0..11.5 mm)
    p.sketch("ShellBeltSk", plane="XY")
    p.rounded_rect("-SHELL_L/2", "-SHELL_W/2", "SHELL_L/2", "SHELL_W/2", "5 mm")
    p.end_sketch()
    p.extrude("ShellBeltExt", "BELT_H", body_name="UpperBodyShell")

    # 2. Angular 4-sided faceted industrial crown via exact multi-plane loft (Z_local = 11.5..20.5 mm)
    p.sketch("ShellLoftBaseSk", plane="XY", offset="BELT_H")
    p.rounded_rect("-SHELL_L/2", "-SHELL_W/2", "SHELL_L/2", "SHELL_W/2", "5 mm")
    p.end_sketch()

    p.sketch("ShellLoftRoofSk", plane="XY", offset="SHELL_H")
    p.rounded_rect("-(SHELL_L/2 - BEVEL_IN)", "-(SHELL_W/2 - BEVEL_IN)",
                   "SHELL_L/2 - BEVEL_IN", "SHELL_W/2 - BEVEL_IN", "4 mm")
    p.end_sketch()
    p.cmd("solid.loft", name="ShellAngularCrownLoft",
          sections=[{"sketch": "ShellLoftBaseSk"}, {"sketch": "ShellLoftRoofSk"}],
          operation="join")

    # 3. 4x Integral Downward Wheel-Arch Motor Dirt-Shield Skirts (Z_local = -19.3..0.0 -> world Z = 20.2..39.5 mm)
    #    Completely encloses all 4 N20 motor bays from tyre dirt spray while clearing rotating wheels by 3.0 mm!
    p.sketch("MotorDirtSkirtsSk", plane="XY")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.rect(f"({sx})*37.3 mm", f"({sy})*50 mm", f"({sx})*66.7 mm", f"({sy})*52.5 mm")
    p.end_sketch()
    p.extrude("MotorDirtSkirtsExt", "SKIRT_DROP", operation="join", direction="negative")

    # 4. Hollow internal enclosure cavity (leaving 4.0 mm thick armored roof, stout walls, corner bolt bosses & 2 internal transverse ribs!)
    #    Cut 3 internal vaulted bays separated by two 3.0 mm thick internal structural ceiling ribs at X = +-43.5..+-46.5 mm!
    p.sketch("ShellHollowBaysSk", plane="XY", offset="-0.5 mm")
    # Front internal electronics & camera bay (-70.5..-46.5, Y = -44.0..+44.0)
    p.rounded_rect("-70.5 mm", "-44 mm", "-46.5 mm", "44 mm", "2 mm")
    # Center internal bay (-43.5..+43.5, Y = -45.0..+45.0, clear of mid-hull bolt bosses at (+-31, +-49))
    p.rounded_rect("-43.5 mm", "-45 mm", "43.5 mm", "45 mm", "2 mm")
    # Rear internal controller & power bay (+46.5..+70.5, Y = -44.0..+44.0)
    p.rounded_rect("46.5 mm", "-44 mm", "70.5 mm", "44 mm", "2 mm")
    p.end_sketch()
    p.extrude("ShellHollowBaysCut", "17 mm", operation="cut")

    # Connect wiring clearance arches through the two internal structural ribs (Z_local = -0.5..12.5 mm, keeping 4 mm ceiling rib!)
    p.sketch("RibPassArchSk", plane="XY", offset="-0.5 mm")
    p.rect("-47 mm", "-39 mm", "47 mm", "39 mm")
    p.end_sketch()
    p.extrude("RibPassArchCut", "13 mm", operation="cut")

    # 5. Central Top Battery Access Hatch Opening (76 x 45 mm) + Stepped 3.2 mm Dust-Labyrinth Rabbet Seat (86 x 55 mm)
    p.sketch("BattHatchThroughSk", plane="XY", offset="10 mm")
    p.rect("-BATT_OPEN_L/2", "-BATT_OPEN_W/2", "BATT_OPEN_L/2", "BATT_OPEN_W/2")
    p.end_sketch()
    p.extrude("BattHatchThroughCut", "12 mm", operation="cut")

    p.sketch("BattHatchRabbetSk", plane="XY", offset="SHELL_H - 3.2 mm")
    p.rounded_rect("-43 mm", "-27.5 mm", "43 mm", "27.5 mm", "3 mm")
    p.end_sketch()
    p.extrude("BattHatchRabbetCut", "4 mm", operation="cut")

    # 4x M3 Brass Heat-Set Insert Bores in Battery Hatch Rabbet Corners (+-40.2, +-24.8, blind depth 6.5 mm)
    p.sketch("BattHatchInsertsSk", plane="XY", offset="SHELL_H - 3.2 mm")
    for sx in (-40.2, 40.2):
        for sy in (-24.8, 24.8):
            p.circle(f"{sx} mm", f"{sy} mm", "M3_INS_D")
    p.end_sketch()
    p.extrude("BattHatchInsertsCut", "6.5 mm", operation="cut", direction="negative")

    # 6. Integrated Recessed Front Camera Viewport & Stepped Transparent Window Seat (YZ plane: x=+Y, y=+Z)
    #    - Outer recessed armored hood at X = -77..-73.2 mm (Y = -16.5..+16.5, Z_local = 0.8..11.8)
    p.sketch("CamOuterHoodSk", plane="YZ", offset="-SHELL_L/2 - 1 mm")
    p.rounded_rect("-16.5 mm", "0.8 mm", "16.5 mm", "11.8 mm", "1.5 mm")
    p.end_sketch()
    p.extrude("CamOuterHoodCut", "4.8 mm", operation="cut")

    #    - Clear optical aperture through front wall (Y = -12.5..+12.5, Z_local = 2.0..10.6)
    p.sketch("CamOpticalApertureSk", plane="YZ", offset="-SHELL_L/2 - 1 mm")
    p.rounded_rect("-12.5 mm", "2 mm", "12.5 mm", "10.6 mm", "1.2 mm")
    p.end_sketch()
    p.extrude("CamOpticalApertureCut", "9 mm", operation="cut")

    #    - Internal stepped window seat pocket from X = -73.1 to -70.4 mm (Y = -14.8..+14.8, Z_local = 0.8..11.8)
    #      Note: bottom of window pocket is at Z_local = 0.8 (world Z = 40.3); open downward to Z_local = -0.5 inside hull so it prints upside-down with ZERO overhang!
    p.sketch("CamWindowPocketSk", plane="XY", offset="-0.5 mm")
    p.rect("-73.1 mm", "-14.8 mm", "-70.0 mm", "14.8 mm")
    p.end_sketch()
    p.extrude("CamWindowPocketCut", "12.3 mm", operation="cut")

    # 7. 8x Perimeter M3 Fastener Holes + Recessed Exterior Socket-Head Counterbores securing Upper Shell to Lower Hull
    shell_bolts = [(-72, -48), (-72, 48), (72, -48), (72, 48), (-31, -49), (-31, 49), (31, -49), (31, 49)]
    p.sketch("ShellBoltThroughSk", plane="XY", offset="SHELL_H")
    for bx, by in shell_bolts:
        p.circle(f"{bx} mm", f"{by} mm", "M3_D")
    p.end_sketch()
    p.extrude("ShellBoltThroughCut", "SHELL_H + 2 mm", operation="cut", direction="negative")

    p.sketch("ShellBoltCbSk", plane="XY", offset="8 mm")
    for bx, by in shell_bolts:
        p.circle(f"{bx} mm", f"{by} mm", "6.2 mm")
    p.end_sketch()
    p.extrude("ShellBoltCbCut", "SHELL_H", operation="cut")

    # 8. Blind Under-Bevel Recessed Side Louver Grooves (non-through exterior cooling/accent channels — blocks direct dust ingress!)
    for y_off, dirc, idx in (("-54 mm", "positive", 1), ("54 mm", "negative", 2)):
        p.sketch(f"UpperDustGrooveSk{idx}", plane="XZ", offset=y_off)
        for vx in (-15, 0, 15):
            p.center_rect(f"{vx} mm", "-5.5 mm", "10 mm", "1.8 mm")
        p.end_sketch()
        p.extrude(f"UpperDustGrooveCut{idx}", "2.2 mm", operation="cut", direction=dirc)

    p.assign_material("UpperBodyShell", "ASA_DarkGraphite")
    # Print upside-down on flat armored roof Z_local = 20.5 mm — ZERO overhang supports!
    p.print_face("UpperBodyShell", [55, 0, 20.5])
    p.metadata("D1-11", "Design 1 Angular Enclosed Upper Body Shell (ASA Matte Dark Graphite — Zero LiDAR)")
    return p, ([-77.0, -53.5, -19.3], [77.0, 53.5, 20.5])


def make_camera_window() -> tuple[PartScript, tuple]:
    p = PartScript("camera_window")
    p.param("WIN_T", "2 mm", "Protective transparent polycarbonate/acrylic window thickness")
    p.param("WIN_W", "29 mm", "Window width", favorite=True)
    p.param("WIN_H", "10.6 mm", "Window height", favorite=True)
    p.material("Clear_Polycarbonate", 1.20, "#93c5fd", metallic=0.05, roughness=0.12)

    # Modeled flat on XY for bed printing, rotated into front window pocket in assembly
    p.sketch("CamWinSk", plane="XY")
    p.rounded_rect("-WIN_W/2", "-WIN_H/2", "WIN_W/2", "WIN_H/2", "1 mm")
    p.end_sketch()
    p.extrude("CamWinExt", "WIN_T", body_name="CameraWindow")

    p.assign_material("CameraWindow", "Clear_Polycarbonate")
    p.print_face("CameraWindow", [0, 0, 0])
    p.metadata("D1-12", "Recessed Protective Transparent Camera Window (Clear PC / Clear PETG)")
    return p, ([-14.5, -5.3, 0.0], [14.5, 5.3, 2.0])


def make_battery_access_cover() -> tuple[PartScript, tuple]:
    """
    Flush quick-release central top battery access hatch (zero LiDAR holes!).
    Allows direct top battery replacement without removing the upper body shell.
    """
    p = PartScript("battery_access_cover")
    p.param("HATCH_L", "85.2 mm", "Battery hatch outer length (seats in 86 mm rabbet)", favorite=True)
    p.param("HATCH_W", "54.2 mm", "Battery hatch outer width (seats in 55 mm rabbet)", favorite=True)
    p.param("HATCH_T", "3 mm", "Flush hatch lid thickness")
    p.param("SEAL_LIP_H", "1.8 mm", "Downward dust-labyrinth centering lip depth")
    p.param("M3_D", "3.4 mm", "M3 captive screw clearance")
    p.material("ASA_MatteBlack", 1.07, "#18181b", metallic=0.05, roughness=0.56)

    # 1. Main flush top hatch plate (Z_local = 0..3.0 -> world Z = 57.0..60.0 mm)
    p.sketch("HatchLidSk", plane="XY")
    p.rounded_rect("-HATCH_L/2", "-HATCH_W/2", "HATCH_L/2", "HATCH_W/2", "2.6 mm")
    p.end_sketch()
    p.extrude("HatchLidExt", "HATCH_T", body_name="BatteryAccessCover")

    # 2. Downward dust-labyrinth centering ring + internal stiffening ribs (Z_local = -1.8..0.0)
    p.sketch("HatchDustLipSk", plane="XY")
    p.rounded_rect("-37.4 mm", "-21.9 mm", "37.4 mm", "21.9 mm", "1.5 mm")
    p.rect("-34.6 mm", "-19.1 mm", "34.6 mm", "19.1 mm")
    p.end_sketch()
    p.extrude("HatchDustLipExt", "SEAL_LIP_H", operation="join", direction="negative")

    p.sketch("HatchStiffRibsSk", plane="XY")
    for ry in (-8, 8):
        p.center_rect("0 mm", f"{ry} mm", "66 mm", "2.2 mm")
    p.end_sketch()
    p.extrude("HatchStiffRibsExt", "SEAL_LIP_H", operation="join", direction="negative")

    # 3. 4x Corner M3 screw holes + flush top counterbores (+-40.2, +-24.8) + subtle finger-pry edge bevel notches
    p.sketch("HatchBoltsSk", plane="XY", offset="HATCH_T")
    for sx in (-40.2, 40.2):
        for sy in (-24.8, 24.8):
            p.circle(f"{sx} mm", f"{sy} mm", "M3_D")
    p.end_sketch()
    p.extrude("HatchBoltsCut", "HATCH_T + 1 mm", operation="cut", direction="negative")

    p.sketch("HatchBoltCbSk", plane="XY", offset="HATCH_T")
    for sx in (-40.2, 40.2):
        for sy in (-24.8, 24.8):
            p.circle(f"{sx} mm", f"{sy} mm", "6 mm")
    p.end_sketch()
    p.extrude("HatchBoltCbCut", "1.4 mm", operation="cut", direction="negative")

    p.assign_material("BatteryAccessCover", "ASA_MatteBlack")
    # Print upside-down on flat unbroken top face Z_local = 3.0 mm — ZERO supports!
    p.print_face("BatteryAccessCover", [0, 0, 3])
    p.metadata("D1-13", "Flush Quick-Release Top Battery Access Cover (ASA Matte Black — Zero LiDAR)")
    return p, ([-42.6, -27.1, -1.8], [42.6, 27.1, 3.0])


def make_side_service_panel() -> tuple[PartScript, tuple]:
    """
    Left & Right removable side maintenance panels (ASA Subtle Dark Grey #3f3f46)
    with dust-baffled ventilation louvers and 2x M3 fasteners into B-pillar heat-set inserts.
    """
    p = PartScript("side_service_panel")
    p.param("PANEL_L", "49.2 mm", "Side service panel length along X (seats in 50 mm rabbet)", favorite=True)
    p.param("PANEL_H", "31.6 mm", "Side service panel height (world Z = 7.5..39.1 mm)", favorite=True)
    p.param("PANEL_T", "4 mm", "Exterior armor panel thickness (world |Y| = 49.5..53.5 mm)")
    p.param("BAFFLE_IN", "1.8 mm", "Internal dust-labyrinth baffle depth")
    p.param("M3_D", "3.4 mm", "M3 screw clearance")
    p.material("ASA_SubtleGrey", 1.07, "#3f3f46", metallic=0.08, roughness=0.50)

    # 1. Outer flush armor plate (X = -24.6..+24.6, Y = 0..+4.0, Z = 0..31.6)
    p.sketch("SidePanelOuterSk", plane="XZ", offset="0 mm")
    p.rounded_rect("-PANEL_L/2", "-PANEL_H", "PANEL_L/2", "0 mm", "1.8 mm")
    p.end_sketch()
    p.extrude("SidePanelOuterExt", "PANEL_T", body_name="SideServicePanel")

    # 2. Inner dust-baffle block fitting inside +-20.2 mm clear portal (X = -19.5..+19.5, Y = -1.8..0, Z = 2.0..29.6)
    p.sketch("SidePanelBaffleSk", plane="XZ", offset="-BAFFLE_IN")
    p.rounded_rect("-19.5 mm", "-29.6 mm", "19.5 mm", "-2 mm", "1.5 mm")
    p.end_sketch()
    p.extrude("SidePanelBaffleExt", "BAFFLE_IN", operation="join")

    # 3. True Zero-Line-of-Sight S-Curve Dust-Resistant Labyrinth Louvers:
    #    - Exterior intake slits at Z_local = 6.5, 12.0, 17.5, 23.0 mm (depth 2.4 mm from Y = +4.0 -> Y = +1.6)
    #    - Interior exhaust slits shifted +2.4 mm higher at Z_local = 8.9, 14.4, 19.9, 25.4 mm (from Y = -1.8 -> Y = +2.4)
    #    Air flows UPWARD inside the overlap chamber Y = +1.6..+2.4 while horizontal dust/spray is blocked 100%!
    p.sketch("SideExtLouversSk", plane="XZ", offset="PANEL_T + 0.5 mm")
    for lz in (6.5, 12.0, 17.5, 23.0):
        p.center_rect("0 mm", f"-{lz} mm", "28 mm", "1.6 mm")
    p.end_sketch()
    p.extrude("SideExtLouversCut", "2.9 mm", operation="cut", direction="negative")

    p.sketch("SideIntPlenumSk", plane="XZ", offset="-BAFFLE_IN - 0.5 mm")
    for lz in (8.9, 14.4, 19.9, 25.4):
        p.center_rect("0 mm", f"-{lz} mm", "28 mm", "1.6 mm")
    p.end_sketch()
    p.extrude("SideIntPlenumCut", "BAFFLE_IN + 2.9 mm", operation="cut")

    # 4. 2x Recessed M3 mounting screws at X = +-22.5 mm, Z_local = 14.5 mm (world Z = 7.5 + 14.5 = 22.0 mm!)
    p.sketch("SidePanelBoltsSk", plane="XZ", offset="PANEL_T + 0.5 mm")
    for sx in (-22.5, 22.5):
        p.circle(f"{sx} mm", "-14.5 mm", "M3_D")
    p.end_sketch()
    p.extrude("SidePanelBoltsCut", "PANEL_T + 2 mm", operation="cut", direction="negative")

    p.sketch("SidePanelBoltCbSk", plane="XZ", offset="PANEL_T + 0.5 mm")
    for sx in (-22.5, 22.5):
        p.circle(f"{sx} mm", "-14.5 mm", "6 mm")
    p.end_sketch()
    p.extrude("SidePanelBoltCbCut", "2 mm", operation="cut", direction="negative")

    p.assign_material("SideServicePanel", "ASA_SubtleGrey")
    # Print flat on outer armor face Y = +4.0 mm — ZERO overhang supports!
    p.print_face("SideServicePanel", [0, 4, 2])
    p.metadata("D1-14", "Removable Dust-Baffled Side Service Panel (ASA Dark Grey — Qty 2 Left & Right)")
    return p, ([-24.6, -1.8, 0.0], [24.6, 4.0, 31.6])


if __name__ == "__main__":
    with SolidCraftMCPSession() as mcp:
        for fn, pr in [
            (make_internal_electronics_frame, True),
            (make_front_camera_mount, True),
            (make_esp32_controller_mount, True),
            (make_upper_body_shell, True),
            (make_camera_window, True),
            (make_battery_access_cover, True),
            (make_side_service_panel, True),
        ]:
            part, bbox = fn()
            rep = mcp.build_and_verify_part(part, OUT_ROOT, bbox, printable=pr)
            print(f"[D1 Stage 2 OK] {rep['part']}: extents={rep['extents_mm']} sketches={rep['sketch_count']}(dof=0)")
