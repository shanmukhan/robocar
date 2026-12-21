#!/usr/bin/env python3
"""
Step 4 — Structural Deck Standoffs, Dedicated Upper Electronics Deck (with Separate Logic/Power
Routing & Rear Main Power Switch Bulkhead), Removable ESP32-C3 Mini Carrier, and Semi-Open Upper Cover.
"""
from car3_common import OUT_ROOT, PartScript, SolidCraftMCPSession


def make_deck_standoff() -> tuple[PartScript, tuple]:
    p = PartScript("deck_standoff")
    p.param("STAND_D", "8 mm", "Inter-deck structural pillar outer diameter", favorite=True)
    p.param("STAND_H", "36 mm", "Inter-deck clear height (40 mm deck datum - 4 mm base)", favorite=True)
    p.param("M3_D", "3.4 mm", "M3 through-bolt / insert pilot bore")
    p.material("PETG_Amber", 1.27, "#b45309", metallic=0.18, roughness=0.36)

    p.sketch("DeckStandSk", plane="XY")
    p.circle("0 mm", "0 mm", "STAND_D")
    p.circle("0 mm", "0 mm", "M3_D")
    p.end_sketch()
    p.extrude("DeckStandExt", "STAND_H", body_name="DeckStandoff")

    p.assign_material("DeckStandoff", "PETG_Amber")
    p.print_face("DeckStandoff", [2.8, 0, 0])
    p.metadata("R3-09", "36 mm Structural Inter-Deck Standoff Pillar (Qty 4)")
    return p, ([-4.0, -4.0, 0.0], [4.0, 4.0, 36.0])


