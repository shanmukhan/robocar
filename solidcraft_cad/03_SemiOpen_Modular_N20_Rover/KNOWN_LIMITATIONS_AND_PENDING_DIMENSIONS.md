# Known Limitations, Pending Component Dimensions & Physical Validation Checklist
## Semi-Open Modular 4WD Robotic Rover (`03_SemiOpen_Modular_N20_Rover`)

In accordance with rigorous mechanical and robotics engineering practice, no unverified vendor electronic dimensions have been fabricated, and no terrain capabilities are claimed solely from visual styling. All pending hardware measurements and physical validation gates required prior to final production printing are documented below.

---

## 1. Pending Hardware Specifications & Placeholder Dimensions to Finalize

Measure actual purchased hardware with digital calipers and update the corresponding top-level SolidCraft parameters (**Modify → Change Parameters**) before final assembly printing:

| Subsystem | Current CAD Placeholder / Configurable Default | Pending Physical Hardware Verification | SolidCraft Parameters to Update |
|---|---|---|---|
| **1. 12V N20 Geared DC Motors (×4)** | `12.0 × 10.0 × 9.0 mm` gearbox + `12.0 × 10.0 × 16.0 mm` can + `Ø3.0 × 8.5 mm` D-shaft (`1.00 mm` flat) | 1) Measure exact gearbox length (`7.5–11.0 mm` varies by gear ratio) and can length (longer if rear encoder fitted).<br>2) **Verify maximum permitted motor input voltage** (`12.6 V` for a fully charged 3S Li-ion pack vs `12.0 V` nominal) and **12V stall current** (`I_stall`, typically `0.5–1.6 A/motor`). | `n20_motor_bracket.scprt`: `N20_GBOX_L`, `N20_GBOX_W`, `N20_GBOX_H`, `N20_CAN_L`, `SIDE_CLR`, `AXIAL_CLR` |
| **2. Flat Rechargeable Battery Pack** | `72.0 × 34.0 × 20.0 mm` placeholder inside **`76.0 × 36.0 × 28.0 mm`** clear tray/bay cavity (`33.6 mm` to deck ceiling) | Select actual 3S Li-ion / 3S LiPo / 3S LiFePO4 flat pack; measure shrink-wrapped `L × W × H` **plus XT30 and 4-pin JST-XH balance lead bend radius** at full charge swell allowance (`+1.5 mm` thickness margin). | `battery_tray.scprt`: `BATT_CAV_L`, `BATT_CAV_W`, `TRAY_H` *(note: cavity width > `37 mm` requires widening `RAIL_GUIDE_Y0` on `lower_chassis.scprt`)* |
| **3. Dedicated 3S BMS Module** | **`50.0 × 18.0 mm`** ventilated cradle pocket (`54.0 × 21.6 mm` outer footprint) in lower-right bay | Confirm continuous discharge rating (`≥ 4 × I_stall` with safety factor, typically `10A–20A` 3S BMS with balance & short-circuit protection) and measure exact PCB `L × W × H`. | `bms_mount_plate.scprt`: `BMS_PH_L`, `BMS_PH_W` |
| **4. ESP32-C3 Mini Variant** | **`34.6 × 25.7 mm`** pocket (fits WEMOS/LOLIN C3 Mini `34.3 × 25.4 mm`) | Confirm exact purchased C3 board variant:<br>• **LOLIN C3 Mini:** `34.3 × 25.4 mm` (ready as-is)<br>• **ESP32-C3 SuperMini:** `22.52 × 18.00 mm`<br>• **Espressif C3-DevKitM-1:** `54.4 × 27.9 mm` | `esp32_c3_mount.scprt`: `C3_PCB_L`, `C3_PCB_W`, `CARRIER_L` |
| **5. Motor Driver Modules (×2 Dual or ×1 Quad)** | Two `36 × 28 × 20 mm` ventilated forward bays with `24 × 16 mm` M3 grids & zip-tie slots | Select driver **strictly after confirming N20 12V stall current & 12.6V supply voltage** (note: `DRV8833` is max `10.8 V` and **cannot** run directly off 3S `12.6 V`! Use **`TB6612FNG`** (`13.5 V` max, `1.2 A` cont / `3.2 A` peak) or **`2× DRV8871` / `TB67H450`** (`45 V` max) for 3S `12.6 V` systems). Measure carrier PCB hole pattern. | `electronics_deck.scprt`: forward driver bay M3 hole coordinates |
| **6. DC-DC Buck Converter, Switch & Fuse** | `28 × 15 mm` M3 buck grid + `19.2 × 13.0 mm` KCD11 rear rocker cutout + inline fuse tie-down | Measure delivered 12V→5V step-down module PCB holes, main fuse holder dimensions, and rocker/toggle switch panel cutout. | `electronics_deck.scprt`: `SW_W`, `SW_H`, buck M3 grid |
| **7. Camera & Companion Streamer** | Universal `42 × 28 mm` tilt cradle (`21.0 × 12.5 mm` Pi Cam M2 holes + S3-CAM slots) + left-deck M2.5 reserve | ESP32-C3 Mini lacks CSI/DVP camera interfaces for high-rate video streaming; confirm standalone **ESP32-S3-CAM** (e.g. XIAO ESP32S3 Sense / Waveshare S3-CAM) or **Raspberry Pi Zero 2 W + Pi Cam v3** companion architecture. | `camera_tilt_cradle.scprt`: `CRADLE_W`, `CRADLE_H`, `LENS_W`, `LENS_H` |
| **8. Ultrasonic Obstacle Sensor** | **`26.0 mm` pitch, `2 × Ø16.6 mm`** apertures (HC-SR04 / RCWL-1601 footprint) | **Logic-level caution:** ESP32-C3 GPIO is `3.3 V` only (`not` 5V-tolerant). Use **`3.3V`-compatible `RCWL-1601` / `HC-SR04P` / `US-100`**, or add a resistor divider / level shifter on `ECHO` if using a 5V-only `HC-SR04`. | `ultrasonic_bracket.scprt`: `US_PITCH`, `US_BORE_D` |
| **9. Future 360° LiDAR Module** | `86 × 86 mm` top platform (`Ø18 mm` cable conduit + `Ø30–76 mm` universal slots/holes) | Confirm future scanner model (e.g., LD19/LD06 `~45 g` vs RPLIDAR C1/A1 `~110–170 g`) to verify top-heavy CoG impact on steep side-slopes. | `lidar_expansion_plate.scprt`: `PLATE_SIZE`, `SLOT_R_IN`, `SLOT_R_OUT` |

