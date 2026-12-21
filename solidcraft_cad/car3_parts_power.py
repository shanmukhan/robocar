#!/usr/bin/env python3
"""
Step 3 — Rear-Extractable Removable Battery Tray, Adjustable 3S Placeholder Battery Volume,
Separate Dedicated 3S BMS Mounting Plate, and Heat-Set Insert / D-Shaft Fit Calibration Coupon.
"""
from car3_common import OUT_ROOT, PartScript, SolidCraftMCPSession


def make_battery_tray() -> tuple[PartScript, tuple]:
    p = PartScript("battery_tray")
    p.param("BATT_CAV_L", "76 mm", "Configurable internal battery cavity length (55..76 mm)", favorite=True)
    p.param("BATT_CAV_W", "36 mm", "Configurable internal battery cavity width (26..36 mm)", favorite=True)
    p.param("WALL_T", "2 mm", "Tray sidewall thickness")
    p.param("FLOOR_T", "2.4 mm", "Solid tray floor thickness")
    p.param("TRAY_H", "10 mm", "Tray retention sidewall height", favorite=True)
    p.param("CAV_CENTER_X", "4 mm", "Longitudinal cavity center offset")
    p.param("LATCH_X", "64 mm", "Rear accessible M3 latch screw X coordinate")
    p.param("LATCH_Y", "12 mm", "Rear accessible M3 latch screw Y offset")
    p.param("M3_D", "3.4 mm", "M3 latch screw clearance diameter")
    p.material("PETG_Orange", 1.27, "#ea580c", metallic=0.08, roughness=0.36)

    # 1. Main battery sled body (X = -36..+44, Y = -20..+20, Z = 0..10)
    p.sketch("TrayBodySk", plane="XY")
    p.rounded_rect(
        "CAV_CENTER_X - BATT_CAV_L/2 - WALL_T", "-(BATT_CAV_W/2 + WALL_T)",
        "CAV_CENTER_X + BATT_CAV_L/2 + WALL_T", "BATT_CAV_W/2 + WALL_T",
        "3 mm",
    )
    p.end_sketch()
    p.extrude("TrayBodyExt", "TRAY_H", body_name="BatteryTray")

    # 2. Rear slide-out latch tongue (X = +42..+70, Y = -17.5..+17.5, Z = 0..3.0)
    p.sketch("TrayTongueSk", plane="XY")
    p.rounded_rect("CAV_CENTER_X + BATT_CAV_L/2", "-17.5 mm", "70 mm", "17.5 mm", "3 mm")
    p.end_sketch()
    p.extrude("TrayTongueExt", "3 mm", operation="join")

    # 3. Integrated rear pull-handle grip lip (X = 67.5..70.0, Y = -9..+9, Z = 0..10)
    p.sketch("TrayHandleSk", plane="XY")
    p.rounded_rect("67.5 mm", "-9 mm", "70 mm", "9 mm", "1 mm")
    p.end_sketch()
    p.extrude("TrayHandleExt", "TRAY_H", operation="join")

    # 4. Open-top battery pocket cut above solid 2.4 mm floor
    p.sketch("TrayPocketSk", plane="XY", offset="FLOOR_T")
    p.rect(
        "CAV_CENTER_X - BATT_CAV_L/2", "-BATT_CAV_W/2",
        "CAV_CENTER_X + BATT_CAV_L/2", "BATT_CAV_W/2",
    )
    p.end_sketch()
    p.extrude("TrayPocketCut", "TRAY_H", operation="cut")

    # 5. Rear XT30 / balance-lead protected cable exit notch + front ventilation notch
    p.sketch("TrayWireNotchSk", plane="XY", offset="FLOOR_T + 0.6 mm")
    p.rect("CAV_CENTER_X + BATT_CAV_L/2 - 1 mm", "-8 mm", "CAV_CENTER_X + BATT_CAV_L/2 + WALL_T + 1 mm", "8 mm")
    p.rect("CAV_CENTER_X - BATT_CAV_L/2 - WALL_T - 1 mm", "-7 mm", "CAV_CENTER_X - BATT_CAV_L/2 + 1 mm", "7 mm")
    p.end_sketch()
    p.extrude("TrayWireNotchCut", "TRAY_H", operation="cut")

    # 6. Captive Velcro strap floor slots + rear M3 thumb/socket latch holes
    p.sketch("TraySlotsHolesSk", plane="XY", offset="TRAY_H")
    for sx in (-16, 16):
        for sy in (-14, 14):
            p.center_rect(f"{sx} mm", f"{sy} mm", "10 mm", "4.2 mm")
    for sy in ("-1", "1"):
        p.circle("LATCH_X", f"({sy})*LATCH_Y", "M3_D")
    p.end_sketch()
    p.extrude("TraySlotsHolesCut", "TRAY_H + 1 mm", operation="cut", direction="negative")

    # 7. Under-floor recessed Velcro strap grooves (Z = 0..1.1 mm at X = -16, +16) so strap slides smoothly
    p.sketch("UnderStrapGrooveSk", plane="XY")
    for sx in (-16, 16):
        p.center_rect(f"{sx} mm", "0 mm", "10.6 mm", "32 mm")
    p.end_sketch()
    p.extrude("UnderStrapGrooveCut", "1.1 mm", operation="cut")

    p.assign_material("BatteryTray", "PETG_Orange")
    p.print_face("BatteryTray", [0, 0, 0])
    p.metadata("R3-06", "Rear-Extractable Low-CoG Removable Battery Drawer Sled")
    return p, ([-36.0, -20.0, 0.0], [70.0, 20.0, 10.0])


