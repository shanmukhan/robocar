# Phase 1 & Phase 2 — Engineering Inventory & Dimensional Reference Sheet

**Project:** Native Parametric SolidCraft CAD Rebuild (`SolidCraft 0.64.0`, SMLib B-Rep Kernel)  
**Units:** Millimetres (`mm`) throughout  
**Coordinate Convention:** Right-handed Z-up (`Front = −X`, `Rear = +X`, `Left = −Y`, `Right = +Y`, `Chassis/Frame Underside Datum = Z = 0`, `Ground Plane = Z = −GROUND_CLEARANCE`)  
**Original Design Preservation:** All existing OpenSCAD/STL files in `01_Cute_N20_4WD/`, `02_Rugged_37D_Future_Proof/`, `showcase/`, `review/`, and `images/` remain untouched. All SolidCraft native CAD deliverables live under `solidcraft_cad/`.

---

## 1. Phase 1 — Engineering Component Inventory

### Car 1: Cute N20 4WD Rover (`01_Cute_N20_4WD` → `solidcraft_cad/01_Cute_N20_4WD`)

| Part ID | SolidCraft Part File | Qty | Material | Functional Role & Mechanical Connections |
|---|---|---:|---|---|
| `C1-01` | `parts/base_plate.scprt` | 1 | PETG (`1.27 g/cm³`) | Main lower structural chassis (`150 × 105 × 4 mm`, R5 corners); grounded assembly datum (`Z = 0..4`); carries motor saddles, battery tray, standoffs, ToF bar, front bumper, strap slots & driver M3 holes |
| `C1-02` | `parts/n20_motor_mount.scprt` | 4 | PETG (`1.27 g/cm³`) | Open-top rectangular N20 motor saddle (`32 × 34.9 × 14.5 mm`); bolts to `base_plate` via 2× counterbored M3 screws; dual transverse zip-tie channels & `2.0 mm` rear axial stop |
| `C1-03` | `parts/n20_motor_envelope.scprt` | 4 | Steel (`7.85 g/cm³`) | Reference hardware envelope (`12 × 10 × 25 mm` can + `12 × 12 × 6 mm` gearbox + `Ø3 × 8 mm` shaft); non-printable fit/clearance check solid |
| `C1-04` | `parts/wheel_hub_adapter.scprt` | 4 | PETG (`1.27 g/cm³`) | Stepped `Ø30 × 9 mm` flange + `Ø14 × 10 mm` boss coupling `Ø3.25 mm` shaft bore to wheel via 3× axial M3 captured-nut pockets (`R = 9 mm` at `90°/210°/330°`) and radial M3 captured-nut grub screw (`30°`) |
| `C1-05` | `parts/wheel.scprt` | 4 | PETG / TPU (`1.21 g/cm³`) | `Ø45 × 14 mm` 12-lug grooved wheel with stepped hub recess (`Ø30.4 × 9 mm`, `Ø14.4 × 10.2 mm`), 3× M3 axial bolt holes, and `Ø4.4 mm` radial Allen-driver access window at `30°` |
| `C1-06` | `parts/battery_tray.scprt` | 1 | PETG (`1.27 g/cm³`) | Lower centered battery tray (`72 × 42 × 7 mm` body + 4× `Ø10 mm` external M3 mounting ears at `(±40, ±10)`, `62 × 32 mm` cavity above `2.4 mm` solid floor, aligned strap slots) |
| `C1-07` | `parts/standoff.scprt` | 4 | PETG / Nylon (`1.14 g/cm³`) | `Ø8 × 34 mm` tubular pillar (`Ø3.4 mm` M3 through-bore) joining `base_plate` (`Z = 4`) to `top_deck` (`Z = 38`) at `(±50, ±14)` |
| `C1-08` | `parts/top_deck.scprt` | 1 | PETG (`1.27 g/cm³`) | Upper electronics mounting plate (`120 × 98 × 3 mm`, R5 corners, `Z = 38..41`); shared M3 patterns for standoffs, ESP32 tray, camera bracket, USB-C charger cradle, DRV8833/Pi-Zero-2W expansion bay, and `14 × 24 mm` cable aperture |
| `C1-09` | `parts/esp32_tray.scprt` | 1 | PETG (`1.27 g/cm³`) | Controller carrier plate (`58 × 32 × 3 mm`) with 4× M3 deck holes `(±23, ±10)` and dual `18 × 2.6 mm` tie slots |
| `C1-10` | `parts/camera_mount.scprt` | 1 | PETG (`1.27 g/cm³`) | Forward (`−X`) upright L-bracket (`24 × 36 × 26 mm`) with dual triangular gussets, 4× M3 deck holes (front pair shared with front standoffs), `20 × 12 mm` lens window, and flanking tie slots |
| `C1-11` | `parts/tof_sensor_bar.scprt` | 1 | PETG (`1.27 g/cm³`) | Forward 3-position VL53L0X ToF beam (`19 × 90 × 30 mm`) with 2× M3 feet at `X = −69, Y = ±12`, 3× `Ø8 mm` apertures (`Y = −32, 0, +32`, `Z = 26` global), and 6× vertical tie slots |
| `C1-12` | `parts/front_bumper.scprt` | 1 | TPU 95A / PETG | Front impact bar (`4 × 110 × 16 mm` wall + `28 × 12 × 3 mm` central foot with 2× M3 base holes at `X = −71, −63`) |
| `C1-13` | `parts/usb_c_charger_mount.scprt` | 1 | PETG (`1.27 g/cm³`) | Rear-right ventilated cradle (`44.8 × 29.8 × 17 mm`) for SoBotz SBTZ00017 2S USB-C boost charger (`39 × 18 × 6.3 mm` PCB envelope), edge seats, under-floor tie channels, and `14 mm` open-top rear USB-C notch |
| `C1-14` | `parts/fit_coupon.scprt` | 1 | PETG (`1.27 g/cm³`) | Optional printer calibration gauge (`60 × 20 × 5 mm`) with `Ø3.1, 3.2, 3.3, 3.4 mm` M3 test bores and `Ø3.25 mm` shaft trial bore |

