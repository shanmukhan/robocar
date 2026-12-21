#!/usr/bin/env python3
"""
Phase 3, 6, 7 & 8 — Complete Native Parametric SolidCraft Rebuild of Car 1 (Cute N20 4WD Rover).
Builds 14 editable .scprt parts (constrained dof=0 sketches, named parameters, feature timelines),
links them into a constrained .scasm mechanical assembly with revolute wheel joints, motion links,
rigid structural fasteners, and an exploded view, runs full SMLib B-Rep interference & 360° wheel
sweep checks, exports STEP + print-oriented STL, and renders all 8 required views on Vulkan GPU.
"""
import json
import math
from pathlib import Path

from sc_builder import (
    PartScript,
    SolidCraftMCPSession,
    rot_x_matrix,
    rot_z_matrix,
    snapshot_cli,
)

OUT_ROOT = Path("/home/kesava/Repo/robocar/solidcraft_cad/01_Cute_N20_4WD")


def make_base_plate() -> tuple[PartScript, tuple]:
    p = PartScript("base_plate")
    p.param("CHASSIS_L", "150 mm", "Overall base plate length (>=120 mm)", favorite=True)
    p.param("CHASSIS_W", "105 mm", "Overall base plate width (>=85 mm)", favorite=True)
    p.param("BASE_T", "4 mm", "Base plate thickness (3..6 mm)", favorite=True)
    p.param("CORNER_R", "5 mm", "Outer corner fillet radius")
    p.param("M3_D", "3.4 mm", "M3 clearance hole diameter")
    p.param("WHEEL_X", "52 mm", "Axle longitudinal offset from center", favorite=True)
    p.param("FOOT_DX", "12 mm", "Motor saddle bolt half-pitch along X")
    p.param("FOOT_Y", "37 mm", "Motor saddle bolt Y offset from centerline (52.5 - 15.5)")
    p.param("STAND_X", "50 mm", "Deck standoff X coordinate")
    p.param("STAND_Y", "14 mm", "Deck standoff Y coordinate")
    p.param("BATT_X", "40 mm", "Battery tray tab X coordinate")
    p.param("BATT_Y", "10 mm", "Battery tray tab Y coordinate")
    p.material("PETG", 1.27, "#eab308", metallic=0.08, roughness=0.35)

    p.sketch("ChassisProfile", plane="XY")
    p.rounded_rect("-CHASSIS_L/2", "-CHASSIS_W/2", "CHASSIS_L/2", "CHASSIS_W/2", "CORNER_R")
    # Three weight-relief / under-tray slots (8 x 24 mm)
    for x in (-20, 0, 20):
        p.center_rect(f"{x} mm", "0 mm", "8 mm", "24 mm")
    # Four battery strap through-slots (8 x 4.4 mm)
    for x in (-20, 20):
        for y in (-17, 17):
            p.center_rect(f"{x} mm", f"{y} mm", "8 mm", "4.4 mm")
    p.end_sketch()
    p.extrude("BaseExtrude", "BASE_T", body_name="BasePlate")

    # All 26 M3 mounting holes in one parametric hole sketch
    p.sketch("BaseMountingHoles", plane="XY", offset="BASE_T")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            for dx in ("-FOOT_DX", "FOOT_DX"):
                p.circle(f"({sx})*WHEEL_X + ({dx})", f"({sy})*FOOT_Y", "M3_D")
            p.circle(f"({sx})*STAND_X", f"({sy})*STAND_Y", "M3_D")
            p.circle(f"({sx})*BATT_X", f"({sy})*BATT_Y", "M3_D")
    # Forward ToF bar holes (-80 + 11 = -69, +-12)
    for sy in (-12, 12):
        p.circle("-69 mm", f"{sy} mm", "M3_D")
    # Front bumper holes (-87 + 16 = -71, -87 + 24 = -63)
    for bx in (-71, -63):
        p.circle(f"{bx} mm", "0 mm", "M3_D")
    # Auxiliary driver / cable-clamp holes
    for ax in (-20, 0, 20):
        for ay in (-30, 30):
            p.circle(f"{ax} mm", f"{ay} mm", "M3_D")
    p.end_sketch()
    p.extrude("CutMountingHoles", "BASE_T + 1 mm", operation="cut", direction="negative")

    p.assign_material("BasePlate", "PETG")
    p.print_face("BasePlate", [0, 0, 0])
    p.metadata("C1-01", "Cute N20 4WD Main Base Chassis Plate (150x105x4 mm PETG)")
    return p, ([-75.0, -52.5, 0.0], [75.0, 52.5, 4.0])


def make_n20_motor_mount() -> tuple[PartScript, tuple]:
    p = PartScript("n20_motor_mount")
    p.param("BODY_L", "25 mm", "Generic N20 can length", favorite=True)
    p.param("BODY_W", "12 mm", "Generic N20 can width", favorite=True)
    p.param("BODY_H", "10 mm", "Generic N20 can height", favorite=True)
    p.param("GBOX_L", "6 mm", "Generic N20 gearbox length", favorite=True)
    p.param("GBOX_W", "12 mm", "Generic N20 gearbox width")
    p.param("GBOX_H", "12 mm", "Generic N20 gearbox height")
    p.param("SIDE_CLR", "0.3 mm", "Per-side lateral FDM clearance")
    p.param("AXIAL_CLR", "0.4 mm", "Calibrated axial FDM clearance")
    p.param("REAR_WALL", "2.0 mm", "Rear axial stop wall thickness")
    p.param("MOUNT_W", "32 mm", "Flange width along X")
    p.param("MOUNT_T", "3 mm", "Base flange thickness")
    p.param("AXIS_Z", "11.5 mm", "Motor shaft Z above mount underside")
    p.param("MOUNT_TOP", "14.5 mm", "Saddle sidewall height (below can top for tie preload)")
    p.param("FOOT_X", "12 mm", "M3 mounting bolt X offset")
    p.param("FOOT_Y", "-15.5 mm", "M3 mounting bolt Y offset")
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.param("M3_HEAD_D", "6.6 mm", "M3 socket head relief bore")
    p.material("PETG", 1.27, "#ca8a04", metallic=0.08, roughness=0.38)

    # 1. Base mounting flange
    p.sketch("FlangeSk", plane="XY")
    p.rounded_rect("-MOUNT_W/2", "-(BODY_L + GBOX_L + AXIAL_CLR + REAR_WALL)", "MOUNT_W/2", "1.5 mm", "1 mm")
    p.end_sketch()
    p.extrude("FlangeExt", "MOUNT_T", body_name="MotorMount")

    # 2. Saddle sidewalls block
    p.sketch("SaddleSk", plane="XY")
    p.rect("-(GBOX_W + 2*SIDE_CLR + 6 mm)/2", "-(BODY_L + GBOX_L + AXIAL_CLR + REAR_WALL)",
           "(GBOX_W + 2*SIDE_CLR + 6 mm)/2", "0 mm")
    p.end_sketch()
    p.extrude("SaddleExt", "MOUNT_TOP", operation="join")

    # 3. Low front gearbox axial stop lip
    p.sketch("FrontStopSk", plane="XY")
    p.rect("-(GBOX_W + 2*SIDE_CLR + 6 mm)/2", "0 mm", "(GBOX_W + 2*SIDE_CLR + 6 mm)/2", "1.5 mm")
    p.end_sketch()
    p.extrude("FrontStopExt", "AXIS_Z - 3 mm", operation="join")

    # 4. Can cavity cut
    p.sketch("CanCavSk", plane="XY", offset="AXIS_Z - BODY_H/2")
    p.rect("-(BODY_W + 2*SIDE_CLR)/2", "-(BODY_L + GBOX_L + AXIAL_CLR)",
           "(BODY_W + 2*SIDE_CLR)/2", "-GBOX_L")
    p.end_sketch()
    p.extrude("CanCavCut", "MOUNT_TOP", operation="cut")

    # 5. Gearbox cavity cut (exits front face Y=0, stopped by low front lip below Z=8.5)
    p.sketch("GboxCavSk", plane="XY", offset="AXIS_Z - GBOX_H/2")
    p.rect("-(GBOX_W + 2*SIDE_CLR)/2", "-GBOX_L - 0.2 mm", "(GBOX_W + 2*SIDE_CLR)/2", "2 mm")
    p.end_sketch()
    p.extrude("GboxCavCut", "MOUNT_TOP", operation="cut")

    # 6. M3 through-holes + upper socket-head relief counterbores
    p.sketch("HeadReliefSk", plane="XY", offset="MOUNT_T")
    for sx in ("-1", "1"):
        p.circle(f"({sx})*FOOT_X", "FOOT_Y", "M3_HEAD_D")
    p.end_sketch()
    p.extrude("HeadReliefCut", "MOUNT_TOP", operation="cut")

    p.sketch("MountHoleSk", plane="XY", offset="MOUNT_T")
    for sx in ("-1", "1"):
        p.circle(f"({sx})*FOOT_X", "FOOT_Y", "M3_D")
    p.end_sketch()
    p.extrude("MountHoleCut", "MOUNT_T + 1 mm", operation="cut", direction="negative")

    # 7. Dual transverse cable-tie channels on YZ plane (sketch x = +Y, sketch y = +Z, normal = +X)
    p.sketch("TieChannelSk", plane="YZ", offset="-MOUNT_W/2 - 1 mm")
    p.rect("-GBOX_L - 0.3*BODY_L - 1.3 mm", "1 mm", "-GBOX_L - 0.3*BODY_L + 1.3 mm", "3 mm")
    p.rect("-GBOX_L - 0.75*BODY_L - 1.3 mm", "1 mm", "-GBOX_L - 0.75*BODY_L + 1.3 mm", "3 mm")
    p.end_sketch()
    p.extrude("TieChannelCut", "MOUNT_W + 2 mm", operation="cut")

    p.assign_material("MotorMount", "PETG")
    p.print_face("MotorMount", [0, -15.5, 0])
    p.metadata("C1-02", "Cute N20 Open-Top Motor Saddle with Calibrated Axial Clearance")
    return p, ([-16.0, -33.4, 0.0], [16.0, 1.5, 14.5])