def make_battery_pack_ref() -> tuple[PartScript, tuple]:
    p = PartScript("battery_pack_ref")
    p.param("BATT_PH_L", "72 mm", "Adjustable placeholder 3S flat battery length", favorite=True)
    p.param("BATT_PH_W", "34 mm", "Adjustable placeholder 3S flat battery width", favorite=True)
    p.param("BATT_PH_H", "20 mm", "Adjustable placeholder 3S flat battery height", favorite=True)
    p.material("LiIon_3S_Placeholder", 1.85, "#0284c7", metallic=0.15, roughness=0.32)

    p.sketch("BattPlaceholderSk", plane="XY")
    p.rounded_rect("-BATT_PH_L/2", "-BATT_PH_W/2", "BATT_PH_L/2", "BATT_PH_W/2", "3 mm")
    p.end_sketch()
    p.extrude("BattPlaceholderExt", "BATT_PH_H", body_name="BatteryPackRef")

    p.assign_material("BatteryPackRef", "LiIon_3S_Placeholder")
    p.metadata("R3-07", "Adjustable Placeholder 3S Li-ion Flat Battery Envelope (Reference Only — Do Not Print)")
    return p, ([-36.0, -17.0, 0.0], [36.0, 17.0, 20.0])


def make_bms_mount_plate() -> tuple[PartScript, tuple]:
    p = PartScript("bms_mount_plate")
    p.param("BMS_PH_L", "50 mm", "Configurable 3S BMS PCB length (40..50 mm)", favorite=True)
    p.param("BMS_PH_W", "18 mm", "Configurable 3S BMS PCB width (14..18 mm)", favorite=True)
    p.param("WALL", "1.8 mm", "BMS cradle perimeter lip thickness")
    p.param("FLOOR_T", "2.4 mm", "BMS carrier base thickness")
    p.param("SEAT_H", "3.8 mm", "Elevated PCB airflow ledge height")
    p.param("RIM_H", "6.5 mm", "Total BMS retention wall height", favorite=True)
    p.param("BOLT_X", "21 mm", "M3 chassis mounting bolt X offset")
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.material("PETG_Teal", 1.27, "#0d9488", metallic=0.10, roughness=0.36)

    # Outer footprint: (50 + 0.4 + 3.6) = 54.0 x (18 + 21.6 - 18 -> 21.6 mm: +-10.8 mm)
    p.sketch("BmsBaseSk", plane="XY")
    p.rounded_rect("-(BMS_PH_L/2 + WALL + 0.2 mm)", "-(BMS_PH_W/2 + WALL)",
                   "BMS_PH_L/2 + WALL + 0.2 mm", "BMS_PH_W/2 + WALL", "2 mm")
    # Central cooling slot between mounting bolts (24 x 8 mm)
    p.center_rect("0 mm", "0 mm", "24 mm", "8 mm")
    p.end_sketch()
    p.extrude("BmsBaseExt", "FLOOR_T", body_name="BmsMountPlate")

    # Perimeter retention lips + elevated corner PCB support ledges (Z = 2.4..3.8 mm)
    p.sketch("BmsSeatSk", plane="XY", offset="FLOOR_T")
    p.rect("-(BMS_PH_L/2 + WALL + 0.2 mm)", "BMS_PH_W/2 - 1.2 mm",
           "BMS_PH_L/2 + WALL + 0.2 mm", "BMS_PH_W/2 + WALL")
    p.rect("-(BMS_PH_L/2 + WALL + 0.2 mm)", "-(BMS_PH_W/2 + WALL)",
           "BMS_PH_L/2 + WALL + 0.2 mm", "-(BMS_PH_W/2 - 1.2 mm)")
    p.end_sketch()
    p.extrude("BmsSeatExt", "SEAT_H - FLOOR_T", operation="join")

    # Outer side retention walls (Z = 3.8..6.5 mm) with wire pass-through openings
    p.sketch("BmsRimSk", plane="XY", offset="SEAT_H")
    for sx in ("-1", "1"):
        p.rect(f"({sx})*8 mm", "BMS_PH_W/2 + 0.1 mm", f"({sx})*24 mm", "BMS_PH_W/2 + WALL")
        p.rect(f"({sx})*8 mm", "-(BMS_PH_W/2 + WALL)", f"({sx})*24 mm", "-(BMS_PH_W/2 + 0.1 mm)")
    p.end_sketch()
    p.extrude("BmsRimExt", "RIM_H - SEAT_H", operation="join")

    # 2x M3 chassis mounting holes + 4x zip-tie / silicone-strap slots
    p.sketch("BmsHolesSk", plane="XY", offset="RIM_H")
    for sx in ("-1", "1"):
        p.circle(f"({sx})*BOLT_X", "0 mm", "M3_D")
        for sy in ("-1", "1"):
            p.center_rect(f"({sx})*15 mm", f"({sy})*(BMS_PH_W/2 - 2.5 mm)", "3.2 mm", "1.8 mm")
    p.end_sketch()
    p.extrude("BmsHolesCut", "RIM_H + 1 mm", operation="cut", direction="negative")

    # Under-floor zip-tie channels (Z = 0..1.1 mm at X = +-15 mm)
    p.sketch("BmsUnderTieSk", plane="XY")
    for sx in (-15, 15):
        p.center_rect(f"{sx} mm", "0 mm", "3.4 mm", "16 mm")
    p.end_sketch()
    p.extrude("BmsUnderTieCut", "1.1 mm", operation="cut")

    p.assign_material("BmsMountPlate", "PETG_Teal")
    p.print_face("BmsMountPlate", [0, 7, 0])
    p.metadata("R3-08", "Dedicated Ventilated 3S BMS Mounting Plate (Isolated from Moving Parts)")
    return p, ([-27.0, -10.8, 0.0], [27.0, 10.8, 6.5])


