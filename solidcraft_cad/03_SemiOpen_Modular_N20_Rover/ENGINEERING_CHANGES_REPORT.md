# Engineering Changes Report
## Redesign of `01_Cute_N20_4WD` → `03_SemiOpen_Modular_N20_Rover`

**Baseline Preserved:** All original OpenSCAD (`01_Cute_N20_4WD/`), SolidCraft (`solidcraft_cad/01_Cute_N20_4WD/`), and Rugged 37D (`02_Rugged_37D_Future_Proof/`, `solidcraft_cad/02_Rugged_37D_Future_Proof/`) files remain 100% untouched. The redesigned platform is delivered as a standalone native SolidCraft 0.64.0 CAD suite in `solidcraft_cad/03_SemiOpen_Modular_N20_Rover/`.

---

## 1. Preserved Original Dimensions vs Justified Redesign Modifications

No core chassis dimensions were silently altered. Every preserved datum and every engineered dimensional change is accounted for below:

| Parameter | Original (`01_Cute_N20_4WD`) | Redesigned (`03_SemiOpen_Modular_N20_Rover`) | Status & Engineering Justification |
|---|---:|---:|---|
| **Lower Chassis Length (`CHASSIS_L`)** | `150.0 mm` | **`150.0 mm`** | **Preserved exact (`0.0 mm` delta).** Corners upgraded from `R5` to `R6 mm` with flush underside screw recesses. |
| **Lower Chassis Width (`CHASSIS_W`)** | `105.0 mm` | **`105.0 mm`** | **Preserved exact (`0.0 mm` delta).** Added `2.5 mm` top battery-drawer guide rails. |
| **Lower Chassis Plate Thickness (`CHASSIS_T`)** | `4.0 mm` | **`4.0 mm`** | **Preserved exact (`0.0 mm` delta).** |
| **Wheelbase (`WHEELBASE`)** | `104.0 mm` (`X = ±52.0`) | **`104.0 mm`** (`X = ±52.0`) | **Preserved exact (`0.0 mm` delta).** |
| **Upper Electronics Deck Footprint** | `120.0 × 98.0 × 3.0 mm` | **`120.0 × 98.0 × 3.5 mm`** | **Preserved `120 × 98 mm` planform**; thickened `+0.5 mm` (`3.5 mm`) for stiffness + integrated rear switch bulkhead. |
| **Motor Shaft Height (`SHAFT_Z`)** | `15.5 mm` (`11.5 mm` above deck) | **`13.0 mm`** (`9.0 mm` above deck) | **Lowered `−2.5 mm`:** eliminates wasted plastic below gearbox, lowers CoG, and increases wheel projection below `Z = 0`. |
| **Wheel Diameter × Width (`WHEEL_D × W`)** | `Ø45.0 × 14.0 mm` | **`Ø50.0 × 16.0 mm`** *(configurable)* | **Justified `+5.0 mm` Ø / `+2.0 mm` W upgrade:** combined with lowered `SHAFT_Z = 13.0 mm` and flush underbody recesses, raises true ground clearance from `7.0 mm` (`~4.5 mm` net under exposed M3 nuts) to **`12.0 mm` flush** (`+167%` effective clearance) while keeping wheels visually prominent. |
| **Track Width (`TRACK_W`, Wheel Midplanes)** | `123.0 mm` (`Y = ±61.5`) | **`127.0 mm`** (`Y = ±63.5`) | **`+2.0 mm/side` adjustment** to maintain `3.0 mm` inner tyre-to-chassis wall clearance with `16.0 mm` wide tyres. |
| **Overall Length (`X`)** | `164.0 mm` (`−89..+75`, no rear bumper) | **`174.0 mm`** (`−87..+87`) | **`+10.0 mm` net:** added required `12.0 mm` rear energy-absorbing bumper (`+75..+87 mm`) while tightening front bumper overhang by `2.0 mm`. |
| **Overall Width (`Y`, Tyre-to-Tyre)** | `137.0 mm` | **`143.0 mm`** | **`+3.0 mm/side`:** wide prominent wheel stance outside `116.0 mm` protective side rails and `106.0 mm` bumpers. |
| **Overall Height (`Z`)** | `74.0 mm` (no cover, no LiDAR deck) | **`94.5 mm`** (`80.5 mm` w/o LiDAR plate) | Accommodates semi-open protective upper electronics cover (`Z = 68.5 mm`) and removable `360°` LiDAR expansion platform (`Z = 82.5 mm`, `13.0 mm` clear above camera top). |

---

## 2. Subsystem-by-Subsystem Mechanical Redesign Summary

1. **Configurable, Reinforced N20 Motor Brackets (`n20_motor_bracket.scprt`):**
   - Replaced fixed `25 + 6 mm` thin open saddles with gusseted `3.0 mm`-wall brackets parameterized by `N20_GBOX_L`, `N20_GBOX_W`, `N20_GBOX_H`, and `N20_CAN_L`.
   - Added a `1.8 mm` front gearbox datum faceplate (`Y_local = −0.8 mm`) so varying gearbox lengths across gear ratios never shift wheel track position, plus a rear solder-tab guard hood and vertically accessible M3 mounting screws.
2. **Positive-Lock 3 mm D-Bore Wheel Hubs (`wheel_hub.scprt`):**
   - Upgraded plain `Ø3.25 mm` round shaft bore to an exact analytical **`Ø3.24 mm / 1.14 mm flat` D-bore** paired with a `0°` radial M3 captured-nut set screw bearing perpendicular to the N20 shaft's `1.00 mm` D-flat.