### Car 2: Rugged 37D 4WD Rover (`02_Rugged_37D_Future_Proof` → `solidcraft_cad/02_Rugged_37D_Future_Proof`)

| Part ID | SolidCraft Part File | Qty | Material | Functional Role & Mechanical Connections |
|---|---|---:|---|---|
| `C2-01` | `parts/side_rail.scprt` | 2 | Aluminum (`2.70 g/cm³`) | Main longitudinal chassis rail (`330 × 24 × 24 mm` at `Y = ±109, Z = 0..24`); milled `Ø39 mm` open-top U-pockets at `X = ±115` (`6.5 mm` continuous bottom web) + matched vertical/horizontal M4 bolt holes |
| `C2-02` | `parts/cross_member.scprt` | 2 | Aluminum (`2.70 g/cm³`) | Transverse frame crossmember (`194 × 24 × 24 mm` rotated `90°` at `X = ±66, Y = −97..+97`); horizontal M4 end bores + vertical M4 holes for battery tray (`Y = ±54`) and deck standoffs (`Y = ±78`) |
| `C2-03` | `parts/motor_mount.scprt` | 4 | Aluminum (`2.70 g/cm³`) | `6 mm` 37D motor L-bracket (`68 × 30 × 46 mm`) with twin top rail ears (`2× M4`), lower side bolts (`2× M4`), stiffening ribs, `Ø14 mm` pilot bore, and 6× counterbored M3 holes on exact `R = 15.5 mm` (`Ø31 mm` PCD) hexagon |
| `C2-04` | `parts/motor_37d_envelope.scprt` | 4 | Steel (`7.85 g/cm³`) | Reference 37D encoder gearmotor envelope (`Ø37 × 26.5 mm` gearbox + `Ø34.5 × 37.5 mm` can + `Ø35 × 9 mm` encoder + `Ø12 × 3.5 mm` pilot boss + `Ø6 × 20 mm` D-shaft); non-printable check solid |
| `C2-05` | `parts/wheel_hub.scprt` | 4 | Aluminum (`2.70 g/cm³`) | Positive-lock D-shaft hub (`Ø42 × 10 mm` flange + `Ø20 × 15 mm` boss) with true `Ø6.25 mm / 5.65 mm flat` D-bore, 4× M4 axial captured-nut pockets (`R = 15 mm`), and radial M4 captured-nut set screw (`0°`) |
| `C2-06` | `parts/wheel.scprt` | 4 | TPU 95A / Rubber | `Ø100 × 32 mm` off-road wheel with stepped hub pocket (`Ø42.4 × 10.2 mm`, `Ø20.4 × 15.2 mm`), 4× counterbored M4 holes, 4× `Ø12 mm` rim ports, `Ø5.2 mm` radial driver window, and 18× tread lugs |
| `C2-07` | `parts/wheel_bearing_block.scprt` | (4 opt) | PETG / Aluminum | Standalone optional 626-2RS (`Ø19.15 × 6.2 mm` pocket + `Ø14 mm` retention shoulder) pillow block (`48 × 48 × 10 mm`) for extended-shaft builds |
| `C2-08` | `parts/battery_tray.scprt` | 1 | PETG / ASA | Low-CoG center battery tray (`208 × 88 × 20 mm` body + 4× external M4 mounting ears at `(±66, ±54)`, `200 × 80 × 16 mm` open-top cavity above `4 mm` floor, strap slots & XT60/BMS end notches) |
| `C2-09` | `parts/deck_standoff.scprt` | 4 | Aluminum / PETG | `Ø14 × 60 mm` structural standoff pillar (`Ø4.4 mm` M4 bore) joining crossmembers (`Z = 24`) to `electronics_tray` (`Z = 84`) at `(±66, ±78)` |
| `C2-10` | `parts/electronics_tray.scprt` | 1 | PETG / ASA / Aluminum | Upper electronics deck (`220 × 180 × 6 mm`, R8 corners, `Z = 84..90`) with shared M4 standoff holes, M3 mounts for Pi 5, ESP32-S3, camera, LiDAR mast (`+ Ø16 mm` wire bore), dual `28 × 14 mm` cable slots, and side-bay driver grid |
| `C2-11` | `parts/pi5_mount.scprt` | 1 | PETG / ASA | Raspberry Pi 5 carrier (`70 × 90 × 5 mm` base + 4× `Ø6.5 × 4 mm` integral risers with `Ø2.9 mm` M2.5 through-holes on `49 × 58 mm` pattern + `36 × 48 mm` through-vent + 4× M3 deck holes) |
| `C2-12` | `parts/esp32_mount.scprt` | 1 | PETG / ASA | ESP32-S3 carrier (`42 × 65 × 5 mm` base + 4× `Ø6 × 3 mm` integral risers + `16 × 34 mm` vent + dual tie slots + 4× M3 deck holes) |
| `C2-13` | `parts/camera_mount.scprt` | 1 | PETG / ASA | Forward (`−X`) deck camera L-bracket (`24 × 56 × 38 mm`) with outer-edge gussets, 4× M3 deck holes, `26 × 20 mm` lens aperture, and flanking slots |
| `C2-14` | `parts/tof_bracket.scprt` | 1 | PETG / ASA | Forward 3-sensor ToF bracket (`14 × 140 × 26 mm`) mounted on front bumper top (`Z = 30`, 2× M4 bolts at `Y = ±58`), 3× `Ø10 mm` apertures (`Y = −45, 0, +45`), and 6× retention slots |
| `C2-15` | `parts/lidar_mast.scprt` | 1 | PETG / ASA | Center LiDAR pedestal (`54 × 54 × 5 mm` bottom/top flanges, `38 × 38 × 70 mm` column, `45°` support-free top chamfer, full-height `Ø16 mm` cable bore, 4+4 M3 holes at `(±21, ±21)`) |
| `C2-16` | `parts/lidar_plate.scprt` | 1 | PETG / ASA / Aluminum | Top 360° LiDAR mounting deck (`110 × 110 × 6 mm`, `Z = 160..166`) with `Ø22 mm` cable bore, 4× M3 mast holes, and `20 mm` perimeter M3 scanner grid |
| `C2-17` | `parts/bumper.scprt` | 2 | TPU 95A / PETG | Front (`−X`) and Rear (`+X`) impact bumper (`15 × 242 × 30 mm` beam + twin `14 × 24 × 6 mm` top rail-cap tabs with 4× M4 rail bolts + 2× top M4 sensor/accessory holes) |
| `C2-18` | `parts/side_panel.scprt` | 2 | PETG / ASA | Left (`−Y`) and Right (`+Y`) center-bay body panel (`114 × 4 × 80 mm`, R6 XZ corners, `Z = 4..84`), 2× M4 horizontal rail holes (`X = ±40`), and 3× `18 × 7 mm` cooling louvers |