def make_electronics_deck() -> tuple[PartScript, tuple]:
    p = PartScript("electronics_deck")
    p.param("DECK_L", "120 mm", "Configurable upper electronics deck length (112..136 mm)", favorite=True)
    p.param("DECK_W", "98 mm", "Configurable upper electronics deck width (90..104 mm)", favorite=True)
    p.param("DECK_T", "3.5 mm", "Upper electronics deck thickness (3..5 mm)", favorite=True)
    p.param("CORNER_R", "5 mm", "Rounded deck corner radius")
    p.param("STAND_X", "32.5 mm", "Lower standoff X offset")
    p.param("STAND_Y", "43.5 mm", "Lower standoff Y offset")
    p.param("UP_STAND_X", "52 mm", "Upper cover pillar X offset")
    p.param("UP_STAND_Y", "41 mm", "Upper cover pillar Y offset")
    p.param("SW_W", "19.2 mm", "KCD11 panel-mount main power rocker switch cutout width", favorite=True)
    p.param("SW_H", "13 mm", "KCD11 panel-mount main power rocker switch cutout height", favorite=True)
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.param("M25_D", "2.9 mm", "M2.5 clearance bore for optional companion camera/Pi Zero board")
    p.material("PETG_Slate", 1.27, "#334155", metallic=0.10, roughness=0.36)

    # 1. Main deck plate
    p.sketch("ElectronicsDeckSk", plane="XY")
    p.rounded_rect("-DECK_L/2", "-DECK_W/2", "DECK_L/2", "DECK_W/2", "CORNER_R")
    # Separate Left (-Y) Logic/Sensor Harness Aperture & Right (+Y) High-Current Power/BMS Aperture
    p.center_rect("-26 mm", "-11 mm", "12 mm", "18 mm")
    p.center_rect("2 mm", "19 mm", "14 mm", "18 mm")
    # Coaxial 2.4 GHz RF Antenna Keep-Out Window under ESP32-C3 Mini forward antenna
    p.center_rect("18 mm", "-18.5 mm", "12 mm", "16 mm")
    # Dual Motor Driver Bay Cooling Vents (Left & Right forward bays)
    for sy in ("-1", "1"):
        for vy in (24, 32):
            p.center_rect("-14 mm", f"({sy})*{vy} mm", "18 mm", "3.6 mm")
    # DC-DC Buck Converter Bay Cooling Vent (Rear-Right Power Zone)
    p.center_rect("31 mm", "25.5 mm", "20 mm", "4.5 mm")
    p.end_sketch()
    p.extrude("ElectronicsDeckExt", "DECK_T", body_name="ElectronicsDeck")

    # 2. Forward Camera Tilt & CSI Ribbon-Cable Clearance Notch (X = -60..-53.5, Y = -17.5..+17.5)
    p.sketch("FrontCamNotchSk", plane="XY")
    p.rect("-DECK_L/2 - 1 mm", "-17.5 mm", "-DECK_L/2 + 6.5 mm", "17.5 mm")
    # 4x Corner Motor-Wire Routing Notches on lateral edges (X = +-43, Y = +-46.5..+-50)
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.center_rect(f"({sx})*43 mm", f"({sy})*(DECK_W/2)", "8 mm", "5 mm")
    p.end_sketch()
    p.extrude("FrontCamNotchCut", "DECK_T + 1 mm", operation="cut")

    # 3. Integral Rear-Right Main Power Switch Bulkhead Panel (X = 56.5..60.0, Y = 12..35.5, Z = 3.5..21.5)
    p.sketch("SwitchBulkheadSk", plane="XY", offset="DECK_T")
    p.rounded_rect("DECK_L/2 - 3.5 mm", "12 mm", "DECK_L/2", "35.5 mm", "1.2 mm")
    p.end_sketch()
    p.extrude("SwitchBulkheadExt", "18 mm", operation="join")

    # Cut KCD11 main power rocker switch aperture on YZ plane (x = +Y, y = +Z)
    p.sketch("SwitchCutoutSk", plane="YZ", offset="DECK_L/2 - 4.5 mm")
    p.center_rect("23.75 mm", "12.5 mm", "SW_W", "SW_H")
    p.end_sketch()
    p.extrude("SwitchCutoutCut", "6 mm", operation="cut")

    # 4. All precision mounting holes & tie slots on upper electronics deck
    p.sketch("DeckMountGridSk", plane="XY", offset="DECK_T")
    # 4x Lower deck standoffs & 4x Upper cover standoffs
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*STAND_X", f"({sy})*STAND_Y", "M3_D")
            p.circle(f"({sx})*UP_STAND_X", f"({sy})*UP_STAND_Y", "M3_D")
    # 4x Camera tilt base vibration-isolated M3 holes
    for cy in (-20.5, 20.5):
        p.circle("-55 mm", f"{cy} mm", "M3_D")
    for cy in (-15, 15):
        p.circle("-42 mm", f"{cy} mm", "M3_D")
    # 4x Removable ESP32-C3 Mini carrier M3 holes
    for ex in (18, 48):
        for ey in (-33.7, -3.3):
            p.circle(f"{ex} mm", f"{ey} mm", "M3_D")
    # Dual Motor Driver adjustable M3 grids + zip-tie slots (Left & Right forward bays)
    for sy in ("-1", "1"):
        for dx in (-26, -2):
            for dy in (20, 36):
                p.circle(f"{dx} mm", f"({sy})*{dy} mm", "M3_D")
        for ty in (17, 39):
            p.center_rect("-14 mm", f"({sy})*{ty} mm", "12 mm", "2.2 mm")
    # Rear-Right DC-DC Buck Converter M3 grid + Main Fuse tie-downs + Power Distribution / ADC Sense holes
    for bx in (17, 45):
        for by in (18, 33):
            p.circle(f"{bx} mm", f"{by} mm", "M3_D")
    p.circle("36 mm", "7.5 mm", "M3_D")
    p.center_rect("36 mm", "2.5 mm", "10 mm", "2.4 mm")
    p.center_rect("36 mm", "12.5 mm", "10 mm", "2.4 mm")
    p.circle("-8 mm", "4 mm", "M3_D")
    p.circle("8 mm", "4 mm", "M3_D")
    # Companion camera processor (ESP32-S3-CAM / Pi Zero 2 W 58x23 mm) M2.5 reserve holes on center-left
    for px in (-38, 20):
        for py in (-44.5, -21.5):
            if not (px == 20 and py == -21.5):  # (-38..-38, etc.) keep clear of ESP32-C3 carrier bolt at (18, -33.7)
                p.circle(f"{px} mm", f"{py} mm", "M25_D")
    p.end_sketch()
    p.extrude("DeckMountGridCut", "DECK_T + 1 mm", operation="cut", direction="negative")

    p.assign_material("ElectronicsDeck", "PETG_Slate")
    p.print_face("ElectronicsDeck", [0, 0, 0])
    p.metadata("R3-10", "Dedicated Upper Electronics Deck with Separate Logic/Power Routing & Switch Bulkhead")
    return p, ([-60.0, -49.0, 0.0], [60.0, 49.0, 21.5])


