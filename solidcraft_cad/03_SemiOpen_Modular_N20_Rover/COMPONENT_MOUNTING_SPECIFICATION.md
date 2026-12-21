# Component Mounting & Fastener Specification
## Semi-Open Modular 4WD Robotic Rover (`03_SemiOpen_Modular_N20_Rover`)

**Assembly Document:** `modular_n20_rover_assembly.scasm` (`R3-ASM-001`)  
**Coordinate System:** Right-handed Z-up (`Front = −X`, `Rear = +X`, `Left = −Y`, `Right = +Y`, `Lower Chassis Underside = Z = 0.0 mm`, `Ground Contact Plane = Z = −12.0 mm`)  
**Primary Fastener Standard:** Metric **M3** throughout structural joints (`M2` / `M2.5` only on miniature camera/controller PCBs).

---

## 1. Fastener & Brass Heat-Set Insert Schedule

| Subsystem / Joint | Fastener Specification | Insert / Nut Provision | Qty | Tool Access & Torque Notes |
|---|---|---|---:|---|
| **N20 Motor Brackets → Lower Chassis** | M3 × 10 mm Socket/Button Head | Underside `Ø6.4 × 1.6 mm` flush recess (`M3` locknut or M3 × 4 mm insert) | 8 (`2/bracket`) | Vertical straight hex-driver access from top (`X = ±40.8, ±63.2`, `Y = ±39.5 mm`) without removing wheels |
| **N20 Motor Retention in Bracket** | 2.5 mm × 100 mm Nylon Cable Ties (or top M3 strap) | Dual transverse `3.2 × 1.8 mm` under-motor tunnels | 8 (`2/motor`) | Front gearbox face positively registers against `1.8 mm` datum wall (`Y_local = −0.8 mm`) |
| **Wheel Hub → N20 3 mm D-Shaft** | M3 × 6 mm Cup-Point Set Screw (or M3 × 8 mm SHCS) | Top-loaded captured M3 hex nut (`5.7 mm` AF) at `0°` (`+X` local) | 4 (`1/hub`) | Tightened radially through `Ø4.5 mm` wheel rim access window directly onto shaft D-flat |
| **Wheel Tyre → Wheel Hub** | M3 × 14 mm Socket Head Cap Screw | Captured inboard M3 hex nut pockets (`R = 9.5 mm` at `90°/210°/330°`) | 12 (`3/wheel`) | Outboard `Ø6.2 × 2.6 mm` counterbores keep bolt heads flush inside wheel face |
| **Removable Battery Tray Rear Latch** | M3 × 8 mm Thumb Screw or Button Head | M3 × 4 mm brass heat-set insert (or underside nut recess) at `(X = +64.0, Y = ±12.0)` | 2 | Located `4.0 mm` behind `electronics_deck` rear edge (`X = +60.0`) for unobstructed vertical access |
| **3S BMS Mounting Plate → Lower Chassis** | M3 × 8 mm Button Head | Underside flush recess at `(X = ±21.0, Y = +33.5)` | 2 | Isolated in lower-right flank behind protective side rail; PCB retained via 2 × silicone bands / zip-ties |
| **Inter-Deck Standoffs (`36 mm`)** | M3 × 10 mm Screws (top & bottom) or M3 × 45 mm through-bolt | `Ø3.4 mm` through-bore (enlargeable via `M3_D = 4.2 mm` for M3 × 5.7 mm brass heat-set inserts) | 8 (`4 pillars`) | Wide `65.0 × 87.0 mm` stance at `(X = ±32.5, Y = ±43.5)` completely outside battery drawer corridor |
| **ESP32-C3 Mini Carrier → Electronics Deck** | M3 × 8 mm Button Head | M3 nut / insert at `(X = +18.0, +48.0; Y = −33.7, −3.3)` | 4 | Bolts sit outside PCB pocket; PCB retained via `2 × M2 × 5 mm` corner screws or soft retention band |
| **Camera Tilt Base → Electronics Deck** | M3 × 10 mm Button Head + `Ø7 mm` TPU/Silicone O-Rings | 4 × `Ø7.0 × 1.2 mm` vibration-damping grommet pockets at `(−55.0, ±20.5)` & `(−42.0, ±15.0)` | 4 | Isolates high-frequency N20 gear-mesh vibration from camera sensor |
| **Camera Tilt Cradle → Clevis Hinge** | 2 × M3 × 10 mm Clamping Screws + Washers | **M3 × 4.0 mm (`Ø4.0 mm` bore)** brass heat-set inserts in left & right cradle trunnions | 2 | Continuous tilt adjustment from `−25°` (downward ground view) to `+35°` (upward view) |
| **Ultrasonic Bracket (Front & Optional Rear)** | M3 × 8 mm Button Head | Front `(X = −69.0, Y = ±17.5)`; pre-drilled Optional Rear `(X = +69.0, Y = ±17.5)` | 2 (+2 opt) | Front & rear hole patterns are identical; `ultrasonic_bracket.scprt` is 100% interchangeable |
| **Semi-Open Upper Cover (`22 mm` bay)** | M3 × 8 mm Button Head (top & bottom of `upper_standoff`) | 4 × pillars at `(X = ±52.0, Y = ±41.0)` | 8 (`4 pillars`) | Removing top 4 M3 screws lifts cover straight off for full vertical electronics access |
| **Modular 360° LiDAR Expansion Plate** | M3 × 8 mm Button Head (`10 mm` `lidar_riser`) | `40 × 40 mm` square pattern centered at `(X = +6.0, Y = 0.0)` | 8 (`4 risers`) | Removable as a self-contained unit when LiDAR is not installed |
| **Front & Rear Energy-Absorbing Bumpers** | M3 × 10 mm Button Head | Top chassis tabs at `(X = ±71.0, Y = ±34.0)` | 4 (`2/bumper`) | Rear bumper central sill (`Z = 4.0 mm`) stays installed during rear battery drawer extraction |
| **Left & Right Protective Side Rails** | M3 × 10 mm Button Head | Top chassis lip at `(X = ±15.0, Y = ±47.8)` | 4 (`2/rail`) | Shields BMS bay, lower power bus, and chassis edges between front and rear wheels |