def make_n20_motor_envelope() -> tuple[PartScript, tuple]:
    p = PartScript("n20_motor_envelope")
    p.param("BODY_L", "25 mm", "Generic N20 can length", favorite=True)
    p.param("BODY_W", "12 mm", "Generic N20 can width")
    p.param("BODY_H", "10 mm", "Generic N20 can height")
    p.param("GBOX_L", "6 mm", "Generic N20 gearbox length", favorite=True)
    p.param("GBOX_W", "12 mm", "Generic N20 gearbox width")
    p.param("GBOX_H", "12 mm", "Generic N20 gearbox height")
    p.param("SHAFT_D", "3 mm", "Output shaft diameter")
    p.param("SHAFT_L", "8 mm", "Output shaft projection")
    p.param("AXIS_Z", "11.5 mm", "Shaft axis Z in mount frame")

    p.sketch("CanSk", plane="XY", offset="AXIS_Z - BODY_H/2")
    p.rect("-BODY_W/2", "-BODY_L - GBOX_L", "BODY_W/2", "-GBOX_L")
    p.end_sketch()
    p.extrude("CanBody", "BODY_H", body_name="N20Envelope")

    p.sketch("GboxSk", plane="XY", offset="AXIS_Z - GBOX_H/2")
    p.rect("-GBOX_W/2", "-GBOX_L", "GBOX_W/2", "0 mm")
    p.end_sketch()
    p.extrude("GboxBody", "GBOX_H", operation="join")

    # XZ plane: sketch x = +X, sketch y = -Z, normal = +Y
    p.sketch("ShaftSk", plane="XZ", offset="0 mm")
    p.circle("0 mm", "-AXIS_Z", "SHAFT_D")
    p.end_sketch()
    p.extrude("ShaftBody", "SHAFT_L", operation="join")

    p.assign_material("N20Envelope", "Steel")
    p.appearance("N20Envelope", "#94a3b8", metallic=0.82, roughness=0.25)
    p.metadata("C1-03", "Generic N20 Geared Motor Clearance Envelope (Reference Only — Do Not Print)")
    return p, ([-6.0, -31.0, 5.5], [6.0, 8.0, 17.5])


def make_wheel_hub_adapter() -> tuple[PartScript, tuple]:
    p = PartScript("wheel_hub_adapter")
    p.param("FLANGE_D", "30 mm", "Hub flange outer diameter", favorite=True)
    p.param("FLANGE_H", "9 mm", "Hub flange height")
    p.param("BOSS_D", "14 mm", "Locating boss outer diameter")
    p.param("HUB_H", "10 mm", "Total hub adapter height")
    p.param("SHAFT_BORE", "3.25 mm", "Prototype shaft clearance bore", favorite=True)
    p.param("BOLT_R", "9 mm", "Axial wheel bolt circle radius")
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.param("NUT_AF", "5.7 mm", "M3 captured hex nut across-flats pocket")
    p.param("NUT_H", "2.7 mm", "M3 captured hex nut pocket depth")
    p.param("SET_Z", "4.5 mm", "Radial grub screw height")
    p.material("PETG", 1.27, "#d97706", metallic=0.12, roughness=0.34)

    # 1. Flange ring + Boss ring
    p.sketch("FlangeSk", plane="XY")
    p.circle("0 mm", "0 mm", "FLANGE_D")
    p.circle("0 mm", "0 mm", "SHAFT_BORE")
    p.end_sketch()
    p.extrude("FlangeExt", "FLANGE_H", body_name="WheelHub")

    p.sketch("BossSk", plane="XY")
    p.circle("0 mm", "0 mm", "BOSS_D")
    p.circle("0 mm", "0 mm", "SHAFT_BORE")
    p.end_sketch()
    p.extrude("BossExt", "HUB_H", operation="join")

    # 2. Three axial M3 bolt holes & inboard hex nut pockets at 90, 210, 330 deg
    p.sketch("AxialHoleSk", plane="XY", offset="FLANGE_H")
    p.circle("0 mm", "BOLT_R", "M3_D")
    p.end_sketch()
    p.extrude("AxialHole1", "FLANGE_H + 1 mm", operation="cut", direction="negative")
    p.circular_pattern("AxialHolePat", ["AxialHole1"], count=3, axis="Z")

    p.sketch("AxialNutSk", plane="XY")
    p.hex_af("0 mm", "BOLT_R", "NUT_AF", flat_horizontal=True, first_line_id="l1")
    p.end_sketch()
    p.extrude("AxialNut1", "NUT_H", operation="cut")
    p.circular_pattern("AxialNutPat", ["AxialNut1"], count=3, axis="Z")

    # 3. Radial M3 grub screw bore & top-loaded captured nut pocket in 30-deg free sector
    c30, s30 = math.cos(math.radians(30)), math.sin(math.radians(30))
    radial_plane = {
        "origin": [0.0, 0.0, 4.5],
        "x_dir": [-s30, c30, 0.0],
        "y_dir": [0.0, 0.0, 1.0],
    }
    p.sketch("RadialBoreSk", plane=radial_plane)
    p.circle("0 mm", "0 mm", "M3_D")
    p.end_sketch()
    p.extrude("RadialBoreCut", "FLANGE_D/2 + 1 mm", operation="cut")

    nut_plane = {
        "origin": [8.0 * c30, 8.0 * s30, 4.5],
        "x_dir": [-s30, c30, 0.0],
        "y_dir": [0.0, 0.0, 1.0],
    }
    # Combined hex pocket + open top insertion chimney up through Z=9 flange face
    # Across corners half-width = (5.7 / sqrt(3)) = 3.2909 mm; flats at y = +-2.85 mm
    hw = round(5.7 / math.sqrt(3), 4)
    p.sketch("RadialNutSlotSk", plane=nut_plane)
    p.closed_poly([
        (f"-{hw} mm", "0 mm"),
        (f"-{round(hw/2, 4)} mm", "-NUT_AF/2"),
        (f"{round(hw/2, 4)} mm", "-NUT_AF/2"),
        (f"{hw} mm", "0 mm"),
        (f"{hw} mm", "5.5 mm"),
        (f"-{hw} mm", "5.5 mm"),
    ])
    p.end_sketch()
    p.extrude("RadialNutSlotCut", "NUT_H", operation="cut")

    p.assign_material("WheelHub", "PETG")
    p.print_face("WheelHub", [11, 0, 0])
    p.metadata("C1-04", "Cute N20 Connected Wheel Hub Adapter with 30-deg Radial M3 Lock")
    return p, ([-15.0, -15.0, 0.0], [15.0, 15.0, 10.0])