3. **Rear-Extractable Battery Drawer & Isolated 3S BMS (`battery_tray.scprt`, `bms_mount_plate.scprt`):**
   - Replaced the bolted under-deck `62 × 32 mm` tray (which required unbolting the top deck or fishing screws in a `34 mm` gap) with a **slide-out drawer sled** (`76 × 36 mm` configurable cavity, `+57%` area) riding inside integral lower-chassis guide rails (`|Y| = 20.3..22.1 mm`).
   - Loosening two unobstructed rear M3 latch screws at `(X = +64.0, Y = ±12.0)` slides the battery and captive Velcro straps `72 mm` straight out over the flush `Z = 4.0 mm` rear bumper sill (`0.000 mm³` interference verified by kinematic sweep).
   - Added a dedicated, ventilated **3S BMS mounting plate** (`50 × 18 mm` configurable pocket) on the lower-right flank behind the right protective side rail, away from all rotating shafts and wheels.
4. **Dedicated Upper Electronics Deck & Semi-Open Cover (`electronics_deck.scprt`, `esp32_c3_mount.scprt`, `upper_cover.scprt`):**
   - Widened inter-deck standoff stance from `100 × 28 mm` to **`65 × 87 mm`** (`(±32.5, ±43.5)`), clearing the central battery drawer and tripling lateral roll stiffness.
   - Separated **Left (`−Y`) Logic/Sensor cable routing** from **Right (`+Y`) High-Current Power/BMS routing**.
   - Designed a removable **ESP32-C3 Mini cradle** with rear USB-C access, coaxial 2.4 GHz RF antenna keep-out cutouts, and a dedicated `BOOT/RESET` top access window through the ventilated `upper_cover`.
   - Integrated a rear-right **KCD11 main power rocker switch bulkhead**, inline fuse tie-down, ventilated DC-DC buck converter bay, and dual ventilated motor-driver bays.
5. **Vibration-Isolated Adjustable-Tilt Camera, 26 mm Ultrasonic & 360° LiDAR Platform:**
   - Replaced the fixed `90°` front L-wall camera bracket with a **2-piece clevis-hinged tilt assembly** (`−25°` to `+35°` revolute travel) mounted on 4 elastomeric grommet seats and sized for **Raspberry Pi Camera v2/v3** or **ESP32-S3-CAM** modules.
   - Replaced the 3-aperture VL53L0X ToF bar with a **`26.0 mm`-pitch dual-transducer ultrasonic bracket** (`2 × Ø16.6 mm` for 3.3V RCWL-1601 / HC-SR04), recessed `12.0 mm` behind an energy-absorbing front bumper with a lowered `Z = 7.5 mm` acoustic clear saddle, plus identical pre-drilled rear mounting holes.
   - Added a removable **`86 × 86 mm` universal 360° LiDAR top platform** (`Ø18 mm` coaxial cable conduit + `Ø30–76 mm` radial slots/grid) positioned `13.0 mm` above the camera bracket.
6. **All-Around Mechanical Armor:**
   - Added energy-absorbing **front and rear bumpers** (`106 mm` wide with internal horizontal flex/crush cells) and **left/right protective side rails** (`45 mm` rock sliders projecting `5.5 mm` outboard between the front and rear wheels).

---

## 3. Quantitative Engineering Validation Results (SolidCraft 0.64.0 SMLib Kernel)

| Validation Metric | Verified Result | Pass / Gate |
|---|---|---|
| Unique Editable `.scprt` Models | `22` (`20` printable + `2` reference envelopes; `96/96` sketches at **`dof = 0`**) | **PASS** |
| Assembled Closed B-Rep Solids | `43` solids (`0` timeline errors, `0` warnings) | **PASS** |
| Static All-Pairs B-Rep Interference | **`0` overlaps** (`0.000 mm³`, `61` candidate pairs, `0` unchecked) | **PASS** |
| Kinematic DOF & Joint Health | `42` joints, `2` motion links, **`0` conflicts, `0` floating parts** | **PASS** |
| Dynamic `360°` 4-Wheel Rotation Sweep | **`clear = true`** (`24` steps against chassis, mounts, bumpers, rails, deck) | **PASS** |
| Dynamic Camera Tilt Sweep (`−25° .. +35°`) | **`clear = true`** (`12` steps against base, deck, upper cover, LiDAR plate) | **PASS** |
| Dynamic Rear Battery Drawer Extraction (`0 .. +72 mm`) | **`clear = true`** (`12` steps out over rear bumper sill without upper-deck removal) | **PASS** |
| Mass & Centre of Gravity (`[X, Y, Z]` mm) | `447.62 g` printed structure (`634.19 g` w/ motors & 3S ref); **CoG = `[+0.370, +0.065, +21.351] mm`** (`33.35 mm` above ground) | **PASS** |
| Tip-Over Contact Polygon Stability | **`stable = true`**, static CoM stability margin = **`51.630 mm`** (`+3.28 mm` wider margin than baseline Car 1) | **PASS** |
| Multi-Part Parametric Rebuild Tests | **`5 / 5` clean rebuilds** (`lower_chassis`, `n20_motor_bracket`, `battery_tray`, `wheel_tyre`, `lidar_expansion_plate`) | **PASS** |
| Manufacturing Exports | `23 / 23` STEP (`MANIFOLD_SOLID_BREP`) + `20 / 20` printable STLs bed-oriented at **`Z_min = 0.000 mm`** (zero overhang supports) | **PASS** |