---

## 2. Subsystem Mounting Interfaces & Configurable Dimensions

### 2.1 Configurable 12V N20 Geared Motor Brackets (`n20_motor_bracket.scprt`)
- **Datum Philosophy:** Different N20 gear ratios (`1:30` through `1:298`) use different gearbox frame lengths (`7.5 mm` to `11.0 mm`), and rear cans vary (`15.0 mm` standard to `25.0 mm` with magnetic encoder). The bracket registers the **front face of the gearbox** at `Y_local = −0.8 mm` (`world |Y| = 51.7 mm`) so wheel track width (`127.0 mm`) and shaft engagement remain invariant across motor suppliers.
- **Editable Parameters:** `N20_GBOX_L` (default `9.0 mm`), `N20_GBOX_W` (`12.0 mm`), `N20_GBOX_H` (`10.0 mm`), `N20_CAN_L` (`16.0 mm`), `SIDE_CLR` (`0.25 mm`), `AXIAL_CLR` (`0.40 mm`), `AXIS_Z` (`9.0 mm` → `SHAFT_Z = 13.0 mm`).
- **Solder-Tab Protection:** A `2.0 mm` rear axial stop wall frames a `7.0 × 9.0 mm` central wire hood, routing motor leads directly to the chassis cable-tie anchors at `(X = ±45.0, ±59.0; Y = ±23.1 mm)`.

### 2.2 Central Slide-Out Battery Compartment (`battery_tray.scprt`) & 3S BMS (`bms_mount_plate.scprt`)
- **Adjustable Battery Cavity:** Default internal clear cavity **`76.0 × 36.0 mm`** (`BATT_CAV_L × BATT_CAV_W`), `7.6 mm` retention sidewalls above a `2.4 mm` solid floor (`Z = 6.4 mm`), with **`33.6 mm` vertical space** to the underside of `electronics_deck` (`Z = 40.0 mm`). Validated with a **`72.0 × 34.0 × 20.0 mm`** 3S flat battery placeholder (`13.4 mm` top air/wiring clearance).
- **Captive Strap Extraction:** Dual Velcro straps route through `1.1 mm` recessed under-tray channels so the battery remains strapped to the sled while sliding `72 mm` out the rear (`+X`) over the rear bumper sill (`Z = 4.0 mm`).
- **Separate 3S BMS Carrier:** Located on the right lower chassis bay `(X = 0.0, Y = +33.5, Z = 4.0)`, default PCB pocket **`50.0 × 18.0 mm`** (`BMS_PH_L × BMS_PH_W`), elevated `1.4 mm` off the carrier floor for bottom-MOSFET airflow, shielded outboard by the right protective side rail and `>27 mm` clear of rotating tyres.

### 2.3 Upper Electronics Deck (`electronics_deck.scprt`) & ESP32-C3 Mini (`esp32_c3_mount.scprt`)