def make_wheel() -> tuple[PartScript, tuple]:
    p = PartScript("wheel")
    p.param("WHEEL_D", "45 mm", "Nominal wheel outer diameter", favorite=True)
    p.param("WHEEL_W", "14 mm", "Wheel axial width", favorite=True)
    p.param("POCKET_CLR", "0.4 mm", "Diametral hub fit clearance")
    p.param("FLANGE_D", "30 mm", "Mating hub flange diameter")
    p.param("FLANGE_H", "9 mm", "Mating hub flange depth")
    p.param("BOSS_D", "14 mm", "Mating hub sleeve diameter")
    p.param("BOSS_H", "10.2 mm", "Mating hub sleeve pocket depth")
    p.param("WHEEL_BORE", "3.4 mm", "Central clearance bore")
    p.param("BOLT_R", "9 mm", "Axial M3 bolt circle radius")
    p.param("M3_D", "3.4 mm", "M3 bolt hole diameter")
    p.param("DRIVER_D", "4.4 mm", "Radial Allen-driver window diameter")
    p.material("TPU_PETG", 1.24, "#1e293b", metallic=0.06, roughness=0.78)

    p.sketch("WheelDiscSk", plane="XY")
    p.circle("0 mm", "0 mm", "WHEEL_D")
    p.circle("0 mm", "0 mm", "WHEEL_BORE")
    p.end_sketch()
    p.extrude("WheelDiscExt", "WHEEL_W", body_name="Wheel")

    # Stepped inboard hub pockets
    p.sketch("FlangePocketSk", plane="XY")
    p.circle("0 mm", "0 mm", "FLANGE_D + POCKET_CLR")
    p.end_sketch()
    p.extrude("FlangePocketCut", "FLANGE_H", operation="cut")

    p.sketch("BossPocketSk", plane="XY")
    p.circle("0 mm", "0 mm", "BOSS_D + POCKET_CLR")
    p.end_sketch()
    p.extrude("BossPocketCut", "BOSS_H", operation="cut")

    # 3x M3 axial bolt holes at 90, 210, 330 deg
    p.sketch("WheelBoltSk", plane="XY", offset="WHEEL_W")
    p.circle("0 mm", "BOLT_R", "M3_D")
    p.end_sketch()
    p.extrude("WheelBolt1", "WHEEL_W + 1 mm", operation="cut", direction="negative")
    p.circular_pattern("WheelBoltPat", ["WheelBolt1"], count=3, axis="Z")

    # 12x tread grooves rotated to 15 deg start so 0/90/180/270 have full Ø45.000 mm tyre contact
    c15, s15 = math.cos(math.radians(15)), math.sin(math.radians(15))
    ux, uy = -s15, c15
    cx, cy = 21.0 * c15, 21.0 * s15
    pts = [
        (round(cx - 1.5 * c15 - 1.5 * ux, 5), round(cy - 1.5 * s15 - 1.5 * uy, 5)),
        (round(cx + 2.5 * c15 - 1.5 * ux, 5), round(cy + 2.5 * s15 - 1.5 * uy, 5)),
        (round(cx + 2.5 * c15 + 1.5 * ux, 5), round(cy + 2.5 * s15 + 1.5 * uy, 5)),
        (round(cx - 1.5 * c15 + 1.5 * ux, 5), round(cy - 1.5 * s15 + 1.5 * uy, 5)),
    ]
    p.sketch("TreadGrooveSk", plane="XY")
    p.closed_poly([(f"{x} mm", f"{y} mm") for x, y in pts])
    p.end_sketch()
    p.extrude("TreadGroove1", "WHEEL_W", operation="cut")
    p.circular_pattern("TreadGroovePat", ["TreadGroove1"], count=12, axis="Z")

    # Radial Allen-driver access window at 30 deg, Z = 4.5 mm
    c30, s30 = math.cos(math.radians(30)), math.sin(math.radians(30))
    radial_plane = {
        "origin": [0.0, 0.0, 4.5],
        "x_dir": [-s30, c30, 0.0],
        "y_dir": [0.0, 0.0, 1.0],
    }
    p.sketch("DriverWinSk", plane=radial_plane)
    p.circle("0 mm", "0 mm", "DRIVER_D")
    p.end_sketch()
    p.extrude("DriverWinCut", "WHEEL_D/2 + 2 mm", operation="cut")

    p.assign_material("Wheel", "TPU_PETG")
    # Mark outboard flat disk Z = 14 so exported STL automatically flips pocket-up onto Z = 0!
    p.print_face("Wheel", [18, 0, 14])
    p.metadata("C1-05", "Cute N20 45x14 mm 12-Lug Grooved Wheel")
    return p, ([-22.5, -22.5, 0.0], [22.5, 22.5, 14.0])


def make_battery_tray() -> tuple[PartScript, tuple]:
    p = PartScript("battery_tray")
    p.param("BATT_L", "62 mm", "Clear internal battery cavity length", favorite=True)
    p.param("BATT_W", "32 mm", "Clear internal battery cavity width", favorite=True)
    p.param("WALL", "5 mm", "Sidewall thickness")
    p.param("FLOOR_T", "2.4 mm", "Solid tray floor thickness")
    p.param("RIM_H", "7 mm", "Overall tray height", favorite=True)
    p.param("TAB_X", "40 mm", "External M3 mounting ear X")
    p.param("TAB_Y", "10 mm", "External M3 mounting ear Y")
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.material("PETG", 1.27, "#ea580c", metallic=0.08, roughness=0.38)

    p.sketch("TrayOuterSk", plane="XY")
    p.rounded_rect("-(BATT_L + 2*WALL)/2", "-(BATT_W + 2*WALL)/2",
                   "(BATT_L + 2*WALL)/2", "(BATT_W + 2*WALL)/2", "4 mm")
    p.end_sketch()
    p.extrude("TrayBodyExt", "RIM_H", body_name="BatteryTray")

    # External mounting tabs (joined into tray wall, drilled outside battery cavity)
    p.sketch("TrayTabsSk", plane="XY")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*TAB_X", f"({sy})*TAB_Y", "10 mm")
            p.rect(f"({sx})*32 mm", f"({sy})*TAB_Y - 5 mm", f"({sx})*TAB_X", f"({sy})*TAB_Y + 5 mm")
    p.end_sketch()
    p.extrude("TrayTabsExt", "FLOOR_T", operation="join")

    # Open-top battery pocket above solid floor
    p.sketch("TrayCavitySk", plane="XY", offset="FLOOR_T")
    p.rect("-BATT_L/2", "-BATT_W/2", "BATT_L/2", "BATT_W/2")
    p.end_sketch()
    p.extrude("TrayCavityCut", "RIM_H", operation="cut")

    # M3 holes + aligned strap slots
    p.sketch("TrayHolesSk", plane="XY")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*TAB_X", f"({sy})*TAB_Y", "M3_D")
            p.center_rect(f"({sx})*20 mm", f"({sy})*17 mm", "8 mm", "4.4 mm")
    p.end_sketch()
    p.extrude("TrayHolesCut", "RIM_H + 1 mm", operation="cut")

    p.assign_material("BatteryTray", "PETG")
    p.print_face("BatteryTray", [0, 0, 0])
    p.metadata("C1-06", "Cute N20 Lower Battery Tray with Solid Floor & External Tabs")
    return p, ([-45.0, -21.0, 0.0], [45.0, 21.0, 7.0])