---

## 2. Phase 2 — Master Dimensional Reference Sheet (mm)

Every known measurement is derived directly from the existing parametric CAD geometry. Unavailable physical SKU measurements are explicitly marked **Unknown / Pending Hardware Measurement** with exact establishment procedures.

| Dimension / Specification | Car 1 — Cute N20 4WD | Car 2 — Rugged 37D 4WD | Source / Establishment Note |
|---|---:|---:|---|
| **Overall Length (`X`)** | `164.0 mm` (`−89.0 .. +75.0`) | `360.0 mm` (`−180.0 .. +180.0`) | Exact CAD outer envelope (front bumper to rear chassis/bumper) |
| **Overall Width (`Y`, Tyre-to-Tyre)** | `137.0 mm` (`−68.5 .. +68.5`) | `322.0 mm` (`−161.0 .. +161.0`) | Exact CAD outer tyre faces |
| **Overall Height (`Z`)** | `74.0 mm` nom. (`73.95 mm` treaded) | `190.0 mm` (`−24.0 .. +166.0`) | Exact CAD ground plane to camera top (Car 1) / LiDAR plate top (Car 2) |
| **Wheelbase (`X` axle-to-axle)** | `104.0 mm` (`X = ±52.0`) | `230.0 mm` (`X = ±115.0`) | Exact CAD axle centerlines |
| **Front Track Width (`Y` midplanes)** | `123.0 mm` (`Y = ±61.5`) | `290.0 mm` (`Y = ±145.0`) | Exact CAD wheel midplane spacing |
| **Rear Track Width (`Y` midplanes)** | `123.0 mm` (`Y = ±61.5`) | `290.0 mm` (`Y = ±145.0`) | Symmetric 4WD skid-steer geometry |
| **Wheel Diameter** | `45.0 mm` nom. (`44.90 mm` with lugs) | `100.0 mm` | Note: Car 1 axial tread grooves cross `90°/270°`; SolidCraft wheel offsets lug angles by `15°` (`15°:30°:345°`) so true `Ø45.000 mm` outer tyre diameter contacts ground (`7.000 mm` exact static clearance — justified improvement documented in Section 3) |
| **Wheel Width** | `14.0 mm` | `32.0 mm` | Exact CAD wheel cylinder height |
| **Ground Clearance** | `7.0 mm` | `24.0 mm` | Frame/chassis underside (`Z = 0`) to tyre ground contact plane |
| **Chassis / Frame Length** | `150.0 mm` (base plate) | `330.0 mm` (aluminium side rails) | Exact CAD structural member length |
| **Chassis / Frame Width** | `105.0 mm` (base plate) | `242.0 mm` (rail outer faces; `194 mm` inner span) | Exact CAD structural width |
| **Chassis / Frame Thickness** | `4.0 mm` plate (`3.0 mm` upper deck) | `24 × 24 mm` rails/crossmembers (`6.0 mm` upper deck) | Exact CAD section thickness |
| **Motor Mounting Interface** | Open saddle: `12.6 mm` wide cavity, `31.4 mm` axial pocket, 2× M3 base bolts (`24 mm` pitch at `Y = ±37.0`) | `6 mm` vertical faceplate: `Ø14.0 mm` pilot bore, 6× M3 on `R = 15.5 mm` (`Ø31 mm` PCD) hexagon; 2× top M4 (`56 mm` pitch) + 2× side M4 (`44 mm` pitch) | Exact CAD parameters; **Purchased motor can/encoder length & shaft offset: Unknown** (measure actual N20 / JGB37-520 unit with digital calipers before final print) |
| **Battery Compartment** | `62.0 × 32.0 mm` clear cavity, `4.6 mm` rim wall above `2.4 mm` floor, `28.6 mm` clear height to deck (with `3 mm` top margin) | `200.0 × 80.0 mm` clear cavity, `16.0 mm` rim wall above `4.0 mm` floor, `56.0 mm` clear height to deck | Exact CAD cavity; **Actual battery pack L×W×H & mass: Unknown** (measure purchased 2S LiPo / 4S LiFePO4 pack + XT30/XT60 bend radius) |
| **Electronics Mounting Area** | Upper deck `120 × 98 × 3 mm` (`Z = 41` top); ESP32 carrier `58 × 32 mm` (`46 × 20 mm` M3 pitch); USB-C cradle `39 × 18 × 6.3 mm` PCB envelope; left bay M3 holes | Upper deck `220 × 180 × 6 mm` (`Z = 90` top); Pi 5 carrier `70 × 90 mm` (`49 × 58 mm` M2.5 risers); ESP32 carrier `42 × 65 mm` (`30 × 52 mm` M3 pitch); side bays `Y = ±52, ±72` | Exact CAD mounting grids; **DRV8833 / MDD10A / buck converter exact hole patterns: Unknown** (measure delivered carrier PCBs and update deck auxiliary M3 parameters) |