| Zone | Deck Location (`X, Y` in mm) | Provision & Mounting Details |
|---|---|---|
| **ESP32-C3 Mini Carrier** | Rear-Left `(X = +33.0, Y = −18.5)` | Removable `46 × 36 mm` cradle. Default pocket **`34.6 × 25.7 mm`** fits **WEMOS/LOLIN C3 Mini** (`34.3 × 25.4 mm`) with `22.86 mm` (`0.9 in`) header-pin troughs & 2 × M2 holes; set `C3_PCB_L = 22.8 mm, C3_PCB_W = 18.3 mm` for **ESP32-C3 SuperMini** (`22.52 × 18.0 mm`). Wide `14.0 mm` rear `+X` USB-C cutout, coaxial `10 × 16 mm` 2.4 GHz RF antenna keep-out window, and matching `17 × 16 mm` top `BOOT/RESET` finger access port in `upper_cover`. |
| **Dual Motor Driver Bays** | Forward-Left `(X = −14, Y = −28)` & Forward-Right `(X = −14, Y = +28)` | Two symmetrical ventilated bays (`36 × 28 × 20 mm` clear envelope each) with `24 × 16 mm` M3 hole grids, zip-tie slots, dual `18 × 3.6 mm` under-board cooling vents, and 4 × corner motor-wire edge ports `(±43, ±49)`. Final driver choice pending N20 12V stall-current verification. |
| **DC-DC Buck Converter** | Rear-Right `(X = +31, Y = +25.5)` | Slotted ventilated bay (`28 × 15 mm` M3 grid at `X = 17, 45; Y = 18, 33` + `20 × 4.5 mm` cooling slot) for 12V → 5V/3.3V logic regulation. |
| **Main Power Switch** | Rear-Right Bulkhead `(X = +58.2, Y = +23.75)` | Integral `18 mm` vertical panel with **`19.2 × 13.0 mm`** snap-in cutout (`SW_W × SW_H`) for standard KCD11 12V rocker switch—accessible directly from the rear exterior. |
| **Main Fuse & Power Bus** | Center-Right `(X = +36, Y = +7.5)` & `(X = ±8, Y = +4)` | Dedicated inline fuse holder M3 anchor + dual zip-tie slots adjacent to the right power cable aperture `(X = +2, Y = +19, 14 × 18 mm)`, physically isolated from the left logic/sensor aperture `(X = −26, Y = −11, 12 × 18 mm)`. Includes central M3 mounts for power distribution & ADC battery-voltage divider board. |
| **Companion Camera Compute** | Left Flank `(X = −38..+20, Y = −44.5..−21.5)` | Pre-drilled M2.5 (`Ø2.9 mm`) reserve mounting holes compatible with a future Raspberry Pi Zero 2 W (`58 × 23 mm` hole spacing) or companion ESP32-S3 carrier. |

### 2.4 Adjustable Camera, Ultrasonic & Future 360° LiDAR Interfaces
- **Camera Assembly (`camera_tilt_base` + `camera_tilt_cradle`):** Independent nose mount at `(X = −48.0, Y = 0.0, Z = 43.5)` with hinge axis at `(−57.0, 0.0, 55.5)`. Universal `42 × 28 mm` carrier includes exact **`21.0 × 12.5 mm` M2 (`Ø2.2 mm`)** holes for **Raspberry Pi Camera Module v2/v3**, flanking `2.4 × 16 mm` retention slots for **ESP32-S3-CAM** boards, an `18 × 14 mm` recessed-bezel optical window, and a bottom CSI-ribbon / USB cable guide feeding straight into the `35 × 6.5 mm` front deck cable notch.
- **Ultrasonic Assembly (`ultrasonic_bracket`):** Exact **`26.0 mm` center-to-center pitch** (`US_PITCH`) and **`2 × Ø16.6 mm`** bores (`US_BORE_D`) for **3.3V-native RCWL-1601 / HC-SR04P** (or 5V HC-SR04 with level shifter). Recessed `12.0 mm` behind the `X = −87.0 mm` front bumper impact face above a `Z = 7.5 mm` lowered acoustic saddle (`2.7 mm` below transducer rims). Pre-drilled rear chassis holes at `(X = +69.0, Y = ±17.5)` accept an identical second bracket for optional rear obstacle detection.
- **360° LiDAR Platform (`lidar_expansion_plate`):** `86 × 86 × 4 mm` removable top plate at `Z = 78.5..82.5 mm` (`13.0 mm` above the camera bracket top `Z = 69.5 mm` for an unobstructed `360°` horizontal scan plane). Features a coaxial `Ø18.0 mm` cable conduit down through `upper_cover` and 4 cardinal radial M3 slots covering **`Ø30 mm` to `Ø72 mm` bolt circles** plus a `Ø76.4 mm` diagonal M3 pattern.