def make_standoff() -> tuple[PartScript, tuple]:
    p = PartScript("standoff")
    p.param("STAND_D", "8 mm", "Standoff outer diameter", favorite=True)
    p.param("STAND_H", "34 mm", "Standoff height (DECK_Z - BASE_T)", favorite=True)
    p.param("M3_D", "3.4 mm", "M3 axial through-bore")

    p.sketch("StandoffRingSk", plane="XY")
    p.circle("0 mm", "0 mm", "STAND_D")
    p.circle("0 mm", "0 mm", "M3_D")
    p.end_sketch()
    p.extrude("StandoffExt", "STAND_H", body_name="Standoff")

    p.assign_material("Standoff", "Nylon")
    p.appearance("Standoff", "#a16207", metallic=0.2, roughness=0.4)
    p.print_face("Standoff", [2.8, 0, 0])
    p.metadata("C1-07", "Cute N20 34 mm Upper Deck Standoff Spacer (Qty 4)")
    return p, ([-4.0, -4.0, 0.0], [4.0, 4.0, 34.0])


def make_top_deck() -> tuple[PartScript, tuple]:
    p = PartScript("top_deck")
    p.param("DECK_L", "120 mm", "Upper electronics deck length", favorite=True)
    p.param("DECK_W", "98 mm", "Widened upper deck width (zero USB-C overhang)", favorite=True)
    p.param("DECK_T", "3 mm", "Upper deck thickness", favorite=True)
    p.param("CORNER_R", "5 mm", "Deck corner fillet radius")
    p.param("M3_D", "3.4 mm", "M3 clearance hole diameter")
    p.param("M25_D", "2.9 mm", "M2.5 clearance hole for optional Pi Zero 2 W expansion")
    p.material("PETG", 1.27, "#facc15", metallic=0.08, roughness=0.35)

    p.sketch("DeckProfileSk", plane="XY")
    p.rounded_rect("-DECK_L/2", "-DECK_W/2", "DECK_L/2", "DECK_W/2", "CORNER_R")
    # Through-deck harness aperture
    p.center_rect("-28 mm", "0 mm", "14 mm", "24 mm")
    # 4x Standoff M3 holes (+-50, +-14) — front two also shared by camera_mount
    for sx in (-50, 50):
        for sy in (-14, 14):
            p.circle(f"{sx} mm", f"{sy} mm", "M3_D")
    # 2x Additional camera_mount rear M3 holes (-48 + 8 = -40, +-10)
    for sy in (-10, 10):
        p.circle("-40 mm", f"{sy} mm", "M3_D")
    # 4x ESP32 carrier M3 holes (16 +- 23 -> -7, +39; +-10)
    for ex in (-7, 39):
        for ey in (-10, 10):
            p.circle(f"{ex} mm", f"{ey} mm", "M3_D")
    # 2x Rear-right USB-C 2S charger cradle M3 holes (27, 28.5), (51, 28.5)
    # + 2x Symmetrical rear-left DRV8833 driver / regulator M3 holes (27, -28.5), (51, -28.5)
    for cx in (27, 51):
        for cy in (-28.5, 28.5):
            p.circle(f"{cx} mm", f"{cy} mm", "M3_D")
    # 4x Optional Raspberry Pi Zero 2 W (58 x 23 mm) M2.5 expansion holes in open left bay
    for px in (-22, 36):
        for py in (-43.5, -20.5):
            p.circle(f"{px} mm", f"{py} mm", "M25_D")
    p.end_sketch()
    p.extrude("DeckExt", "DECK_T", body_name="TopDeck")

    p.assign_material("TopDeck", "PETG")
    p.print_face("TopDeck", [0, 0, 0])
    p.metadata("C1-08", "Cute N20 Upper Electronics & Expansion Deck (120x98x3 mm)")
    return p, ([-60.0, -49.0, 0.0], [60.0, 49.0, 3.0])


def make_esp32_tray() -> tuple[PartScript, tuple]:
    p = PartScript("esp32_tray")
    p.param("TRAY_L", "58 mm", "ESP32 carrier length", favorite=True)
    p.param("TRAY_W", "32 mm", "ESP32 carrier width", favorite=True)
    p.param("TRAY_T", "3 mm", "Carrier plate thickness")
    p.param("M3_D", "3.4 mm", "M3 mounting hole diameter")
    p.material("PETG", 1.27, "#f97316", metallic=0.08, roughness=0.38)

    p.sketch("EspTraySk", plane="XY")
    p.rounded_rect("-TRAY_L/2", "-TRAY_W/2", "TRAY_L/2", "TRAY_W/2", "4 mm")
    for x in (-23, 23):
        for y in (-10, 10):
            p.circle(f"{x} mm", f"{y} mm", "M3_D")
    for y in (-12, 12):
        p.center_rect("0 mm", f"{y} mm", "18 mm", "2.6 mm")
    p.end_sketch()
    p.extrude("EspTrayExt", "TRAY_T", body_name="Esp32Tray")

    p.assign_material("Esp32Tray", "PETG")
    p.print_face("Esp32Tray", [0, 0, 0])
    p.metadata("C1-09", "Cute N20 ESP32-S3 Generic Controller Carrier")
    return p, ([-29.0, -16.0, 0.0], [29.0, 16.0, 3.0])