---

## 3. Documented & Justified Engineering Refinements in SolidCraft Models

1. **Car 1 Wheel Tread Phase Offset (`15°` start instead of `0°`):** In the OpenSCAD model, 12 grooves at `0°, 30°, …, 330°` placed groove cutouts directly at `90°` and `270°` (top and bottom contact points), reducing static height by `0.051 mm` (`44.898 mm` instead of `45.000 mm`). Rotating the 12-groove circular pattern by `15°` (`15°, 45°, …, 345°`) preserves the exact same 12 grooves and volume while placing full continuous tyre tread lands at `0°/90°/180°/270°`, yielding an exact `45.000 mm` standing diameter and exact `7.000 mm` static ground clearance.
2. **Car 1 Left-Bay Expansion Holes on `top_deck`:** Added a clean `58 × 23 mm` Raspberry Pi Zero 2 W compatible `Ø2.9 mm` (M2.5) mounting hole pattern (`X = 16 ± 29 = −13, +45`; `Y = −33 ± 11.5 = −44.5, −21.5`) on the open left bay of the `98 mm` upper deck (completely clear of standoffs at `(±50, −14)` and auxiliary M3 driver holes at `(27, −28.5), (51, −28.5)`), enabling future companion Raspberry Pi Zero 2 W integration without altering any outer dimensions.
3. **Car 2 Rear Bumper Sensor Readiness & Coaxial D-Shaft Orientation:** `motor_37d_envelope.scprt` is modeled coaxially along `+Z` (identical local frame to `wheel_hub.scprt` and `wheel.scprt`) so pure `SO(3)` rigid rotations (`±90°` about `X`) align the 6 mm D-shaft flat with the hub's D-bore and radial M4 set screw on all four corners with zero interference.