---

## 2. Terrain, Mechanical & CAD Validation Limitations

1. **Honest Terrain Envelope (`12.0 mm` Flush Ground Clearance, `Ø50 × 16 mm` Wheels):**
   - **Indoor Tiles & Hard Floors:** Well suited; **TPU 95A printed tyres** (or moulded silicone tyre sleeves) are strongly recommended over rigid PETG tyres, which have low friction (`μ ≈ 0.25–0.35`) on smooth tile.
   - **Dry Packed Soil, Gravel (`≤ 8–10 mm`) & Short Trimmed Grass (`≤ 10–12 mm`):** Geometrically clear (`12.0 mm` flush underbody), **subject to physical N20 gear-ratio torque and skid-steer scrub-current testing**. Miniature N20 spur gearboxes are unsealed against fine abrasive grit and wet mud; add thin foam/tape dust seals over exposed N20 gear trains before outdoor soil trials.
   - **Tall/Thick Grass (`> 15 mm`), Coarse Stones (`> 12 mm`) & Deep Ruts:** **Outside capability envelope** for a compact `104 mm`-wheelbase N20 rover (`Ø50 mm` wheels will high-center on obstacles `> 12 mm`, and turf drag during skid-steer pivot turns can exceed miniature N20 gearbox tooth strength). For heavy outdoor turf/gravel, use the larger `02_Rugged_37D_Future_Proof` (`Ø100 mm` wheels, `24 mm` clearance) platform.
2. **Moderate Slopes (`10°–18°`):**
   - Static CAD centre of gravity (`[+0.37, +0.07, +21.35] mm`, `33.35 mm` above ground, `51.63 mm` tip-over margin) yields a theoretical static tip-over angle exceeding **`55°`**, meaning slope climbing is **100% traction- and motor-torque-limited, not tip-over-limited**. Actual climbable grade must be validated empirically with selected N20 gear ratio (recommend `1:100` to `1:150` at 12V for outdoor/slope torque vs speed balance) and loaded rover mass.
3. **No Structural FEA / Crash Certification in CAD:**
   - SolidCraft SMLib boolean interference (`0.000 mm³`) and kinematic motion studies verify geometric fit and clearance only; they do not replace physical layer-adhesion, drop, bumper-impact, or thermal testing on FDM-printed PETG/TPU parts.
4. **FDM Printer Calibration First (`fit_calibration_coupon.scprt`):**
   - Print `exports/stl/fit_calibration_coupon.stl` first (`0.20 mm` layer height, `4` perimeters, `25–35%` gyroid/cubic infill in PETG; `TPU 95A` recommended for `wheel_tyre`, `front_bumper`, `rear_bumper`, and `side_rail_guard`) to verify M3 clearance bores, soldering-iron melt fit of M3 brass heat-set inserts (`Ø4.0 / 4.2 / 4.4 mm`), and slip/clamp fit of the N20 `3.0 mm` D-shaft before printing all 4 wheels and brackets.