def make_camera_mount() -> tuple[PartScript, tuple]:
    p = PartScript("camera_mount")
    p.param("BASE_L", "24 mm", "Camera foot length along X", favorite=True)
    p.param("BASE_W", "36 mm", "Camera carrier width along Y", favorite=True)
    p.param("WALL_T", "3 mm", "Plate and upright wall thickness")
    p.param("UPRIGHT_H", "26 mm", "Upright camera wall height", favorite=True)
    p.param("M3_D", "3.4 mm", "M3 deck mounting hole diameter")
    p.material("PETG", 1.27, "#f97316", metallic=0.08, roughness=0.38)

    p.sketch("CamBaseSk", plane="XY")
    p.rounded_rect("-BASE_L/2", "-BASE_W/2", "BASE_L/2", "BASE_W/2", "2 mm")
    for x, y in ((-2, -14), (-2, 14), (8, -10), (8, 10)):
        p.circle(f"{x} mm", f"{y} mm", "M3_D")
    p.end_sketch()
    p.extrude("CamBaseExt", "WALL_T", body_name="CameraMount")

    # Upright wall at X = -12..-9
    p.sketch("CamWallSk", plane="XY")
    p.rect("-BASE_L/2", "-BASE_W/2", "-BASE_L/2 + WALL_T", "BASE_W/2")
    p.end_sketch()
    p.extrude("CamWallExt", "UPRIGHT_H", operation="join")

    # Dual stiffening gussets on XZ plane (sketch x = +X, sketch y = -Z, normal = +Y)
    for y_off, idx in (("-5 mm", 1), ("2 mm", 2)):
        p.sketch(f"CamGussetSk{idx}", plane="XZ", offset=y_off)
        p.closed_poly([
            ("-BASE_L/2 + WALL_T", "-WALL_T"),
            ("-BASE_L/2 + WALL_T + 7 mm", "-WALL_T"),
            ("-BASE_L/2 + WALL_T", "-WALL_T - 7 mm"),
        ])
        p.end_sketch()
        p.extrude(f"CamGussetExt{idx}", "3 mm", operation="join")

    # Lens aperture (20 x 12 mm) & tie slots on YZ plane (sketch x = +Y, sketch y = +Z, normal = +X)
    p.sketch("CamApertureSk", plane="YZ", offset="-BASE_L/2 - 1 mm")
    p.rect("-10 mm", "10 mm", "10 mm", "22 mm")
    p.rect("-15.3 mm", "9 mm", "-12.7 mm", "23 mm")
    p.rect("12.7 mm", "9 mm", "15.3 mm", "23 mm")
    p.end_sketch()
    p.extrude("CamApertureCut", "WALL_T + 2 mm", operation="cut")

    p.assign_material("CameraMount", "PETG")
    # Print flat on front upright face X = -12 to eliminate lens-window bridge!
    p.print_face("CameraMount", [-12, 0, 5])
    p.metadata("C1-10", "Cute N20 Forward Upright Camera Carrier")
    return p, ([-12.0, -18.0, 0.0], [12.0, 18.0, 26.0])


def make_tof_sensor_bar() -> tuple[PartScript, tuple]:
    p = PartScript("tof_sensor_bar")
    p.param("BAR_W", "90 mm", "ToF beam width along Y", favorite=True)
    p.param("BAR_T", "4 mm", "Beam & foot thickness")
    p.param("BAR_Z0", "4 mm", "Raised beam underside Z")
    p.param("BAR_H", "26 mm", "Beam vertical height", favorite=True)
    p.param("OPTIC_D", "8 mm", "ToF optical aperture diameter", favorite=True)
    p.param("M3_D", "3.4 mm", "M3 mounting hole diameter")
    p.material("PETG", 1.27, "#ea580c", metallic=0.08, roughness=0.38)

    # Mounting feet (X = -2..15, Y = +-12 +- 5, Z = 0..4) + overlap column up into beam
    p.sketch("TofFeetSk", plane="XY")
    for sy in (-12, 12):
        p.rect("-2 mm", f"{sy - 5} mm", "15 mm", f"{sy + 5} mm")
    p.end_sketch()
    p.extrude("TofFeetExt", "BAR_T", body_name="TofSensorBar")

    # Raised beam (X = -2..2, Y = -45..45, pill-rounded ends R = 1.99 mm, Z = 4..30)
    # Note: SolidCraft rounded_rect requires radius < half shorter side (2.0 mm), so 1.95 mm + 0.05 flat
    p.sketch("TofBeamSk", plane="XY", offset="BAR_Z0")
    p.rounded_rect("-2 mm", "-BAR_W/2", "2 mm", "BAR_W/2", "1.95 mm")
    p.end_sketch()
    p.extrude("TofBeamExt", "BAR_H", operation="join")

    # Foot M3 holes
    p.sketch("TofFootHoleSk", plane="XY", offset="BAR_T")
    for sy in (-12, 12):
        p.circle("11 mm", f"{sy} mm", "M3_D")
    p.end_sketch()
    p.extrude("TofFootHoleCut", "BAR_T + 1 mm", operation="cut", direction="negative")

    # 3x Ø8 mm forward optical apertures & 6x tie slots on YZ plane
    p.sketch("TofOpticSk", plane="YZ", offset="-3 mm")
    for yc in (-32, 0, 32):
        p.circle(f"{yc} mm", "22 mm", "OPTIC_D")
        p.rect(f"{yc - 8.5} mm", "16 mm", f"{yc - 5.9} mm", "28 mm")
        p.rect(f"{yc + 5.9} mm", "16 mm", f"{yc + 8.5} mm", "28 mm")
    p.end_sketch()
    p.extrude("TofOpticCut", "6 mm", operation="cut")

    p.assign_material("TofSensorBar", "PETG")
    p.print_face("TofSensorBar", [-2, 0, 12])
    p.metadata("C1-11", "Cute N20 Forward 3-Position VL53L0X ToF Sensor Carrier")
    return p, ([-2.0, -45.0, 0.0], [15.0, 45.0, 30.0])


def make_front_bumper() -> tuple[PartScript, tuple]:
    p = PartScript("front_bumper")
    p.param("BUMP_W", "110 mm", "Front bumper span along Y", favorite=True)
    p.param("BUMP_T", "4 mm", "Bumper wall thickness")
    p.param("BUMP_H", "16 mm", "Bumper wall height", favorite=True)
    p.param("FOOT_L", "28 mm", "Central mounting tongue length")
    p.param("FOOT_W", "12 mm", "Central mounting tongue width")
    p.param("FOOT_T", "3 mm", "Central mounting tongue thickness")
    p.param("M3_D", "3.4 mm", "M3 mounting hole diameter")
    p.material("TPU_95A", 1.21, "#eab308", metallic=0.05, roughness=0.55)

    p.sketch("BumperWallSk", plane="XY")
    p.rounded_rect("-2 mm", "-BUMP_W/2", "2 mm", "BUMP_W/2", "1.95 mm")
    p.end_sketch()
    p.extrude("BumperWallExt", "BUMP_H", body_name="FrontBumper")

    p.sketch("BumperFootSk", plane="XY")
    p.rect("0 mm", "-FOOT_W/2", "FOOT_L", "FOOT_W/2")
    p.end_sketch()
    p.extrude("BumperFootExt", "FOOT_T", operation="join")

    p.sketch("BumperHolesSk", plane="XY", offset="FOOT_T")
    p.circle("16 mm", "0 mm", "M3_D")
    p.circle("24 mm", "0 mm", "M3_D")
    p.end_sketch()
    p.extrude("BumperHolesCut", "FOOT_T + 1 mm", operation="cut", direction="negative")

    p.assign_material("FrontBumper", "TPU_95A")
    p.print_face("FrontBumper", [10, 0, 0])
    p.metadata("C1-12", "Cute N20 Front Impact Bumper")
    return p, ([-2.0, -55.0, 0.0], [28.0, 55.0, 16.0])