def make_esp32_c3_mount() -> tuple[PartScript, tuple]:
    p = PartScript("esp32_c3_mount")
    p.param("C3_PCB_L", "34.6 mm", "ESP32-C3 Mini PCB pocket length (34.6 LOLIN C3 Mini / 22.8 SuperMini)", favorite=True)
    p.param("C3_PCB_W", "25.7 mm", "ESP32-C3 Mini PCB pocket width (25.7 LOLIN C3 Mini / 18.3 SuperMini)", favorite=True)
    p.param("CARRIER_L", "46 mm", "Removable carrier outer length", favorite=True)
    p.param("CARRIER_W", "36 mm", "Removable carrier outer width", favorite=True)
    p.param("BASE_T", "3 mm", "Carrier base plate thickness")
    p.param("RIM_H", "6 mm", "Total PCB cradle wall height")
    p.param("USB_CUT_W", "14 mm", "Rear USB-C cable overmold access opening width")
    p.param("BOLT_X", "15 mm", "Deck M3 bolt X offset")
    p.param("BOLT_Y", "15.2 mm", "Deck M3 bolt Y offset (outside PCB pocket)")
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.param("M2_D", "2.2 mm", "M2 PCB corner screw pilot hole")
    p.material("PETG_Orange", 1.27, "#f97316", metallic=0.08, roughness=0.36)

    # 1. Carrier base + perimeter retention rim
    p.sketch("C3CarrierBaseSk", plane="XY")
    p.rounded_rect("-CARRIER_L/2", "-CARRIER_W/2", "CARRIER_L/2", "CARRIER_W/2", "3 mm")
    p.end_sketch()
    p.extrude("C3CarrierBaseExt", "RIM_H", body_name="Esp32C3Mount")

    # 2. Cut outer mounting bolt ledges down to BASE_T (Y outside +-13.8 mm, and front X < -15 mm)
    p.sketch("C3FlangeStepSk", plane="XY", offset="BASE_T")
    p.rect("-CARRIER_L/2 - 1 mm", "13.8 mm", "CARRIER_L/2 + 1 mm", "CARRIER_W/2 + 1 mm")
    p.rect("-CARRIER_L/2 - 1 mm", "-CARRIER_W/2 - 1 mm", "CARRIER_L/2 + 1 mm", "-13.8 mm")
    p.rect("-CARRIER_L/2 - 1 mm", "-14 mm", "-15.5 mm", "14 mm")
    p.end_sketch()
    p.extrude("C3FlangeStepCut", "RIM_H", operation="cut")

    # 3. Cut ESP32-C3 Mini PCB pocket (X = -13.6..+21.0, centered at X = +3.7 mm so USB-C sits at rear +X!)
    p.sketch("C3PcbPocketSk", plane="XY", offset="BASE_T")
    p.rect("3.7 mm - C3_PCB_L/2", "-C3_PCB_W/2", "3.7 mm + C3_PCB_L/2", "C3_PCB_W/2")
    p.end_sketch()
    p.extrude("C3PcbPocketCut", "RIM_H", operation="cut")

    # 4. Header-pin solder clearance troughs (0.9 in = 22.86 mm row spacing -> Y = +-11.43 mm, depth 1.3 mm)
    p.sketch("C3PinTroughsSk", plane="XY", offset="BASE_T - 1.3 mm")
    for sy in ("-1", "1"):
        p.center_rect("3.7 mm", f"({sy})*11.43 mm", "28 mm", "3.2 mm")
    p.end_sketch()
    p.extrude("C3PinTroughsCut", "2 mm", operation="cut")

    # 5. Rear (+X) wide USB-C cable plug access opening
    p.sketch("C3UsbPortSk", plane="XY", offset="1.8 mm")
    p.rect("19 mm", "-USB_CUT_W/2", "CARRIER_L/2 + 1 mm", "USB_CUT_W/2")
    p.end_sketch()
    p.extrude("C3UsbPortCut", "RIM_H", operation="cut")

    # 6. Forward (-X) 2.4 GHz Antenna RF Keep-Out Window + 4x M3 deck holes + 2x M2 holes + strap slots
    p.sketch("C3HolesAntSk", plane="XY", offset="RIM_H")
    # Coaxial RF cutout at local X = -15.0 mm (world 33 - 15 = +18.0 mm!)
    p.center_rect("-15 mm", "0 mm", "10 mm", "16 mm")
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*BOLT_X", f"({sy})*BOLT_Y", "M3_D")
    # 2x M2 holes for LOLIN C3 Mini v2.1.0 mounting ears + central silicone-band retention slots
    for sy in (-10.2, 10.2):
        p.circle("18.5 mm", f"{sy} mm", "M2_D")
    for sy in (-7.5, 7.5):
        p.center_rect("3.7 mm", f"{sy} mm", "14 mm", "2.2 mm")
    p.end_sketch()
    p.extrude("C3HolesAntCut", "RIM_H + 1 mm", operation="cut", direction="negative")

    p.assign_material("Esp32C3Mount", "PETG_Orange")
    p.print_face("Esp32C3Mount", [0, 0, 0])
    p.metadata("R3-11", "Removable ESP32-C3 Mini Carrier with Rear USB-C Access & RF Antenna Keep-Out")
    return p, ([-23.0, -18.0, 0.0], [23.0, 18.0, 6.0])