---

## 4. Pre-Build Quantitative Check Plan (SolidCraft `Build, Check, Fix` Protocol)

Before running any SolidCraft build batches, the following quantitative acceptance gates are locked:

| Gate | Command / Tool | Expected Value (Car 1 — Cute N20) | Expected Value (Car 2 — Rugged 37D) | Tolerance |
|---|---|---|---|---|
| Sketch Constraints | `sketch.solve` / `inspect_design` | Every sketch `dof == 0`, timeline `errors == 0` | Every sketch `dof == 0`, timeline `errors == 0` | Exact (`0`) |
| Print-Face Marks | `body.print_faces` | `all_set == true` on all 13 printable parts | `all_set == true` on all 17 printable/fabricable parts | Exact |
| Assembly Overall BBox | `inspect.measure` on `.scasm` | `[-89.0, -68.5, -7.0]` to `[75.0, 68.5, 67.0]` (`164 × 137 × 74 mm`) | `[-180.0, -161.0, -24.0]` to `[180.0, 161.0, 166.0]` (`360 × 322 × 190 mm`) | `±0.05 mm` |
| Static B-Rep Interference | `inspect.interference {}` | `count == 0` unintended overlaps (`unchecked == []`) | `count == 0` unintended overlaps (`unchecked == []`) | `0.000 mm³` |
| Assembly Kinematic DOF | `joint.list` | `base_plate:1` grounded (`dof = 0`); 4 wheels `dof = 1` (or coupled left/right `dof = 1`); `floating == []`, `conflicts == []` | `side_rail:1` grounded (`dof = 0`); 4 wheels `dof = 1` (or coupled left/right `dof = 1`); `floating == []`, `conflicts == []` | Exact |
| Dynamic 360° Wheel Sweep | `motion.study` (0°→360°) + `motion.interference` | `clear == true`, `truncated == false` | `clear == true`, `truncated == false` | `0` collisions |
| Parametric Rebuild Test | `check_parameters` / `run --param` | Changing primary parameter rebuilds cleanly with `0` errors and predictable bbox delta | Changing primary parameter rebuilds cleanly with `0` errors and predictable bbox delta | `0` errors |
| Static Tipping Stability | `assembly.stability` (4 tyre contacts) | `stable == true`, `margin_mm > 35 mm` | `stable == true`, `margin_mm > 90 mm` | Positive margin |