def make_usb_c_charger_mount() -> tuple[PartScript, tuple]:
    p = PartScript("usb_c_charger_mount")
    p.param("PCB_L", "39 mm", "SoBotz SBTZ00017 PCB length", favorite=True)
    p.param("PCB_W", "18 mm", "SoBotz SBTZ00017 PCB width", favorite=True)
    p.param("CLR", "0.5 mm", "Per-edge PCB clearance")
    p.param("WALL", "2.4 mm", "Cradle wall thickness")
    p.param("FLOOR_T", "3 mm", "Cradle floor thickness")
    p.param("SEAT_Z", "7 mm", "PCB underside seat Z")
    p.param("PANEL_H", "17 mm", "End guard height", favorite=True)
    p.param("PORT_W", "14 mm", "Open-top USB-C rear notch width")
    p.param("PORT_Z0", "5 mm", "USB-C notch lower sill Z")
    p.param("M3_D", "3.4 mm", "M3 deck mounting hole diameter")
    p.material("PETG", 1.27, "#0284c7", metallic=0.1, roughness=0.35)

    # Outer floor: (39+1+4.8)=44.8 x (18+1+4.8+6)=29.8 x 3 mm
    p.sketch("ChargerFloorSk", plane="XY")
    p.rounded_rect("-(PCB_L + 2*CLR + 2*WALL)/2", "-(PCB_W + 2*CLR + 2*WALL + 6 mm)/2",
                   "(PCB_L + 2*CLR + 2*WALL)/2", "(PCB_W + 2*CLR + 2*WALL + 6 mm)/2", "1 mm")
    p.end_sketch()
    p.extrude("ChargerFloorExt", "FLOOR_T", body_name="UsbChargerMount")

    # Edge seats (Z = 3..7): inner edge at +-8.5 mm, outer edge at +-(9.5 + 2.4) = +-11.9 mm
    p.sketch("ChargerSeatSk", plane="XY", offset="FLOOR_T")
    p.rect("-(PCB_L + 2*CLR)/2", "PCB_W/2 - 0.5 mm", "(PCB_L + 2*CLR)/2", "PCB_W/2 + CLR + WALL")
    p.rect("-(PCB_L + 2*CLR)/2", "-(PCB_W/2 + CLR + WALL)", "(PCB_L + 2*CLR)/2", "-(PCB_W/2 - 0.5 mm)")
    p.end_sketch()
    p.extrude("ChargerSeatExt", "SEAT_Z - FLOOR_T", operation="join")

    # Outer PCB side rails (Z = 3..8.6)
    p.sketch("ChargerRailsSk", plane="XY", offset="FLOOR_T")
    p.rect("-(PCB_L + 2*CLR)/2", "PCB_W/2 + CLR", "(PCB_L + 2*CLR)/2", "PCB_W/2 + CLR + WALL")
    p.rect("-(PCB_L + 2*CLR)/2", "-(PCB_W/2 + CLR + WALL)", "(PCB_L + 2*CLR)/2", "-(PCB_W/2 + CLR)")
    p.end_sketch()
    p.extrude("ChargerRailsExt", "SEAT_Z + 1.6 mm - FLOOR_T", operation="join")

    # Front stop & rear USB-C guard walls (Z = 3..17)
    p.sketch("ChargerGuardsSk", plane="XY", offset="FLOOR_T")
    p.rect("-(PCB_L + 2*CLR)/2 - WALL", "-(PCB_W/2 + CLR + WALL)", "-(PCB_L + 2*CLR)/2", "PCB_W/2 + CLR + WALL")
    p.rect("(PCB_L + 2*CLR)/2", "-(PCB_W/2 + CLR + WALL)", "(PCB_L + 2*CLR)/2 + WALL", "PCB_W/2 + CLR + WALL")
    p.end_sketch()
    p.extrude("ChargerGuardsExt", "PANEL_H - FLOOR_T", operation="join")

    # 2x M3 deck mounting holes & 4x floor tie slots
    p.sketch("ChargerHolesSk", plane="XY")
    p.circle("-12 mm", "-4 mm", "M3_D")
    p.circle("12 mm", "-4 mm", "M3_D")
    for tx in (-6, 6):
        for sy in ("-1", "1"):
            p.center_rect(f"{tx} mm", f"({sy})*(PCB_W/2 + CLR + WALL + 1 mm)", "2.8 mm", "1.4 mm")
    p.end_sketch()
    p.extrude("ChargerHolesCut", "PANEL_H + 1 mm", operation="cut")

    # Under-floor tie channels (Z = 0..1.4, Y = -13.6..+13.6)
    p.sketch("UnderTieSk", plane="XY")
    for tx in (-6, 6):
        p.rect(f"{tx - 1.4} mm", "-(PCB_W + 2*CLR + 2*WALL + 6 mm)/2 + 1.3 mm",
               f"{tx + 1.4} mm", "(PCB_W + 2*CLR + 2*WALL + 6 mm)/2 - 1.3 mm")
    p.end_sketch()
    p.extrude("UnderTieCut", "1.4 mm", operation="cut")

    # Open-top front wire exit (-X) and rear USB-C plug notch (+X)
    p.sketch("FrontWireExitSk", plane="XY", offset="FLOOR_T")
    p.rect("-(PCB_L + 2*CLR)/2 - WALL - 0.5 mm", "-5 mm", "-(PCB_L + 2*CLR)/2 + 0.5 mm", "5 mm")
    p.end_sketch()
    p.extrude("FrontWireExitCut", "PANEL_H", operation="cut")

    p.sketch("RearPortNotchSk", plane="XY", offset="PORT_Z0")
    p.rect("(PCB_L + 2*CLR)/2 - 0.5 mm", "-PORT_W/2", "(PCB_L + 2*CLR)/2 + WALL + 0.5 mm", "PORT_W/2")
    p.end_sketch()
    p.extrude("RearPortNotchCut", "PANEL_H", operation="cut")

    p.assign_material("UsbChargerMount", "PETG")
    p.print_face("UsbChargerMount", [0, -10, 0])
    p.metadata("C1-13", "Cute N20 Rear-Right USB-C 2S Charger Cradle (SoBotz SBTZ00017)")
    return p, ([-22.4, -14.9, 0.0], [22.4, 14.9, 17.0])


def make_fit_coupon() -> tuple[PartScript, tuple]:
    p = PartScript("fit_coupon")
    p.param("COUPON_L", "60 mm", "Coupon length")
    p.param("COUPON_W", "20 mm", "Coupon width")
    p.param("COUPON_T", "5 mm", "Coupon thickness")
    p.material("PETG", 1.27, "#eab308", metallic=0.08, roughness=0.35)

    p.sketch("CouponSk", plane="XY")
    p.rounded_rect("-COUPON_L/2", "-COUPON_W/2", "COUPON_L/2", "COUPON_W/2", "2 mm")
    for i, d in enumerate((3.1, 3.2, 3.3, 3.4)):
        p.circle(f"{-22 + 12 * i} mm", "0 mm", f"{d} mm")
    p.circle("24 mm", "0 mm", "3.25 mm")
    p.end_sketch()
    p.extrude("CouponExt", "COUPON_T", body_name="FitCoupon")

    p.assign_material("FitCoupon", "PETG")
    p.print_face("FitCoupon", [0, 0, 0])
    p.metadata("C1-14", "Cute N20 Printer Hole & Shaft Fit Calibration Coupon")
    return p, ([-30.0, -10.0, 0.0], [30.0, 10.0, 5.0])