def make_upper_standoff() -> tuple[PartScript, tuple]:
    p = PartScript("upper_standoff")
    p.param("UP_STAND_D", "7.5 mm", "Upper cover standoff outer diameter")
    p.param("UP_STAND_H", "22 mm", "Semi-open electronics bay clear height", favorite=True)
    p.param("M3_D", "3.4 mm", "M3 through-bore")
    p.material("PETG_Amber", 1.27, "#d97706", metallic=0.18, roughness=0.36)

    p.sketch("UpStandSk", plane="XY")
    p.circle("0 mm", "0 mm", "UP_STAND_D")
    p.circle("0 mm", "0 mm", "M3_D")
    p.end_sketch()
    p.extrude("UpStandExt", "UP_STAND_H", body_name="UpperStandoff")

    p.assign_material("UpperStandoff", "PETG_Amber")
    p.print_face("UpperStandoff", [2.6, 0, 0])
    p.metadata("R3-12", "22 mm Semi-Open Electronics Cover Standoff Pillar (Qty 4)")
    return p, ([-3.75, -3.75, 0.0], [3.75, 3.75, 22.0])


def make_upper_cover() -> tuple[PartScript, tuple]:
    p = PartScript("upper_cover")
    p.param("COVER_L", "114 mm", "Removable upper protective cover length", favorite=True)
    p.param("COVER_W", "92 mm", "Removable upper protective cover width", favorite=True)
    p.param("COVER_T", "3 mm", "Upper protective cover thickness")
    p.param("UP_STAND_X", "52 mm", "Cover corner pillar X offset")
    p.param("UP_STAND_Y", "41 mm", "Cover corner pillar Y offset")
    p.param("LIDAR_CX", "6 mm", "LiDAR mount center X offset")
    p.param("LIDAR_SPAN", "40 mm", "LiDAR riser square mounting pitch (40x40 mm)", favorite=True)
    p.param("LIDAR_PORT_D", "18 mm", "Central LiDAR cable conduit bore")
    p.param("M3_D", "3.4 mm", "M3 clearance bore")
    p.material("PETG_SlateLight", 1.27, "#475569", metallic=0.12, roughness=0.34)

    p.sketch("UpperCoverSk", plane="XY")
    p.rounded_rect("-COVER_L/2", "-COVER_W/2", "COVER_L/2", "COVER_W/2", "5 mm")
    # Central LiDAR cable conduit bore
    p.circle("LIDAR_CX", "0 mm", "LIDAR_PORT_D")
    # ESP32-C3 Mini BOOT & RESET button top finger/stylus access window (centered over rear of C3 Mini!)
    p.rounded_rect("36 mm", "-26.5 mm", "53 mm", "-10.5 mm", "2.5 mm")
    # Cooling louvers over Left & Right motor drivers (Y = +-28, +-33.5 -> well clear of LiDAR risers at Y = +-20!)
    for sy in ("-1", "1"):
        for ly in (28, 33.5):
            p.center_rect("-16 mm", f"({sy})*{ly} mm", "22 mm", "3.2 mm")
    # Cooling louvers over Rear-Right Buck Converter / Power bay
    for ly in (28, 33.5):
        p.center_rect("28 mm", f"{ly} mm", "20 mm", "3.2 mm")
    # 4x Upper standoff corner M3 holes + 4x LiDAR expansion riser M3 holes
    for sx in ("-1", "1"):
        for sy in ("-1", "1"):
            p.circle(f"({sx})*UP_STAND_X", f"({sy})*UP_STAND_Y", "M3_D")
            p.circle(f"LIDAR_CX + ({sx})*(LIDAR_SPAN/2)", f"({sy})*(LIDAR_SPAN/2)", "M3_D")
    p.end_sketch()
    p.extrude("UpperCoverExt", "COVER_T", body_name="UpperCover")

    # Forward camera assembly clearance bay cutout (X = -57..-44, Y = -25..+25)
    p.sketch("CoverCamBaySk", plane="XY")
    p.rect("-COVER_L/2 - 1 mm", "-25 mm", "-44 mm", "25 mm")
    p.end_sketch()
    p.extrude("CoverCamBayCut", "COVER_T + 1 mm", operation="cut")

    p.assign_material("UpperCover", "PETG_SlateLight")
    p.print_face("UpperCover", [25, 0, 0])
    p.metadata("R3-13", "Removable Semi-Open Ventilated Upper Electronics Cover with Button Access")
    return p, ([-57.0, -46.0, 0.0], [57.0, 46.0, 3.0])


if __name__ == "__main__":
    with SolidCraftMCPSession() as mcp:
        for fn, pr in [
            (make_deck_standoff, True),
            (make_electronics_deck, True),
            (make_esp32_c3_mount, True),
            (make_upper_standoff, True),
            (make_upper_cover, True),
        ]:
            part, bbox = fn()
            rep = mcp.build_and_verify_part(part, OUT_ROOT, bbox, printable=pr)
            print(f"[Stage 3 OK] {rep['part']}: extents={rep['extents_mm']} sketches={rep['sketch_count']}(dof=0) print_face={rep['print_face']}")