def make_fit_calibration_coupon() -> tuple[PartScript, tuple]:
    p = PartScript("fit_calibration_coupon")
    p.param("COUPON_L", "68 mm", "Calibration gauge length")
    p.param("COUPON_W", "22 mm", "Calibration gauge width")
    p.param("COUPON_T", "6 mm", "Calibration gauge thickness (supports 5.7 mm M3 heat-set inserts)")
    p.material("PETG_Amber", 1.27, "#d97706", metallic=0.10, roughness=0.35)

    p.sketch("CouponBaseSk", plane="XY")
    p.rounded_rect("-COUPON_L/2", "-COUPON_W/2", "COUPON_L/2", "COUPON_W/2", "2.5 mm")
    # Top row (Y = +5 mm): M3 clearance bores (3.2, 3.3, 3.4 mm)
    for idx, d in enumerate((3.2, 3.3, 3.4)):
        p.circle(f"{-22 + 14 * idx} mm", "5 mm", f"{d} mm")
    # Bottom row (Y = -5 mm): M3 heat-set insert melt bores (4.0, 4.2, 4.4 mm)
    for idx, d in enumerate((4.0, 4.2, 4.4)):
        p.circle(f"{-22 + 14 * idx} mm", "-5 mm", f"{d} mm")
    # Right side (X = +22 mm, Y = 0): N20 3.24 mm round trial bore (D-flat added next)
    p.circle("22 mm", "0 mm", "3.24 mm")
    p.end_sketch()
    p.extrude("CouponBaseExt", "COUPON_T", body_name="FitCalibrationCoupon")

    # Add identical D-flat key segment (X = 22 + 1.14 .. 22 + 2.5) to test N20 3mm D-shaft slip/press fit!
    p.sketch("CouponDKeySk", plane="XY")
    p.rect("23.14 mm", "-1.3 mm", "24.5 mm", "1.3 mm")
    p.end_sketch()
    p.extrude("CouponDKeyJoin", "COUPON_T", operation="join")

    p.assign_material("FitCalibrationCoupon", "PETG_Amber")
    p.print_face("FitCalibrationCoupon", [0, 0, 0])
    p.metadata("R3-22", "FDM Tolerance Gauge: M3 Clearance, M3 Heat-Set Insert & N20 3mm D-Shaft")
    return p, ([-34.0, -11.0, 0.0], [34.0, 11.0, 6.0])


if __name__ == "__main__":
    with SolidCraftMCPSession() as mcp:
        for fn, pr in [
            (make_battery_tray, True),
            (make_battery_pack_ref, False),
            (make_bms_mount_plate, True),
            (make_fit_calibration_coupon, True),
        ]:
            part, bbox = fn()
            rep = mcp.build_and_verify_part(part, OUT_ROOT, bbox, printable=pr)
            print(f"[Stage 2 OK] {rep['part']}: extents={rep['extents_mm']} sketches={rep['sketch_count']}(dof=0) print_face={rep['print_face']}")