def build_assembly_and_validate(mcp: SolidCraftMCPSession, part_reports: list) -> dict:
    """
    Phase 6 & 7: Construct constrained Cute N20 SolidCraft Assembly (.scasm) with proper
    grounding, revolute wheel joints, differential motion links, rigid fasteners, exploded view,
    B-Rep interference check, 360-deg motion sweep check, stability check, exports & 8 GPU views.
    """
    parts_dir = OUT_ROOT / "parts"
    scripts_dir = OUT_ROOT / "scripts"
    step_dir = OUT_ROOT / "exports" / "step"
    stl_dir = OUT_ROOT / "exports" / "stl"
    renders_dir = OUT_ROOT / "renders"
    val_dir = OUT_ROOT / "validation"
    for d in (renders_dir, val_dir):
        d.mkdir(parents=True, exist_ok=True)

    cmds = []

    def add(command: str, **params):
        cmds.append({"command": command, "params": {k: v for k, v in params.items() if v is not None}})

    # 1. Insert base_plate at origin & ground it
    add("component.insert_design", path=str(parts_dir / "base_plate.scprt"), name="base_plate")

    # 2. 4x Motor mounts & 4x N20 motor envelopes (pure SO(3): +Y uses 0 deg, -Y uses 180 deg about Z)
    wheel_coords = [
        ("FL", -1, -1),
        ("RL", 1, -1),
        ("FR", -1, 1),
        ("RR", 1, 1),
    ]
    for idx, (tag, sx, sy) in enumerate(wheel_coords):
        ang = 0.0 if sy == 1 else 180.0
        mat = rot_z_matrix(ang, sx * 52.0, sy * 52.5, 4.0)
        add("component.insert_design", path=str(parts_dir / "n20_motor_mount.scprt"),
            reuse=(idx > 0), matrix=mat)
    for idx, (tag, sx, sy) in enumerate(wheel_coords):
        ang = 0.0 if sy == 1 else 180.0
        mat = rot_z_matrix(ang, sx * 52.0, sy * 52.5, 4.0)
        add("component.insert_design", path=str(parts_dir / "n20_motor_envelope.scprt"),
            reuse=(idx > 0), matrix=mat)

    # 3. 4x Wheel hub adapters & 4x Wheels (+Y uses rot_x(-90), -Y uses rot_x(+90))
    for idx, (tag, sx, sy) in enumerate(wheel_coords):
        rx = 90.0 if sy == -1 else -90.0
        mat = rot_x_matrix(rx, sx * 52.0, sy * 54.5, 15.5)
        add("component.insert_design", path=str(parts_dir / "wheel_hub_adapter.scprt"),
            reuse=(idx > 0), matrix=mat)
    for idx, (tag, sx, sy) in enumerate(wheel_coords):
        rx = 90.0 if sy == -1 else -90.0
        mat = rot_x_matrix(rx, sx * 52.0, sy * 54.5, 15.5)
        add("component.insert_design", path=str(parts_dir / "wheel.scprt"),
            reuse=(idx > 0), matrix=mat)

    # 4. Lower battery tray, 4x standoffs, upper deck, carriers, sensors, bumper, USB-C cradle
    add("component.insert_design", path=str(parts_dir / "battery_tray.scprt"), translate=[0.0, 0.0, 4.0])
    stand_pts = [(-50.0, -14.0), (-50.0, 14.0), (50.0, -14.0), (50.0, 14.0)]
    for idx, (sx, sy) in enumerate(stand_pts):
        add("component.insert_design", path=str(parts_dir / "standoff.scprt"),
            reuse=(idx > 0), translate=[sx, sy, 4.0])
    add("component.insert_design", path=str(parts_dir / "top_deck.scprt"), translate=[0.0, 0.0, 38.0])
    add("component.insert_design", path=str(parts_dir / "esp32_tray.scprt"), translate=[16.0, 0.0, 41.0])
    add("component.insert_design", path=str(parts_dir / "camera_mount.scprt"), translate=[-48.0, 0.0, 41.0])
    add("component.insert_design", path=str(parts_dir / "tof_sensor_bar.scprt"), translate=[-80.0, 0.0, 4.0])
    add("component.insert_design", path=str(parts_dir / "front_bumper.scprt"), translate=[-87.0, 0.0, 4.0])
    add("component.insert_design", path=str(parts_dir / "usb_c_charger_mount.scprt"), translate=[39.0, 32.5, 41.0])

    # 5. Ground main chassis & establish proper mechanical joints
    add("occurrence.ground", occurrence="base_plate:1", grounded=True)

    fixed_occurrences = [
        "base_plate:1",
        "n20_motor_mount:1", "n20_motor_mount:2", "n20_motor_mount:3", "n20_motor_mount:4",
        "n20_motor_envelope:1", "n20_motor_envelope:2", "n20_motor_envelope:3", "n20_motor_envelope:4",
        "battery_tray:1",
        "standoff:1", "standoff:2", "standoff:3", "standoff:4",
        "top_deck:1", "esp32_tray:1", "camera_mount:1", "tof_sensor_bar:1", "front_bumper:1",
        "usb_c_charger_mount:1",
    ]
    add("joint.rigid_group", occurrences=fixed_occurrences)

    # Revolute axle joints for all 4 wheel hubs on motor shafts, and rigid bolted joints wheel -> hub
    for i, (tag, sx, sy) in enumerate(wheel_coords, start=1):
        add(
            "joint.as_built",
            type="revolute",
            name=f"Axle_{tag}",
            a=f"n20_motor_envelope:{i}",
            b=f"wheel_hub_adapter:{i}",
            at={"occurrence": f"n20_motor_envelope:{i}", "point": [sx * 52.0, sy * 54.5, 15.5], "z": [0.0, float(sy), 0.0]},
        )
        add(
            "joint.as_built",
            type="rigid",
            name=f"WheelBolts_{tag}",
            a=f"wheel_hub_adapter:{i}",
            b=f"wheel:{i}",
        )

    # Differential-drive side couplings (rear wheel synchronized with front wheel on each side)
    add("joint.motion_link", a="Axle_FL", b="Axle_RL", ratio=1.0)
    add("joint.motion_link", a="Axle_FR", b="Axle_RR", ratio=1.0)

    # 6. Coaxial Exploded Assembly View stored natively in the .scasm file
    explode_moves = [
        {"occurrence": "base_plate:1", "translate": [0, 0, -24]},
        {"occurrence": "n20_motor_mount:1", "translate": [-10, -12, -14]},
        {"occurrence": "n20_motor_mount:2", "translate": [10, -12, -14]},
        {"occurrence": "n20_motor_mount:3", "translate": [-10, 12, -14]},
        {"occurrence": "n20_motor_mount:4", "translate": [10, 12, -14]},
        {"occurrence": "n20_motor_envelope:1", "translate": [-10, -12, 0]},
        {"occurrence": "n20_motor_envelope:2", "translate": [10, -12, 0]},
        {"occurrence": "n20_motor_envelope:3", "translate": [-10, 12, 0]},
        {"occurrence": "n20_motor_envelope:4", "translate": [10, 12, 0]},
        {"occurrence": "wheel_hub_adapter:1", "translate": [-10, -38, 0]},
        {"occurrence": "wheel_hub_adapter:2", "translate": [10, -38, 0]},
        {"occurrence": "wheel_hub_adapter:3", "translate": [-10, 38, 0]},
        {"occurrence": "wheel_hub_adapter:4", "translate": [10, 38, 0]},
        {"occurrence": "wheel:1", "translate": [-10, -68, 0]},
        {"occurrence": "wheel:2", "translate": [10, -68, 0]},
        {"occurrence": "wheel:3", "translate": [-10, 68, 0]},
        {"occurrence": "wheel:4", "translate": [10, 68, 0]},
        {"occurrence": "battery_tray:1", "translate": [0, 0, 8]},
        {"occurrence": "standoff:1", "translate": [-8, -6, 18]},
        {"occurrence": "standoff:2", "translate": [-8, 6, 18]},
        {"occurrence": "standoff:3", "translate": [8, -6, 18]},
        {"occurrence": "standoff:4", "translate": [8, 6, 18]},
        {"occurrence": "top_deck:1", "translate": [0, 0, 42]},
        {"occurrence": "esp32_tray:1", "translate": [0, 0, 74]},
        {"occurrence": "camera_mount:1", "translate": [-16, 0, 76]},
        {"occurrence": "tof_sensor_bar:1", "translate": [-28, 0, 10]},
        {"occurrence": "front_bumper:1", "translate": [-48, 0, 0]},
        {"occurrence": "usb_c_charger_mount:1", "translate": [14, 14, 74]},
    ]
    add("explode.create", name="Exploded Assembly", moves=explode_moves)
    add("document.metadata.set", values={
        "part_number": "C1-ASM-001",
        "description": "Cute N20 4WD Rover — Complete Constrained SolidCraft Assembly",
    })

    asm_script = scripts_dir / "cute_rover_assembly.json"
    asm_script.write_text(json.dumps({"commands": cmds}, indent=2) + "\n")

    mcp.execute("file.new", name="cute_rover_assembly")
    mcp.call_tool("batch", {"commands": cmds, "verbose": False, "report": True})

    # --- PHASE 7: NATIVE SOLIDCRAFT TECHNICAL VALIDATION ---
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
            {"point": [-52.0, -61.5, -7.0]},
            {"point": [52.0, -61.5, -7.0]},
            {"point": [-52.0, 61.5, -7.0]},
            {"point": [52.0, 61.5, -7.0]},
        ],
    )

    # Dynamic 360-deg wheel rotation collision study across all 4 wheels!
    mcp.execute(
        "motion.study",
        name="FullWheelTurn360",
        steps=24,
        keys=[
            {"joint": "Axle_FL", "points": [[0, 0], [24, 360]]},
            {"joint": "Axle_FR", "points": [[0, 0], [24, 360]]},
        ],
    )
    motion_int_res = mcp.execute(
        "motion.interference",
        study="FullWheelTurn360",
        occurrences=["wheel:1", "wheel:2", "wheel:3", "wheel:4"],
        against=[
            "base_plate:1",
            "n20_motor_mount:1", "n20_motor_mount:2", "n20_motor_mount:3", "n20_motor_mount:4",
            "top_deck:1", "front_bumper:1", "tof_sensor_bar:1", "usb_c_charger_mount:1",
        ],
        budget_s=60,
    )

    # Save native .scasm + .sc copy, export .step & .stl
    scasm_path = OUT_ROOT / "cute_rover_assembly.scasm"
    mcp.execute("file.save", path=str(scasm_path))
    mcp.execute("file.export", path=str(step_dir / "cute_rover_assembly.step"))
    mcp.execute("file.export", path=str(stl_dir / "cute_rover_assembly.stl"))

    # Parameter rebuild test on base_plate (sweep CHASSIS_L from 150 -> 160 mm)
    mcp.execute("doc.open", path=str(parts_dir / "base_plate.scprt"))
    param_check = mcp.call_tool("check_parameters", {"set": {"CHASSIS_L": "160 mm"}})

    # Assert critical validation gates
    assert interference_res["count"] == 0 and not interference_res["unchecked"], \
        f"Static interference failure: {interference_res}"
    assert not joints_res.get("conflicts") and not joints_res.get("floating"), \
        f"Kinematic joint issues: conflicts={joints_res.get('conflicts')}, floating={joints_res.get('floating')}"
    assert motion_int_res.get("clear") is True and not motion_int_res.get("truncated"), \
        f"Dynamic 360-deg wheel collision failure: {motion_int_res}"
    assert stability_res.get("stable") is True, f"Stability check failed: {stability_res}"
    assert not param_check.get("errors"), f"Parametric rebuild failed: {param_check}"

    # --- PHASE 8: HARDWARE-GPU 8-VIEW VISUAL RENDERS ---
    views = [
        ("01_isometric.png", "iso", None),
        ("02_front.png", "left", None),    # CAD Front is -X (SolidCraft 'left' views along +X from -X!)
        ("03_rear.png", "right", None),    # CAD Rear is +X
        ("04_left.png", "front", None),    # CAD Left is -Y
        ("05_right.png", "back", None),    # CAD Right is +Y
        ("06_top.png", "top", None),
    ]
    for fname, vname, sc in views:
        snapshot_cli(scasm_path, renders_dir / fname, view=vname, script_path=sc)

    # 07: Exploded assembly view
    exp_script = scripts_dir / "view_exploded.json"
    exp_script.write_text(json.dumps({"commands": [
        {"command": "explode.show", "params": {"view": "Exploded Assembly"}}
    ]}, indent=2) + "\n")
    snapshot_cli(scasm_path, renders_dir / "07_exploded.png", view="iso", script_path=exp_script)

    # 08: Internal component view (hides upper deck & top carriers cleanly)
    hide_prefixes = ("TopDeck", "Esp32Tray", "CameraMount", "UsbChargerMount")
    hide_bodies = [b["name"] for b in measure_res["bodies"] if b["name"].startswith(hide_prefixes)]
    int_script = scripts_dir / "view_internal.json"
    int_script.write_text(json.dumps({"commands": [
        {"command": "browser.visibility", "params": {
            "items": hide_bodies,
            "visible": False,
        }}
    ]}, indent=2) + "\n")
    snapshot_cli(scasm_path, renders_dir / "08_internal_components.png", view="iso", script_path=int_script)

    report = {
        "vehicle": "Car 1 — Cute N20 4WD Rover",
        "native_assembly": "cute_rover_assembly.scasm",
        "assembly_bounds_mm": {"min": asm_min, "max": asm_max, "extents": asm_ext},
        "total_bodies": measure_res["body_count"],
        "total_volume_mm3": round(measure_res["total"]["volume_mm3"], 2),
        "estimated_mass_g": round(mass_res.get("total", {}).get("mass_g", measure_res["total"]["mass_g"]), 2),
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
            "wheel_360_sweep_clear": motion_int_res.get("clear"),
            "pass": True,
        },
        "stability": {
            "stable": stability_res.get("stable"),
            "margin_mm": round(stability_res.get("margin_mm", 0.0), 3),
        },
        "parametric_rebuild_test": {
            "tested": "base_plate.scprt CHASSIS_L = 160 mm",
            "errors": param_check.get("errors", []),
            "pass": True,
        },
        "bom": bom_res,
        "parts": part_reports,
        "renders": sorted(p.name for p in renders_dir.glob("*.png")),
    }
    (val_dir / "validation_report.json").write_text(json.dumps(report, indent=2) + "\n")
    return report


