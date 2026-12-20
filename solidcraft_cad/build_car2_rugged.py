#!/usr/bin/env python3
"""
Phase 4, 6, 7 & 8 — Complete Native Parametric SolidCraft Rebuild of Car 2 (Rugged 37D 4WD Rover).
Builds 18 editable .scprt parts (constrained dof=0 sketches, named parameters, feature timelines),
links 36 occurrences into a constrained .scasm mechanical assembly with grounded aluminium frame,
revolute wheel joints, differential motion links, rigid fasteners, and a coaxial exploded view,
runs full SMLib B-Rep interference & 360° wheel sweep checks, exports STEP + print-oriented STL,
and renders all 8 required views on hardware Vulkan GPU.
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

OUT_ROOT = Path("/home/kesava/Repo/robocar/solidcraft_cad/02_Rugged_37D_Future_Proof")


def make_side_rail() -> tuple[PartScript, tuple]:
    p = PartScript("side_rail")
    p.param("RAIL_L", "330 mm", "Longitudinal aluminium rail length", favorite=True)
    p.param("RAIL_W", "24 mm", "Rail profile width", favorite=True)
    p.param("RAIL_H", "24 mm", "Rail profile height", favorite=True)
    p.param("WHEEL_X", "115 mm", "Front/rear axle X offset (wheelbase = 230 mm)", favorite=True)
    p.param("SHAFT_Z", "26 mm", "Motor shaft height above rail underside")
    p.param("POCKET_D", "39 mm", "37D motor semicircular clearance pocket diameter")
    p.param("CROSS_X", "66 mm", "Crossmember X center offset")
    p.param("M4_D", "4.4 mm", "M4 clearance bore")

    p.sketch("RailPlanSk", plane="XY")
    p.rounded_rect("-RAIL_L/2", "-RAIL_W/2", "RAIL_L/2", "RAIL_W/2", "3 mm")
    # 4x vertical M4 holes for motor mount top ears (+-115 +- 28)
    for sx in ("-1", "1"):
        for dx in (-28, 28):
            p.circle(f"({sx})*WHEEL_X + ({dx} mm)", "0 mm", "M4_D")
        # 4x vertical M4 holes for front/rear bumper top tabs (+-158, +-6)
        for dy in (-6, 6):
            p.circle(f"({sx})*(RAIL_L/2 - 7 mm)", f"{dy} mm", "M4_D")
    p.end_sketch()
    p.extrude("RailBaseExt", "RAIL_H", body_name="SideRail")

    # XZ plane: sketch x = +X, sketch y = -Z, normal = +Y
    # Semicircular motor pockets at X = +-115, Z = 26 (leaves 6.5 mm continuous bottom web)
    p.sketch("MotorPocketsSk", plane="XZ", offset="-RAIL_W/2 - 1 mm")
    p.circle("-WHEEL_X", "-SHAFT_Z", "POCKET_D")
    p.circle("WHEEL_X", "-SHAFT_Z", "POCKET_D")
    p.end_sketch()
    p.extrude("MotorPocketsCut", "RAIL_W + 2 mm", operation="cut")

    # 10x horizontal M4 through-holes at Z = 12 (motor faceplate, crossmember joints, side panel)
    p.sketch("SideBoltsSk", plane="XZ", offset="-RAIL_W/2 - 1 mm")
    for x_expr in (
        "-WHEEL_X - 22 mm", "-WHEEL_X + 22 mm",
        "WHEEL_X - 22 mm", "WHEEL_X + 22 mm",
        "-CROSS_X - 6 mm", "-CROSS_X + 6 mm",
        "CROSS_X - 6 mm", "CROSS_X + 6 mm",
        "-40 mm", "40 mm",
    ):
        p.circle(x_expr, "-RAIL_H/2", "M4_D")
    p.end_sketch()
    p.extrude("SideBoltsCut", "RAIL_W + 2 mm", operation="cut")

    p.assign_material("SideRail", "Aluminum")
    p.appearance("SideRail", "#cbd5e1", metallic=0.82, roughness=0.28)
    p.print_face("SideRail", [0, 0, 0])
    p.metadata("C2-01", "Rugged 37D Structural Aluminium Side Rail (330x24x24 mm, Qty 2)")
    return p, ([-165.0, -12.0, 0.0], [165.0, 12.0, 24.0])


def make_cross_member() -> tuple[PartScript, tuple]:
    p = PartScript("cross_member")
    p.param("CROSS_L", "194 mm", "Flush rail-to-rail span", favorite=True)
    p.param("CROSS_W", "24 mm", "Crossmember width")
    p.param("CROSS_H", "24 mm", "Crossmember height")
    p.param("BATT_Y", "54 mm", "Battery tray external tab offset")
    p.param("STAND_Y", "78 mm", "Upper deck standoff offset")
    p.param("M4_D", "4.4 mm", "M4 clearance / tap pilot bore")

    p.sketch("CrossPlanSk", plane="XY")
    p.rounded_rect("-CROSS_L/2", "-CROSS_W/2", "CROSS_L/2", "CROSS_W/2", "2 mm")
    for x_expr in ("-STAND_Y", "-BATT_Y", "-20 mm", "0 mm", "20 mm", "BATT_Y", "STAND_Y"):
        p.circle(x_expr, "0 mm", "M4_D")
    p.end_sketch()
    p.extrude("CrossBaseExt", "CROSS_H", body_name="CrossMember")

    # End-joint M4 horizontal bores into -X and +X end faces (YZ plane: sketch x = +Y, sketch y = +Z)
    for sx, sname in ((-1, "Neg"), (1, "Pos")):
        off = "-CROSS_L/2 - 1 mm" if sx == -1 else "CROSS_L/2 - 14 mm"
        p.sketch(f"EndBores{sname}Sk", plane="YZ", offset=off)
        p.circle("-6 mm", "CROSS_H/2", "M4_D")
        p.circle("6 mm", "CROSS_H/2", "M4_D")
        p.end_sketch()
        p.extrude(f"EndBores{sname}Cut", "15 mm", operation="cut")

    p.assign_material("CrossMember", "Aluminum")
    p.appearance("CrossMember", "#94a3b8", metallic=0.80, roughness=0.30)
    p.print_face("CrossMember", [10, 0, 0])
    p.metadata("C2-02", "Rugged 37D Structural Aluminium Cross Member (194x24x24 mm, Qty 2)")
    return p, ([-97.0, -12.0, 0.0], [97.0, 12.0, 24.0])


def make_motor_mount() -> tuple[PartScript, tuple]:
    p = PartScript("motor_mount")
    p.param("MOUNT_W", "68 mm", "Faceplate width along X", favorite=True)
    p.param("MOUNT_H", "46 mm", "Faceplate height along Z", favorite=True)
    p.param("PLATE_T", "6 mm", "Faceplate & ear thickness", favorite=True)
    p.param("RAIL_W", "24 mm", "Mating side rail width")
    p.param("EAR_Z0", "21 mm", "Top rail ear underside Z (24 - 3)")
    p.param("LOCAL_SHAFT_Z", "23 mm", "Motor axis Z above bracket bottom (26 - 3)")
    p.param("PILOT_D", "14 mm", "37D gearbox pilot boss clearance bore", favorite=True)
    p.param("PCD_R", "15.5 mm", "Pololu 37D regular hexagon bolt circle radius (31 mm PCD)", favorite=True)
    p.param("M3_D", "3.4 mm", "M3 gearbox screw bore")
    p.param("M3_CB_D", "6.4 mm", "M3 socket-head recess diameter")
    p.param("M4_D", "4.4 mm", "M4 frame mounting bore")

    # 1. Vertical faceplate (X = -34..34, Y = 0..6, Z = 0..46)
    p.sketch("FaceplateSk", plane="XY")
    p.rect("-MOUNT_W/2", "0 mm", "MOUNT_W/2", "PLATE_T")
    p.end_sketch()
    p.extrude("FaceplateExt", "MOUNT_H", body_name="MotorMount")

    # 2. Twin horizontal top rail ears (X = -34..-21 & 21..34, Y = -24..0, Z = 21..27)
    p.sketch("TopEarsSk", plane="XY", offset="EAR_Z0")
    p.rect("-MOUNT_W/2", "-RAIL_W", "-21 mm", "1 mm")
    p.rect("21 mm", "-RAIL_W", "MOUNT_W/2", "1 mm")
    p.end_sketch()
    p.extrude("TopEarsExt", "PLATE_T", operation="join")

    # 3. Twin stiffening gussets clear of M4 wrench access (YZ plane: sketch x = +Y, sketch y = +Z)
    for x_off, idx in (("-23.5 mm", 1), ("21 mm", 2)):
        p.sketch(f"MountRibSk{idx}", plane="YZ", offset=x_off)
        p.closed_poly([
            ("0 mm", "EAR_Z0 + PLATE_T"),
            ("-12 mm", "EAR_Z0 + PLATE_T"),
            ("0 mm", "EAR_Z0 + PLATE_T + 12 mm"),
        ])
        p.end_sketch()
        p.extrude(f"MountRibExt{idx}", "2.5 mm", operation="join")

    # 4. Pilot bore, 6x M3 hex pattern (R=15.5 mm), and 2x lower M4 side holes on XZ plane (sketch y = -Z)
    p.sketch("FaceHolesSk", plane="XZ", offset="-1 mm")
    p.circle("0 mm", "-LOCAL_SHAFT_Z", "PILOT_D")
    for deg in range(0, 360, 60):
        ca = round(math.cos(math.radians(deg)), 8)
        sa = round(math.sin(math.radians(deg)), 8)
        p.circle(f"({ca})*PCD_R", f"-LOCAL_SHAFT_Z - ({sa})*PCD_R", "M3_D")
    p.circle("-22 mm", "-9 mm", "M4_D")
    p.circle("22 mm", "-9 mm", "M4_D")
    p.end_sketch()
    p.extrude("FaceHolesCut", "PLATE_T + 2 mm", operation="cut")

    # 5. Recessed M3 counterbores on outer faceplate (Y = 3.5..6.0)
    p.sketch("M3CounterboreSk", plane="XZ", offset="PLATE_T - 2.5 mm")
    for deg in range(0, 360, 60):
        ca = round(math.cos(math.radians(deg)), 8)
        sa = round(math.sin(math.radians(deg)), 8)
        p.circle(f"({ca})*PCD_R", f"-LOCAL_SHAFT_Z - ({sa})*PCD_R", "M3_CB_D")
    p.end_sketch()
    p.extrude("M3CounterboreCut", "3.5 mm", operation="cut")

    # 6. Twin vertical M4 holes through top rail ears
    p.sketch("EarBoltsSk", plane="XY", offset="EAR_Z0 - 1 mm")
    p.circle("-28 mm", "-RAIL_W/2", "M4_D")
    p.circle("28 mm", "-RAIL_W/2", "M4_D")
    p.end_sketch()
    p.extrude("EarBoltsCut", "PLATE_T + 2 mm", operation="cut")

    p.assign_material("MotorMount", "Aluminum")
    p.appearance("MotorMount", "#64748b", metallic=0.72, roughness=0.32)
    # Flat outer faceplate Y = 6 down on bed: zero supports!
    p.print_face("MotorMount", [0, 6, 40])
    p.metadata("C2-03", "Rugged 37D Motor L-Bracket (R=15.5 mm 6xM3 Hex PCD, Qty 4)")
    return p, ([-34.0, -24.0, 0.0], [34.0, 6.0, 46.0])


def make_motor_37d_envelope() -> tuple[PartScript, tuple]:
    """Coaxial +Z shaft frame (Z=0 is gearbox mounting face) so SO(3) axle rotations align D-flats."""
    p = PartScript("motor_37d_envelope")
    p.param("GBOX_D", "37 mm", "37D gearbox outer diameter", favorite=True)
    p.param("GBOX_L", "26.5 mm", "37D gearbox length", favorite=True)
    p.param("CAN_D", "34.5 mm", "Motor can diameter")
    p.param("CAN_L", "37.5 mm", "Motor can length")
    p.param("ENC_D", "35 mm", "Rear quadrature encoder cap diameter")
    p.param("ENC_L", "9 mm", "Rear encoder length")
    p.param("BOSS_D", "12 mm", "Front pilot boss diameter")
    p.param("BOSS_H", "3.5 mm", "Front pilot boss projection")
    p.param("SHAFT_D", "6 mm", "Output D-shaft diameter", favorite=True)
    p.param("SHAFT_L", "20 mm", "Output shaft projection from gearbox face", favorite=True)

    p.sketch("GboxSk", plane="XY")
    p.circle("0 mm", "0 mm", "GBOX_D")
    p.end_sketch()
    p.extrude("GboxExt", "GBOX_L", direction="negative", body_name="Motor37D")

    p.sketch("CanSk", plane="XY", offset="-GBOX_L")
    p.circle("0 mm", "0 mm", "CAN_D")
    p.end_sketch()
    p.extrude("CanExt", "CAN_L", operation="join", direction="negative")

    p.sketch("EncSk", plane="XY", offset="-GBOX_L - CAN_L")
    p.circle("0 mm", "0 mm", "ENC_D")
    p.end_sketch()
    p.extrude("EncExt", "ENC_L", operation="join", direction="negative")

    p.sketch("BossSk", plane="XY")
    p.circle("0 mm", "0 mm", "BOSS_D")
    p.end_sketch()
    p.extrude("BossExt", "BOSS_H", operation="join")

    p.sketch("ShaftSk", plane="XY")
    p.circle("0 mm", "0 mm", "SHAFT_D")
    p.end_sketch()
    p.extrude("ShaftExt", "SHAFT_L", operation="join")

    # D-flat cut on +X side (X = 2.5..4.0, Z = 3.5..20) -> 5.5 mm D-chord
    p.sketch("DFlatSk", plane="XY", offset="BOSS_H")
    p.rect("2.5 mm", "-4 mm", "4 mm", "4 mm")
    p.end_sketch()
    p.extrude("DFlatCut", "SHAFT_L", operation="cut")

    p.assign_material("Motor37D", "Steel")
    p.appearance("Motor37D", "#e2e8f0", metallic=0.86, roughness=0.22)
    p.metadata("C2-04", "37D 12V Quadrature Encoder Gearmotor Reference Envelope (Do Not Print)")
    return p, ([-18.5, -18.5, -73.0], [18.5, 18.5, 20.0])


def make_wheel_hub() -> tuple[PartScript, tuple]:
    p = PartScript("wheel_hub")
    p.param("FLANGE_D", "42 mm", "Hub flange outer diameter", favorite=True)
    p.param("FLANGE_H", "10 mm", "Hub flange thickness")
    p.param("BOSS_D", "20 mm", "Wheel locating boss diameter")
    p.param("HUB_H", "15 mm", "Total hub length", favorite=True)
    p.param("BORE_D", "6.25 mm", "6 mm shaft clearance bore", favorite=True)
    p.param("D_CHORD_X", "2.65 mm", "Positive-lock D-flat X plane (5.65 mm across D)")
    p.param("BOLT_R", "15 mm", "4x M4 wheel bolt circle radius")
    p.param("M4_D", "4.4 mm", "M4 clearance bore")
    p.param("NUT_AF", "7.2 mm", "M4 captured hex nut across-flats pocket")
    p.param("NUT_H", "3.4 mm", "M4 captured hex nut pocket depth")
    p.param("SET_Z", "5 mm", "Radial M4 set-screw axial position")

    # Solid flange + boss
    p.sketch("HubFlangeSk", plane="XY")
    p.circle("0 mm", "0 mm", "FLANGE_D")
    p.end_sketch()
    p.extrude("HubFlangeExt", "FLANGE_H", body_name="WheelHub37D")

    p.sketch("HubBossSk", plane="XY")
    p.circle("0 mm", "0 mm", "BOSS_D")
    p.end_sketch()
    p.extrude("HubBossExt", "HUB_H", operation="join")

    # Cut round bore, then join D-flat key segment cleanly inside solid boss wall!
    p.sketch("RoundBoreSk", plane="XY")
    p.circle("0 mm", "0 mm", "BORE_D")
    p.end_sketch()
    p.extrude("RoundBoreCut", "HUB_H + 1 mm", operation="cut")

    p.sketch("DKeySk", plane="XY")
    p.rect("D_CHORD_X", "-2.2 mm", "5 mm", "2.2 mm")
    p.end_sketch()
    p.extrude("DKeyJoin", "HUB_H", operation="join")

    # 4x M4 axial bolt holes & inboard hex nut pockets at 45, 135, 225, 315 deg
    c45 = round(math.cos(math.radians(45)), 8)
    p.sketch("HubBoltSk", plane="XY", offset="FLANGE_H")
    p.circle(f"({c45})*BOLT_R", f"({c45})*BOLT_R", "M4_D")
    p.end_sketch()
    p.extrude("HubBolt1", "FLANGE_H + 1 mm", operation="cut", direction="negative")
    p.circular_pattern("HubBoltPat", ["HubBolt1"], count=4, axis="Z")

    p.sketch("HubNutSk", plane="XY")
    p.hex_af(f"({c45})*BOLT_R", f"({c45})*BOLT_R", "NUT_AF", flat_horizontal=True, first_line_id="l1")
    p.end_sketch()
    p.extrude("HubNut1", "NUT_H", operation="cut")
    p.circular_pattern("HubNutPat", ["HubNut1"], count=4, axis="Z")

    # Radial M4 set-screw bore along +X (0 deg) + top-loaded captured M4 nut pocket
    p.sketch("RadialSetSk", plane="YZ", offset="0 mm")
    p.circle("0 mm", "SET_Z", "M4_D")
    p.end_sketch()
    p.extrude("RadialSetCut", "FLANGE_D/2 + 1 mm", operation="cut")

    hw = round(7.2 / math.sqrt(3), 4)
    p.sketch("RadialM4NutSk", plane="YZ", offset="10 mm")
    p.closed_poly([
        (f"-{hw} mm", "SET_Z"),
        (f"-{round(hw/2, 4)} mm", "SET_Z - NUT_AF/2"),
        (f"{round(hw/2, 4)} mm", "SET_Z - NUT_AF/2"),
        (f"{hw} mm", "SET_Z"),
        (f"{hw} mm", "FLANGE_H + 1 mm"),
        (f"-{hw} mm", "FLANGE_H + 1 mm"),
    ])
    p.end_sketch()
    p.extrude("RadialM4NutCut", "NUT_H", operation="cut")

    p.assign_material("WheelHub37D", "Aluminum")
    p.appearance("WheelHub37D", "#d97706", metallic=0.72, roughness=0.28)
    p.print_face("WheelHub37D", [18, 0, 0])
    p.metadata("C2-05", "Rugged 37D 6 mm True D-Shaft Locking Wheel Hub (Qty 4)")
    return p, ([-21.0, -21.0, 0.0], [21.0, 21.0, 15.0])


def make_wheel() -> tuple[PartScript, tuple]:
    p = PartScript("wheel")
    p.param("WHEEL_D", "100 mm", "Off-road wheel outer diameter", favorite=True)
    p.param("WHEEL_W", "32 mm", "Wheel axial width", favorite=True)
    p.param("POCKET_CLR", "0.4 mm", "Diametral hub pocket clearance")
    p.param("FLANGE_D", "42 mm", "Hub flange diameter")
    p.param("FLANGE_H", "10.2 mm", "Hub flange pocket depth")
    p.param("BOSS_D", "20 mm", "Hub boss diameter")
    p.param("BOSS_H", "15.2 mm", "Hub boss pocket depth")
    p.param("WHEEL_BORE", "6.6 mm", "Central shaft clearance bore")
    p.param("BOLT_R", "15 mm", "4x M4 bolt circle radius")
    p.param("M4_D", "4.4 mm", "M4 bolt clearance")
    p.param("M4_HEAD_D", "8.2 mm", "M4 socket head counterbore diameter")
    p.param("PORT_R", "34 mm", "Lightweighting rim port radial position")
    p.param("PORT_D", "12 mm", "Lightweighting rim port diameter")
    p.param("DRIVER_D", "5.2 mm", "Radial Allen-driver window diameter")
    p.material("TPU_RUBBER", 1.21, "#1e293b", metallic=0.05, roughness=0.84)

    p.sketch("WheelMainSk", plane="XY")
    p.circle("0 mm", "0 mm", "WHEEL_D")
    p.circle("0 mm", "0 mm", "WHEEL_BORE")
    p.end_sketch()
    p.extrude("WheelMainExt", "WHEEL_W", body_name="RuggedWheel")

    p.sketch("FlangePktSk", plane="XY")
    p.circle("0 mm", "0 mm", "FLANGE_D + POCKET_CLR")
    p.end_sketch()
    p.extrude("FlangePktCut", "FLANGE_H", operation="cut")

    p.sketch("BossPktSk", plane="XY")
    p.circle("0 mm", "0 mm", "BOSS_D + POCKET_CLR")
    p.end_sketch()
    p.extrude("BossPktCut", "BOSS_H", operation="cut")

    # 4x M4 bolts + outboard counterbores + 4x Ø12 mm rim ports at 45, 135, 225, 315 deg
    c45 = round(math.cos(math.radians(45)), 8)
    p.sketch("WheelBoltsPortsSk", plane="XY", offset="WHEEL_W")
    p.circle(f"({c45})*BOLT_R", f"({c45})*BOLT_R", "M4_D")
    p.circle(f"({c45})*PORT_R", f"({c45})*PORT_R", "PORT_D")
    p.end_sketch()
    p.extrude("WheelBoltsPorts1", "WHEEL_W + 1 mm", operation="cut", direction="negative")
    p.circular_pattern("WheelBoltsPortsPat", ["WheelBoltsPorts1"], count=4, axis="Z")

    p.sketch("WheelCbSk", plane="XY", offset="WHEEL_W")
    p.circle(f"({c45})*BOLT_R", f"({c45})*BOLT_R", "M4_HEAD_D")
    p.end_sketch()
    p.extrude("WheelCb1", "4 mm", operation="cut", direction="negative")
    p.circular_pattern("WheelCbPat", ["WheelCb1"], count=4, axis="Z")

    # 18x tread grooves at 5 deg + k*20 deg so 0/90/180/270 sit on solid Ø100.000 mm tyre lugs
    c10, s10 = math.cos(math.radians(5)), math.sin(math.radians(5))
    ux, uy = -s10, c10
    cx, cy = 48.0 * c10, 48.0 * s10
    pts = [
        (round(cx - 2.2 * c10 - 2.5 * ux, 5), round(cy - 2.2 * s10 - 2.5 * uy, 5)),
        (round(cx + 3.5 * c10 - 2.5 * ux, 5), round(cy + 3.5 * s10 - 2.5 * uy, 5)),
        (round(cx + 3.5 * c10 + 2.5 * ux, 5), round(cy + 3.5 * s10 + 2.5 * uy, 5)),
        (round(cx - 2.2 * c10 + 2.5 * ux, 5), round(cy - 2.2 * s10 + 2.5 * uy, 5)),
    ]
    p.sketch("RuggedTreadSk", plane="XY")
    p.closed_poly([(f"{x} mm", f"{y} mm") for x, y in pts])
    p.end_sketch()
    p.extrude("RuggedTread1", "WHEEL_W", operation="cut")
    p.circular_pattern("RuggedTreadPat", ["RuggedTread1"], count=18, axis="Z")

    # Radial Allen-driver window along +X (0 deg, Z = 5 mm)
    p.sketch("RadialDriverSk", plane="YZ", offset="0 mm")
    p.circle("0 mm", "5 mm", "DRIVER_D")
    p.end_sketch()
    p.extrude("RadialDriverCut", "WHEEL_D/2 + 2 mm", operation="cut")

    p.assign_material("RuggedWheel", "TPU_RUBBER")
    p.print_face("RuggedWheel", [24, 0, 32])
    p.metadata("C2-06", "Rugged 37D 100x32 mm 18-Lug Off-Road Wheel (Qty 4)")
    return p, ([-50.0, -50.0, 0.0], [50.0, 50.0, 32.0])


def make_wheel_bearing_block() -> tuple[PartScript, tuple]:
    p = PartScript("wheel_bearing_block")
    p.param("BLK_W", "48 mm", "Pillow block width", favorite=True)
    p.param("BLK_T", "10 mm", "Pillow block thickness", favorite=True)
    p.param("BRG_OD", "19.15 mm", "626-2RS outer race seat diameter (19 mm + fit)", favorite=True)
    p.param("BRG_W", "6.2 mm", "626-2RS seat depth (leaves 3.8 mm shoulder)")
    p.param("SHOULDER_D", "14 mm", "Shaft & inner-race clearance bore")
    p.param("BOLT_XY", "17 mm", "M4 bolt half-pitch")
    p.param("M4_D", "4.4 mm", "M4 mounting hole diameter")
    p.material("PETG_ASA", 1.20, "#64748b", metallic=0.15, roughness=0.4)

    p.sketch("BearingBlkSk", plane="XY")
    p.rounded_rect("-BLK_W/2", "-BLK_W/2", "BLK_W/2", "BLK_W/2", "6 mm")
    p.circle("0 mm", "0 mm", "SHOULDER_D")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*BOLT_XY", f"({sy})*BOLT_XY", "M4_D")
    p.end_sketch()
    p.extrude("BearingBlkExt", "BLK_T", body_name="BearingBlock626")

    p.sketch("BearingSeatSk", plane="XY", offset="BLK_T")
    p.circle("0 mm", "0 mm", "BRG_OD")
    p.end_sketch()
    p.extrude("BearingSeatCut", "BRG_W", operation="cut", direction="negative")

    p.assign_material("BearingBlock626", "PETG_ASA")
    p.print_face("BearingBlock626", [18, 0, 0])
    p.metadata("C2-07", "Optional 626-2RS (6x19x6 mm) Shaft Support Bearing Block")
    return p, ([-24.0, -24.0, 0.0], [24.0, 24.0, 10.0])


def make_battery_tray() -> tuple[PartScript, tuple]:
    p = PartScript("battery_tray")
    p.param("BATT_L", "200 mm", "Clear internal battery cavity length", favorite=True)
    p.param("BATT_W", "80 mm", "Clear internal battery cavity width", favorite=True)
    p.param("WALL", "4 mm", "Tray wall thickness")
    p.param("FLOOR_T", "4 mm", "Solid tray floor thickness")
    p.param("RIM_H", "20 mm", "Total tray height (16 mm retaining rim)", favorite=True)
    p.param("TAB_X", "66 mm", "Crossmember X center for mounting ears")
    p.param("TAB_Y", "54 mm", "External M4 mounting ear Y center")
    p.param("M4_D", "4.4 mm", "M4 mounting hole diameter")
    p.material("PETG_ASA", 1.20, "#ea580c", metallic=0.08, roughness=0.40)

    p.sketch("BattOuterSk", plane="XY")
    p.rounded_rect("-(BATT_L + 2*WALL)/2", "-(BATT_W + 2*WALL)/2",
                   "(BATT_L + 2*WALL)/2", "(BATT_W + 2*WALL)/2", "6 mm")
    p.end_sketch()
    p.extrude("BattOuterExt", "RIM_H", body_name="RuggedBatteryTray")

    # 4x external M4 mounting ears joined smoothly to outer walls
    p.sketch("BattEarsSk", plane="XY")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*TAB_X", f"({sy})*TAB_Y", "14 mm")
            p.rect(f"({sx})*TAB_X - 7 mm", f"({sy})*36 mm", f"({sx})*TAB_X + 7 mm", f"({sy})*TAB_Y")
    p.end_sketch()
    p.extrude("BattEarsExt", "6 mm", operation="join")

    # Open-top battery cavity above solid 4 mm floor
    p.sketch("BattCavSk", plane="XY", offset="FLOOR_T")
    p.rect("-BATT_L/2", "-BATT_W/2", "BATT_L/2", "BATT_W/2")
    p.end_sketch()
    p.extrude("BattCavCut", "RIM_H", operation="cut")

    # M4 holes & strap slots
    p.sketch("BattHolesSk", plane="XY")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*TAB_X", f"({sy})*TAB_Y", "M4_D")
            p.center_rect(f"({sx})*35 mm", f"({sy})*32 mm", "20 mm", "4.5 mm")
    p.end_sketch()
    p.extrude("BattHolesCut", "RIM_H + 1 mm", operation="cut")

    # Front & rear XT60 / BMS wire exit notches
    p.sketch("BattWireNotchSk", plane="XY", offset="FLOOR_T + 4 mm")
    p.rect("-(BATT_L + 2*WALL)/2 - 1 mm", "-13 mm", "-BATT_L/2 + 1 mm", "13 mm")
    p.rect("BATT_L/2 - 1 mm", "-13 mm", "(BATT_L + 2*WALL)/2 + 1 mm", "13 mm")
    p.end_sketch()
    p.extrude("BattWireNotchCut", "RIM_H", operation="cut")

    p.assign_material("RuggedBatteryTray", "PETG_ASA")
    p.print_face("RuggedBatteryTray", [0, 0, 0])
    p.metadata("C2-08", "Rugged 37D Low-CoG Central Battery Tray (200x80 mm Cavity)")
    return p, ([-104.0, -61.0, 0.0], [104.0, 61.0, 20.0])


def make_deck_standoff() -> tuple[PartScript, tuple]:
    p = PartScript("deck_standoff")
    p.param("STAND_D", "14 mm", "Pillar outer diameter", favorite=True)
    p.param("STAND_H", "60 mm", "Pillar height (DECK_Z 84 - CROSS_H 24)", favorite=True)
    p.param("M4_D", "4.4 mm", "M4 through-bore")

    p.sketch("PillarSk", plane="XY")
    p.circle("0 mm", "0 mm", "STAND_D")
    p.circle("0 mm", "0 mm", "M4_D")
    p.end_sketch()
    p.extrude("PillarExt", "STAND_H", body_name="DeckStandoff")

    p.assign_material("DeckStandoff", "Aluminum")
    p.appearance("DeckStandoff", "#94a3b8", metallic=0.72, roughness=0.30)
    p.print_face("DeckStandoff", [4.5, 0, 0])
    p.metadata("C2-09", "Rugged 37D 60 mm Structural Deck Standoff Pillar (Qty 4)")
    return p, ([-7.0, -7.0, 0.0], [7.0, 7.0, 60.0])


def make_electronics_tray() -> tuple[PartScript, tuple]:
    p = PartScript("electronics_tray")
    p.param("DECK_L", "220 mm", "Upper electronics deck length", favorite=True)
    p.param("DECK_W", "180 mm", "Upper electronics deck width", favorite=True)
    p.param("DECK_T", "6 mm", "Deck plate thickness", favorite=True)
    p.param("M4_D", "4.4 mm", "M4 standoff hole diameter")
    p.param("M3_D", "3.4 mm", "M3 carrier/accessory hole diameter")
    p.material("PETG_ASA", 1.20, "#334155", metallic=0.18, roughness=0.44)

    p.sketch("ElecDeckSk", plane="XY")
    p.rounded_rect("-DECK_L/2", "-DECK_W/2", "DECK_L/2", "DECK_W/2", "8 mm")
    # Central Ø16 mm LiDAR cable conduit + dual 28 x 14 mm through-cut harness slots
    p.circle("0 mm", "0 mm", "16 mm")
    p.center_rect("0 mm", "-52 mm", "28 mm", "14 mm")
    p.center_rect("0 mm", "52 mm", "28 mm", "14 mm")
    # 4x M4 standoff holes (+-66, +-78)
    for sx in (-66, 66):
        for sy in (-78, 78):
            p.circle(f"{sx} mm", f"{sy} mm", "M4_D")
    # 4x LiDAR mast M3 holes (+-21, +-21)
    for lx in (-21, 21):
        for ly in (-21, 21):
            p.circle(f"{lx} mm", f"{ly} mm", "M3_D")
    # 4x Pi 5 carrier M3 holes (70 +- 28 -> 42, 98; +-38)
    for px in (42, 98):
        for py in (-38, 38):
            p.circle(f"{px} mm", f"{py} mm", "M3_D")
    # 4x ESP32 carrier M3 holes (-56 +- 15 -> -71, -41; +-26)
    for ex in (-71, -41):
        for ey in (-26, 26):
            p.circle(f"{ex} mm", f"{ey} mm", "M3_D")
    # 4x Forward camera bracket M3 holes (-98 - 5 = -103, +-20; -98 + 6 = -92, +-16)
    for cy in (-20, 20):
        p.circle("-103 mm", f"{cy} mm", "M3_D")
    for cy in (-16, 16):
        p.circle("-92 mm", f"{cy} mm", "M3_D")
    # Side-bay motor driver (MDD10A / BTS7960) & 5 V buck accessory M3 grid
    for ax in (-30, -10, 10, 30):
        for ay in (-72, 72):
            p.circle(f"{ax} mm", f"{ay} mm", "M3_D")
    for ax in (-30, 30):
        for ay in (-52, 52):
            p.circle(f"{ax} mm", f"{ay} mm", "M3_D")
    p.end_sketch()
    p.extrude("ElecDeckExt", "DECK_T", body_name="ElectronicsTray")

    p.assign_material("ElectronicsTray", "PETG_ASA")
    p.print_face("ElectronicsTray", [30, 0, 0])
    p.metadata("C2-10", "Rugged 37D Upper Electronics & Compute Deck (220x180x6 mm)")
    return p, ([-110.0, -90.0, 0.0], [110.0, 90.0, 6.0])


def make_pi5_mount() -> tuple[PartScript, tuple]:
    p = PartScript("pi5_mount")
    p.param("CARRIER_L", "70 mm", "Pi 5 carrier X span", favorite=True)
    p.param("CARRIER_W", "90 mm", "Pi 5 carrier Y span", favorite=True)
    p.param("BASE_T", "5 mm", "Base plate thickness")
    p.param("RISER_H", "4 mm", "Integral PCB standoff height", favorite=True)
    p.param("PI_DX", "24.5 mm", "Raspberry Pi 5 hole half-pitch (49 mm)")
    p.param("PI_DY", "29 mm", "Raspberry Pi 5 hole half-pitch (58 mm)")
    p.param("M25_D", "2.9 mm", "True M2.5 clearance hole for Pi 5 PCB")
    p.param("M3_D", "3.4 mm", "M3 carrier-to-deck mounting hole")
    p.material("PETG_ASA", 1.20, "#16a34a", metallic=0.10, roughness=0.40)

    p.sketch("PiBaseSk", plane="XY")
    p.rounded_rect("-CARRIER_L/2", "-CARRIER_W/2", "CARRIER_L/2", "CARRIER_W/2", "5 mm")
    p.center_rect("0 mm", "0 mm", "36 mm", "48 mm")
    for dx in (-28, 28):
        for dy in (-38, 38):
            p.circle(f"{dx} mm", f"{dy} mm", "M3_D")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*PI_DX", f"({sy})*PI_DY", "M25_D")
    p.end_sketch()
    p.extrude("PiBaseExt", "BASE_T", body_name="Pi5Mount")

    p.sketch("PiRisersSk", plane="XY", offset="BASE_T")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*PI_DX", f"({sy})*PI_DY", "6.5 mm")
            p.circle(f"({sx})*PI_DX", f"({sy})*PI_DY", "M25_D")
    p.end_sketch()
    p.extrude("PiRisersExt", "RISER_H", operation="join")

    p.assign_material("Pi5Mount", "PETG_ASA")
    p.print_face("Pi5Mount", [25, 0, 0])
    p.metadata("C2-11", "Raspberry Pi 5 Carrier with True 49x58 mm M2.5 Risers & Through-Vent")
    return p, ([-35.0, -45.0, 0.0], [35.0, 45.0, 9.0])


def make_esp32_mount() -> tuple[PartScript, tuple]:
    p = PartScript("esp32_mount")
    p.param("CARRIER_L", "42 mm", "ESP32 carrier X width", favorite=True)
    p.param("CARRIER_W", "65 mm", "ESP32 carrier Y length", favorite=True)
    p.param("BASE_T", "5 mm", "Carrier plate thickness")
    p.param("RISER_H", "3 mm", "PCB clearance riser height")
    p.param("M3_D", "3.4 mm", "M3 mounting hole diameter")
    p.material("PETG_ASA", 1.20, "#0284c7", metallic=0.10, roughness=0.40)

    p.sketch("EspBaseSk", plane="XY")
    p.rounded_rect("-CARRIER_L/2", "-CARRIER_W/2", "CARRIER_L/2", "CARRIER_W/2", "4 mm")
    p.center_rect("0 mm", "0 mm", "16 mm", "24 mm")
    for sy in (-16, 16):
        p.center_rect("0 mm", f"{sy} mm", "22 mm", "3 mm")
    for dx in (-15, 15):
        for dy in (-26, 26):
            p.circle(f"{dx} mm", f"{dy} mm", "M3_D")
    p.end_sketch()
    p.extrude("EspBaseExt", "BASE_T", body_name="Esp32Mount")

    p.sketch("EspRisersSk", plane="XY", offset="BASE_T")
    for dx in (-14, 14):
        for dy in (-20, 20):
            p.circle(f"{dx} mm", f"{dy} mm", "6 mm")
    p.end_sketch()
    p.extrude("EspRisersExt", "RISER_H", operation="join")

    p.assign_material("Esp32Mount", "PETG_ASA")
    p.print_face("Esp32Mount", [15, 0, 0])
    p.metadata("C2-12", "Rugged 37D ESP32-S3 Real-Time Controller Carrier")
    return p, ([-21.0, -32.5, 0.0], [21.0, 32.5, 8.0])


def make_camera_mount() -> tuple[PartScript, tuple]:
    p = PartScript("camera_mount")
    p.param("BASE_L", "24 mm", "Camera bracket base depth", favorite=True)
    p.param("BASE_W", "56 mm", "Camera bracket width", favorite=True)
    p.param("WALL_T", "5 mm", "Bracket wall thickness")
    p.param("UPRIGHT_H", "38 mm", "Upright wall height", favorite=True)
    p.param("M3_D", "3.4 mm", "M3 deck mounting hole diameter")
    p.material("PETG_ASA", 1.20, "#f97316", metallic=0.10, roughness=0.42)

    p.sketch("RuggedCamBaseSk", plane="XY")
    p.rounded_rect("-BASE_L/2", "-BASE_W/2", "BASE_L/2", "BASE_W/2", "3 mm")
    for x, y in ((-5, -20), (-5, 20), (6, -16), (6, 16)):
        p.circle(f"{x} mm", f"{y} mm", "M3_D")
    p.end_sketch()
    p.extrude("RuggedCamBaseExt", "WALL_T", body_name="RuggedCameraMount")

    p.sketch("RuggedCamWallSk", plane="XY")
    p.rect("-BASE_L/2", "-BASE_W/2", "-BASE_L/2 + WALL_T", "BASE_W/2")
    p.end_sketch()
    p.extrude("RuggedCamWallExt", "UPRIGHT_H", operation="join")

    # Outer-edge stiffening gussets (clear of lens, tie slots & M3 bolt heads)
    for y_off, idx in (("-28 mm", 1), ("25 mm", 2)):
        p.sketch(f"RuggedCamRibSk{idx}", plane="XZ", offset=y_off)
        p.closed_poly([
            ("-BASE_L/2 + WALL_T", "-WALL_T"),
            ("-BASE_L/2 + WALL_T + 14 mm", "-WALL_T"),
            ("-BASE_L/2 + WALL_T", "-WALL_T - 18 mm"),
        ])
        p.end_sketch()
        p.extrude(f"RuggedCamRibExt{idx}", "3 mm", operation="join")

    p.sketch("RuggedCamWinSk", plane="YZ", offset="-BASE_L/2 - 1 mm")
    p.rect("-13 mm", "11 mm", "13 mm", "31 mm")
    p.rect("-20.5 mm", "10 mm", "-17.5 mm", "32 mm")
    p.rect("17.5 mm", "10 mm", "20.5 mm", "32 mm")
    p.end_sketch()
    p.extrude("RuggedCamWinCut", "WALL_T + 2 mm", operation="cut")

    p.assign_material("RuggedCameraMount", "PETG_ASA")
    p.print_face("RuggedCameraMount", [-12, 0, 6])
    p.metadata("C2-13", "Rugged 37D Forward Deck Camera Bracket")
    return p, ([-12.0, -28.0, 0.0], [12.0, 28.0, 38.0])


def make_tof_bracket() -> tuple[PartScript, tuple]:
    p = PartScript("tof_bracket")
    p.param("BRK_L", "14 mm", "ToF foot depth along X")
    p.param("BRK_W", "140 mm", "ToF bracket span along Y", favorite=True)
    p.param("FOOT_T", "6 mm", "Mounting foot thickness")
    p.param("WALL_T", "5 mm", "Sensor wall thickness")
    p.param("WALL_H", "26 mm", "Sensor wall height", favorite=True)
    p.param("OPTIC_D", "10 mm", "ToF optical aperture diameter", favorite=True)
    p.param("M4_D", "4.4 mm", "M4 bumper mounting hole diameter")
    p.material("PETG_ASA", 1.20, "#ea580c", metallic=0.10, roughness=0.42)

    p.sketch("TofFootSk", plane="XY")
    p.rounded_rect("-BRK_L/2", "-BRK_W/2", "BRK_L/2", "BRK_W/2", "3 mm")
    p.circle("0 mm", "-58 mm", "M4_D")
    p.circle("0 mm", "58 mm", "M4_D")
    p.end_sketch()
    p.extrude("TofFootExt", "FOOT_T", body_name="RuggedTofBracket")

    p.sketch("TofWallSk", plane="XY")
    p.rounded_rect("-BRK_L/2", "-BRK_W/2", "-BRK_L/2 + WALL_T", "BRK_W/2", "2 mm")
    p.end_sketch()
    p.extrude("TofWallExt", "WALL_H", operation="join")

    p.sketch("TofAperturesSk", plane="YZ", offset="-BRK_L/2 - 1 mm")
    for yc in (-45, 0, 45):
        p.circle(f"{yc} mm", "16 mm", "OPTIC_D")
        p.rect(f"{yc - 11.5} mm", "9 mm", f"{yc - 8.5} mm", "23 mm")
        p.rect(f"{yc + 8.5} mm", "9 mm", f"{yc + 11.5} mm", "23 mm")
    p.end_sketch()
    p.extrude("TofAperturesCut", "WALL_T + 2 mm", operation="cut")

    p.assign_material("RuggedTofBracket", "PETG_ASA")
    p.print_face("RuggedTofBracket", [-7, 20, 15])
    p.metadata("C2-14", "Rugged 37D Forward 3-Sensor ToF Bumper Bracket")
    return p, ([-7.0, -70.0, 0.0], [7.0, 70.0, 26.0])


def make_lidar_mast() -> tuple[PartScript, tuple]:
    p = PartScript("lidar_mast")
    p.param("FLANGE_W", "54 mm", "Top & bottom mounting flange width", favorite=True)
    p.param("COL_W", "38 mm", "Central column width", favorite=True)
    p.param("MAST_H", "70 mm", "Total LiDAR mast height", favorite=True)
    p.param("FLANGE_T", "5 mm", "Flange thickness")
    p.param("BORE_D", "16 mm", "Full-height central cable conduit diameter", favorite=True)
    p.param("BOLT_XY", "21 mm", "Flange M3 bolt half-pitch")
    p.param("M3_D", "3.4 mm", "M3 mounting hole diameter")
    p.material("PETG_ASA", 1.20, "#475569", metallic=0.18, roughness=0.40)

    # Bottom flange (Z = 0..5)
    p.sketch("MastBotFlangeSk", plane="XY")
    p.rounded_rect("-FLANGE_W/2", "-FLANGE_W/2", "FLANGE_W/2", "FLANGE_W/2", "5 mm")
    p.circle("0 mm", "0 mm", "BORE_D")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*BOLT_XY", f"({sy})*BOLT_XY", "M3_D")
    p.end_sketch()
    p.extrude("MastBotFlangeExt", "FLANGE_T", body_name="LidarMast")

    # Central column (Z = 0..70)
    p.sketch("MastColSk", plane="XY")
    p.rounded_rect("-COL_W/2", "-COL_W/2", "COL_W/2", "COL_W/2", "5 mm")
    p.circle("0 mm", "0 mm", "BORE_D")
    p.end_sketch()
    p.extrude("MastColExt", "MAST_H", operation="join")

    # Support-free 45-degree lofted chamfer from Z = 57 (38x38) to Z = 65 (54x54)
    p.sketch("MastLoftBotSk", plane="XY", offset="MAST_H - 13 mm")
    p.rounded_rect("-COL_W/2", "-COL_W/2", "COL_W/2", "COL_W/2", "5 mm")
    p.end_sketch()
    p.sketch("MastLoftTopSk", plane="XY", offset="MAST_H - FLANGE_T")
    p.rounded_rect("-FLANGE_W/2", "-FLANGE_W/2", "FLANGE_W/2", "FLANGE_W/2", "5 mm")
    p.end_sketch()
    p.cmd("solid.loft", name="MastTopChamfer", sections=[{"sketch": "MastLoftBotSk"}, {"sketch": "MastLoftTopSk"}], operation="join")

    # Top flange (Z = 65..70)
    p.sketch("MastTopFlangeSk", plane="XY", offset="MAST_H - FLANGE_T")
    p.rounded_rect("-FLANGE_W/2", "-FLANGE_W/2", "FLANGE_W/2", "FLANGE_W/2", "5 mm")
    p.end_sketch()
    p.extrude("MastTopFlangeExt", "FLANGE_T", operation="join")

    # Re-open full central cable bore & top flange M3 holes
    p.sketch("MastTopHolesSk", plane="XY", offset="MAST_H")
    p.circle("0 mm", "0 mm", "BORE_D")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*BOLT_XY", f"({sy})*BOLT_XY", "M3_D")
    p.end_sketch()
    p.extrude("MastTopHolesCut", "15 mm", operation="cut", direction="negative")

    p.assign_material("LidarMast", "PETG_ASA")
    p.print_face("LidarMast", [15, 0, 0])
    p.metadata("C2-15", "Rugged 37D Support-Free 70 mm LiDAR Mast with Through Cable Conduit")
    return p, ([-27.0, -27.0, 0.0], [27.0, 27.0, 70.0])


def make_lidar_plate() -> tuple[PartScript, tuple]:
    p = PartScript("lidar_plate")
    p.param("PLATE_W", "110 mm", "LiDAR top deck width", favorite=True)
    p.param("PLATE_T", "6 mm", "LiDAR plate thickness", favorite=True)
    p.param("CABLE_D", "22 mm", "Central cable exit diameter")
    p.param("MAST_BOLT", "21 mm", "Mast M3 hole half-pitch")
    p.param("M3_D", "3.4 mm", "M3 mounting hole diameter")
    p.material("PETG_ASA", 1.20, "#475569", metallic=0.22, roughness=0.40)

    p.sketch("LidarPlateSk", plane="XY")
    p.rounded_rect("-PLATE_W/2", "-PLATE_W/2", "PLATE_W/2", "PLATE_W/2", "8 mm")
    p.circle("0 mm", "0 mm", "CABLE_D")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*MAST_BOLT", f"({sy})*MAST_BOLT", "M3_D")
    for gx in (-40, -20, 0, 20, 40):
        for gy in (-40, -20, 0, 20, 40):
            if max(abs(gx), abs(gy)) >= 30:
                p.circle(f"{gx} mm", f"{gy} mm", "M3_D")
    p.end_sketch()
    p.extrude("LidarPlateExt", "PLATE_T", body_name="LidarPlate")

    p.assign_material("LidarPlate", "PETG_ASA")
    p.print_face("LidarPlate", [30, 0, 0])
    p.metadata("C2-16", "Rugged 37D Modular 360-Deg LiDAR Top Deck Plate (110x110x6 mm)")
    return p, ([-55.0, -55.0, 0.0], [55.0, 55.0, 6.0])


def make_bumper() -> tuple[PartScript, tuple]:
    p = PartScript("bumper")
    p.param("BUMP_T", "15 mm", "Bumper beam X thickness", favorite=True)
    p.param("BUMP_W", "242 mm", "Bumper span matching outer rail faces", favorite=True)
    p.param("BUMP_H", "30 mm", "Total bumper height (24 mm rail + 6 mm cap)", favorite=True)
    p.param("TAB_L", "14 mm", "Top rail-cap tab X length")
    p.param("RAIL_W", "24 mm", "Side rail width")
    p.param("RAIL_H", "24 mm", "Side rail height")
    p.param("M4_D", "4.4 mm", "M4 mounting hole diameter")
    p.material("TPU_95A", 1.21, "#1e293b", metallic=0.08, roughness=0.55)

    p.sketch("BumperBeamSk", plane="XY")
    p.rounded_rect("-BUMP_T", "-BUMP_W/2", "0 mm", "BUMP_W/2", "4 mm")
    p.circle("-BUMP_T/2", "-58 mm", "M4_D")
    p.circle("-BUMP_T/2", "58 mm", "M4_D")
    p.end_sketch()
    p.extrude("BumperBeamExt", "BUMP_H", body_name="RuggedBumper")

    # Twin top rail-cap mounting tabs (Z = 24..30)
    p.sketch("BumperTabsSk", plane="XY", offset="RAIL_H")
    p.rect("-2 mm", "BUMP_W/2 - RAIL_W", "TAB_L", "BUMP_W/2")
    p.rect("-2 mm", "-BUMP_W/2", "TAB_L", "-BUMP_W/2 + RAIL_W")
    p.end_sketch()
    p.extrude("BumperTabsExt", "BUMP_H - RAIL_H", operation="join")

    p.sketch("BumperTabHolesSk", plane="XY", offset="BUMP_H")
    for sy in (-1, 1):
        for dy in (-6, 6):
            p.circle("7 mm", f"{sy * 109 + dy} mm", "M4_D")
    p.end_sketch()
    p.extrude("BumperTabHolesCut", "BUMP_H - RAIL_H + 1 mm", operation="cut", direction="negative")

    p.assign_material("RuggedBumper", "TPU_95A")
    # Flat Z = 30 continuous top plane down on bed: zero supports!
    p.print_face("RuggedBumper", [-7.5, 0, 30])
    p.metadata("C2-17", "Rugged 37D Front/Rear Impact Bumper with Sensor Mounts (Qty 2)")
    return p, ([-15.0, -121.0, 0.0], [14.0, 121.0, 30.0])


def make_side_panel() -> tuple[PartScript, tuple]:
    p = PartScript("side_panel")
    p.param("PANEL_L", "114 mm", "Center-bay panel length (8 mm tyre clearance)", favorite=True)
    p.param("PANEL_H", "80 mm", "Panel height (Z=4..84)", favorite=True)
    p.param("PANEL_T", "4 mm", "Panel thickness", favorite=True)
    p.param("BOLT_X", "40 mm", "M4 rail bolt half-pitch")
    p.param("M4_D", "4.4 mm", "M4 mounting hole diameter")
    p.material("PETG_ASA", 1.20, "#334155", metallic=0.15, roughness=0.46)

    # Sketched on XZ plane (sketch x = +X, sketch y = -Z, normal = +Y)
    p.sketch("SidePanelSk", plane="XZ", offset="0 mm")
    p.rounded_rect("-PANEL_L/2", "-PANEL_H", "PANEL_L/2", "0 mm", "6 mm")
    p.circle("-BOLT_X", "-8 mm", "M4_D")
    p.circle("BOLT_X", "-8 mm", "M4_D")
    for lx in (-30, 0, 30):
        p.center_rect(f"{lx} mm", "-52 mm", "18 mm", "7 mm")
    p.end_sketch()
    p.extrude("SidePanelExt", "PANEL_T", body_name="SidePanel")

    p.assign_material("SidePanel", "PETG_ASA")
    p.print_face("SidePanel", [0, 0, 30])
    p.metadata("C2-18", "Rugged 37D Vented Center-Bay Side Body Panel (Qty 2)")
    return p, ([-57.0, 0.0, 0.0], [57.0, 4.0, 80.0])


def build_assembly_and_validate(mcp: SolidCraftMCPSession, part_reports: list) -> dict:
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

    # 1. Aluminium ladder frame: 2x side_rail + 2x cross_member (rotated 90 deg about Z)
    add("component.insert_design", path=str(parts_dir / "side_rail.scprt"), translate=[0.0, -109.0, 0.0])
    add("component.insert_design", path=str(parts_dir / "side_rail.scprt"), reuse=True, translate=[0.0, 109.0, 0.0])
    add("component.insert_design", path=str(parts_dir / "cross_member.scprt"), matrix=rot_z_matrix(90.0, -66.0, 0.0, 0.0))
    add("component.insert_design", path=str(parts_dir / "cross_member.scprt"), reuse=True, matrix=rot_z_matrix(90.0, 66.0, 0.0, 0.0))

    # 2. 4x Motor L-brackets, 4x 37D motor envelopes, 4x D-shaft hubs, 4x 100 mm wheels
    wheel_coords = [
        ("FL", -1, -1),
        ("RL", 1, -1),
        ("FR", -1, 1),
        ("RR", 1, 1),
    ]
    for idx, (tag, sx, sy) in enumerate(wheel_coords):
        ang_z = 0.0 if sy == 1 else 180.0
        add("component.insert_design", path=str(parts_dir / "motor_mount.scprt"),
            reuse=(idx > 0), matrix=rot_z_matrix(ang_z, sx * 115.0, sy * 121.0, 3.0))
    for idx, (tag, sx, sy) in enumerate(wheel_coords):
        rx = 90.0 if sy == -1 else -90.0
        add("component.insert_design", path=str(parts_dir / "motor_37d_envelope.scprt"),
            reuse=(idx > 0), matrix=rot_x_matrix(rx, sx * 115.0, sy * 121.0, 26.0))
    for idx, (tag, sx, sy) in enumerate(wheel_coords):
        rx = 90.0 if sy == -1 else -90.0
        add("component.insert_design", path=str(parts_dir / "wheel_hub.scprt"),
            reuse=(idx > 0), matrix=rot_x_matrix(rx, sx * 115.0, sy * 129.0, 26.0))
    for idx, (tag, sx, sy) in enumerate(wheel_coords):
        rx = 90.0 if sy == -1 else -90.0
        add("component.insert_design", path=str(parts_dir / "wheel.scprt"),
            reuse=(idx > 0), matrix=rot_x_matrix(rx, sx * 115.0, sy * 129.0, 26.0))

    # 3. Battery tray, 4x 60 mm deck standoffs, electronics deck, Pi 5, ESP32, camera, ToF, LiDAR, bumpers, side panels
    add("component.insert_design", path=str(parts_dir / "battery_tray.scprt"), translate=[0.0, 0.0, 24.0])
    stand_pts = [(-66.0, -78.0), (-66.0, 78.0), (66.0, -78.0), (66.0, 78.0)]
    for idx, (sx, sy) in enumerate(stand_pts):
        add("component.insert_design", path=str(parts_dir / "deck_standoff.scprt"),
            reuse=(idx > 0), translate=[sx, sy, 24.0])
    add("component.insert_design", path=str(parts_dir / "electronics_tray.scprt"), translate=[0.0, 0.0, 84.0])
    add("component.insert_design", path=str(parts_dir / "pi5_mount.scprt"), translate=[70.0, 0.0, 90.0])
    add("component.insert_design", path=str(parts_dir / "esp32_mount.scprt"), translate=[-56.0, 0.0, 90.0])
    add("component.insert_design", path=str(parts_dir / "camera_mount.scprt"), translate=[-98.0, 0.0, 90.0])
    add("component.insert_design", path=str(parts_dir / "tof_bracket.scprt"), translate=[-172.5, 0.0, 30.0])
    add("component.insert_design", path=str(parts_dir / "lidar_mast.scprt"), translate=[0.0, 0.0, 90.0])
    add("component.insert_design", path=str(parts_dir / "lidar_plate.scprt"), translate=[0.0, 0.0, 160.0])
    add("component.insert_design", path=str(parts_dir / "bumper.scprt"), translate=[-165.0, 0.0, 0.0])
    add("component.insert_design", path=str(parts_dir / "bumper.scprt"), reuse=True, matrix=rot_z_matrix(180.0, 165.0, 0.0, 0.0))
    add("component.insert_design", path=str(parts_dir / "side_panel.scprt"), matrix=rot_z_matrix(180.0, 0.0, -121.0, 4.0))
    add("component.insert_design", path=str(parts_dir / "side_panel.scprt"), reuse=True, translate=[0.0, 121.0, 4.0])

    # 4. Ground main left side rail & lock stationary structure + revolute wheel joints
    add("occurrence.ground", occurrence="side_rail:1", grounded=True)
    fixed_occurrences = [
        "side_rail:1", "side_rail:2",
        "cross_member:1", "cross_member:2",
        "motor_mount:1", "motor_mount:2", "motor_mount:3", "motor_mount:4",
        "motor_37d_envelope:1", "motor_37d_envelope:2", "motor_37d_envelope:3", "motor_37d_envelope:4",
        "battery_tray:1",
        "deck_standoff:1", "deck_standoff:2", "deck_standoff:3", "deck_standoff:4",
        "electronics_tray:1", "pi5_mount:1", "esp32_mount:1",
        "camera_mount:1", "tof_bracket:1",
        "lidar_mast:1", "lidar_plate:1",
        "bumper:1", "bumper:2",
        "side_panel:1", "side_panel:2",
    ]
    add("joint.rigid_group", occurrences=fixed_occurrences)

    for i, (tag, sx, sy) in enumerate(wheel_coords, start=1):
        add(
            "joint.as_built",
            type="revolute",
            name=f"Axle37D_{tag}",
            a=f"motor_37d_envelope:{i}",
            b=f"wheel_hub:{i}",
            at={"occurrence": f"motor_37d_envelope:{i}", "point": [sx * 115.0, sy * 129.0, 26.0], "z": [0.0, float(sy), 0.0]},
        )
        add(
            "joint.as_built",
            type="rigid",
            name=f"WheelBolts37D_{tag}",
            a=f"wheel_hub:{i}",
            b=f"wheel:{i}",
        )

    add("joint.motion_link", a="Axle37D_FL", b="Axle37D_RL", ratio=1.0)
    add("joint.motion_link", a="Axle37D_FR", b="Axle37D_RR", ratio=1.0)

    # 5. Coaxial Exploded Assembly View stored natively inside .scasm
    explode_moves = [
        {"occurrence": "side_rail:1", "translate": [0, -18, -22]},
        {"occurrence": "side_rail:2", "translate": [0, 18, -22]},
        {"occurrence": "cross_member:1", "translate": [-16, 0, -22]},
        {"occurrence": "cross_member:2", "translate": [16, 0, -22]},
        {"occurrence": "motor_37d_envelope:1", "translate": [-16, -10, 0]},
        {"occurrence": "motor_37d_envelope:2", "translate": [16, -10, 0]},
        {"occurrence": "motor_37d_envelope:3", "translate": [-16, 10, 0]},
        {"occurrence": "motor_37d_envelope:4", "translate": [16, 10, 0]},
        {"occurrence": "motor_mount:1", "translate": [-16, -36, 0]},
        {"occurrence": "motor_mount:2", "translate": [16, -36, 0]},
        {"occurrence": "motor_mount:3", "translate": [-16, 36, 0]},
        {"occurrence": "motor_mount:4", "translate": [16, 36, 0]},
        {"occurrence": "wheel_hub:1", "translate": [-16, -66, 0]},
        {"occurrence": "wheel_hub:2", "translate": [16, -66, 0]},
        {"occurrence": "wheel_hub:3", "translate": [-16, 66, 0]},
        {"occurrence": "wheel_hub:4", "translate": [16, 66, 0]},
        {"occurrence": "wheel:1", "translate": [-16, -102, 0]},
        {"occurrence": "wheel:2", "translate": [16, -102, 0]},
        {"occurrence": "wheel:3", "translate": [-16, 102, 0]},
        {"occurrence": "wheel:4", "translate": [16, 102, 0]},
        {"occurrence": "battery_tray:1", "translate": [0, 0, 18]},
        {"occurrence": "deck_standoff:1", "translate": [-14, -14, 34]},
        {"occurrence": "deck_standoff:2", "translate": [-14, 14, 34]},
        {"occurrence": "deck_standoff:3", "translate": [14, -14, 34]},
        {"occurrence": "deck_standoff:4", "translate": [14, 14, 34]},
        {"occurrence": "electronics_tray:1", "translate": [0, 0, 56]},
        {"occurrence": "pi5_mount:1", "translate": [24, 0, 102]},
        {"occurrence": "esp32_mount:1", "translate": [-16, 0, 102]},
        {"occurrence": "camera_mount:1", "translate": [-36, 0, 106]},
        {"occurrence": "tof_bracket:1", "translate": [-64, 0, 22]},
        {"occurrence": "lidar_mast:1", "translate": [0, 0, 104]},
        {"occurrence": "lidar_plate:1", "translate": [0, 0, 156]},
        {"occurrence": "bumper:1", "translate": [-68, 0, 0]},
        {"occurrence": "bumper:2", "translate": [68, 0, 0]},
        {"occurrence": "side_panel:1", "translate": [0, -78, 12]},
        {"occurrence": "side_panel:2", "translate": [0, 78, 12]},
    ]
    add("explode.create", name="Exploded Assembly", moves=explode_moves)
    add("document.metadata.set", values={
        "part_number": "C2-ASM-001",
        "description": "Rugged 37D 4WD Rover — Complete Constrained SolidCraft Assembly",
    })

    asm_script = scripts_dir / "rugged_rover_assembly.json"
    asm_script.write_text(json.dumps({"commands": cmds}, indent=2) + "\n")

    mcp.execute("file.new", name="rugged_rover_assembly")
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
            {"point": [-115.0, -145.0, -24.0]},
            {"point": [115.0, -145.0, -24.0]},
            {"point": [-115.0, 145.0, -24.0]},
            {"point": [115.0, 145.0, -24.0]},
        ],
    )

    mcp.execute(
        "motion.study",
        name="FullWheelTurn360",
        steps=24,
        keys=[
            {"joint": "Axle37D_FL", "points": [[0, 0], [24, 360]]},
            {"joint": "Axle37D_FR", "points": [[0, 0], [24, 360]]},
        ],
    )
    motion_int_res = mcp.execute(
        "motion.interference",
        study="FullWheelTurn360",
        occurrences=["wheel:1", "wheel:2", "wheel:3", "wheel:4"],
        against=[
            "side_rail:1", "side_rail:2",
            "motor_mount:1", "motor_mount:2", "motor_mount:3", "motor_mount:4",
            "electronics_tray:1", "bumper:1", "bumper:2", "side_panel:1", "side_panel:2",
        ],
        budget_s=60,
    )

    scasm_path = OUT_ROOT / "rugged_rover_assembly.scasm"
    mcp.execute("file.save", path=str(scasm_path))
    mcp.execute("file.export", path=str(step_dir / "rugged_rover_assembly.step"))
    mcp.execute("file.export", path=str(stl_dir / "rugged_rover_assembly.stl"))

    mcp.execute("doc.open", path=str(parts_dir / "side_rail.scprt"))
    param_check = mcp.call_tool("check_parameters", {"set": {"RAIL_L": "350 mm"}})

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
        ("02_front.png", "left", None),
        ("03_rear.png", "right", None),
        ("04_left.png", "front", None),
        ("05_right.png", "back", None),
        ("06_top.png", "top", None),
    ]
    for fname, vname, sc in views:
        snapshot_cli(scasm_path, renders_dir / fname, view=vname, script_path=sc)

    exp_script = scripts_dir / "view_exploded.json"
    exp_script.write_text(json.dumps({"commands": [
        {"command": "explode.show", "params": {"view": "Exploded Assembly"}}
    ]}, indent=2) + "\n")
    snapshot_cli(scasm_path, renders_dir / "07_exploded.png", view="iso", script_path=exp_script)

    hide_prefixes = (
        "ElectronicsTray", "Pi5Mount", "Esp32Mount",
        "RuggedCameraMount", "LidarMast", "LidarPlate", "SidePanel",
    )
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
        "vehicle": "Car 2 — Rugged 37D 4WD Rover",
        "native_assembly": "rugged_rover_assembly.scasm",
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
            "tested": "side_rail.scprt RAIL_L = 350 mm",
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
        (make_side_rail, True),
        (make_cross_member, True),
        (make_motor_mount, True),
        (make_motor_37d_envelope, False),
        (make_wheel_hub, True),
        (make_wheel, True),
        (make_wheel_bearing_block, True),
        (make_battery_tray, True),
        (make_deck_standoff, True),
        (make_electronics_tray, True),
        (make_pi5_mount, True),
        (make_esp32_mount, True),
        (make_camera_mount, True),
        (make_tof_bracket, True),
        (make_lidar_mast, True),
        (make_lidar_plate, True),
        (make_bumper, True),
        (make_side_panel, True),
    ]
    with SolidCraftMCPSession() as mcp:
        part_reports = []
        for fn, printable in builders:
            part, expected_bbox = fn()
            rep = mcp.build_and_verify_part(part, OUT_ROOT, expected_bbox, printable=printable)
            part_reports.append(rep)
            print(f"[Car 2 Part OK] {rep['part']}: extents={rep['extents_mm']} mm, sketches={rep['sketch_count']} (all dof=0), features={rep['feature_count']}, print_face={rep['print_face']}", flush=True)

        asm_rep = build_assembly_and_validate(mcp, part_reports)
        print(f"[Car 2 Assembly OK] extents={asm_rep['assembly_bounds_mm']['extents']} mm, bodies={asm_rep['total_bodies']}, interferences={asm_rep['static_interference']['count']}, wheel_360_clear={asm_rep['kinematics']['wheel_360_sweep_clear']}, mass={asm_rep['estimated_mass_g']} g")


if __name__ == "__main__":
    main()