def main():
    builders = [
        (make_base_plate, True),
        (make_n20_motor_mount, True),
        (make_n20_motor_envelope, False),
        (make_wheel_hub_adapter, True),
        (make_wheel, True),
        (make_battery_tray, True),
        (make_standoff, True),
        (make_top_deck, True),
        (make_esp32_tray, True),
        (make_camera_mount, True),
        (make_tof_sensor_bar, True),
        (make_front_bumper, True),
        (make_usb_c_charger_mount, True),
        (make_fit_coupon, True),
    ]
    with SolidCraftMCPSession() as mcp:
        part_reports = []
        for fn, printable in builders:
            part, expected_bbox = fn()
            rep = mcp.build_and_verify_part(part, OUT_ROOT, expected_bbox, printable=printable)
            part_reports.append(rep)
            print(f"[Car 1 Part OK] {rep['part']}: extents={rep['extents_mm']} mm, sketches={rep['sketch_count']} (all dof=0), features={rep['feature_count']}, print_face={rep['print_face']}", flush=True)

        asm_rep = build_assembly_and_validate(mcp, part_reports)
        print(f"[Car 1 Assembly OK] extents={asm_rep['assembly_bounds_mm']['extents']} mm, bodies={asm_rep['total_bodies']}, interferences={asm_rep['static_interference']['count']}, wheel_360_clear={asm_rep['kinematics']['wheel_360_sweep_clear']}, mass={asm_rep['estimated_mass_g']} g")


if __name__ == "__main__":
    main()
