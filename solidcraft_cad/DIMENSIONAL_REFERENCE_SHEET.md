# Engineering Inventory & Master Dimensional Reference Sheet

**Project:** Native Parametric SolidCraft CAD Suite (`SolidCraft 0.64.0`, SMLib B-Rep Kernel)  
**Units:** Millimetres (`mm`) throughout  
**Coordinate Convention:** Right-handed Z-up (`Front = −X`, `Rear = +X`, `Left = −Y`, `Right = +Y`, `Lower Chassis / Frame Underside Datum = Z = 0`, `Ground Plane = Z = −GROUND_CLEARANCE`)  
**Baseline Preservation:** Original v1 Car 1 SolidCraft files are archived intact at `solidcraft_cad/01_Cute_N20_4WD/baseline_v1_original/`.

---

## 1. Engineering Component Inventory

### Car 1: Redesigned Semi-Open Modular 4WD N20 Rover (`solidcraft_cad/01_Cute_N20_4WD`)

| Part ID | SolidCraft Part File | Qty | Material | Functional Role & Mechanical Connections |
|---|---|---:|---|---|
| `R3-01` | `parts/lower_chassis.scprt` | 1 | PETG (`1.27 g/cm³`) | Preserved `150 × 105 × 4 mm` structural plate (`R6` corners, flush underside M3 recesses) + `2.5 mm` integral battery-drawer guide rails, Velcro strap slots & wire anchors |
| `R3-02` | `parts/n20_motor_bracket.scprt` | 4 | PETG (`1.27 g/cm³`) | Configurable reinforced 12V N20 motor bracket (`N20_GBOX_L/W/H`, `N20_CAN_L`), `1.8 mm` front gearbox datum wall, lateral gussets, rear solder-tab guard & vertical top M3 screws |
| `R3-03` | `parts/n20_motor_ref.scprt` | 4 (ref) | Steel (`7.85 g/cm³`) | Reference 12V N20 geared motor envelope (`12 × 10 × 16 mm` can + `12 × 10 × 9 mm` gearbox + `Ø3.0 × 8.5 mm` D-shaft); non-printable check solid |
| `R3-04` | `parts/wheel_hub.scprt` | 4 | PETG (`1.27 g/cm³`) | Positive-lock `Ø3.24 / 1.14 mm flat` D-bore hub (`Ø30 × 8.5 mm` flange + `Ø15 × 10.5 mm` boss), 3 × M3 axial captured-nut pockets & `0°` radial M3 grub-screw nut lock |
| `R3-05` | `parts/wheel_tyre.scprt` | 4 | TPU 95A / PETG | `Ø50 × 16 mm` 12-lug all-terrain wheel (`15°` phase-aligned lugs), 6 × `Ø4 mm` mud/weight ports, stepped hub recess, 3 × counterbored M3 bolts & `Ø4.5 mm` radial driver port |
| `R3-06` | `parts/battery_tray.scprt` | 1 | PETG (`1.27 g/cm³`) | Rear-extractable central slide-out battery drawer (`76 × 36 mm` configurable cavity, `2.4 mm` solid floor, captive under-floor Velcro grooves, XT30 wire exit & rear M3 latch tongue) |
| `R3-07` | `parts/battery_pack_ref.scprt` | 1 (ref) | Li-ion Ref (`1.85 g/cm³`) | Adjustable placeholder 3S flat battery volume (`72 × 34 × 20 mm`); non-printable clearance & CoG reference solid |
| `R3-08` | `parts/bms_mount_plate.scprt` | 1 | PETG (`1.27 g/cm³`) | Separate ventilated 3S BMS mounting carrier (`54 × 21.6 × 6.5 mm`, configurable `50 × 18 mm` pocket) isolated in lower-right flank behind protective side rail |
| `R3-09` | `parts/deck_standoff.scprt` | 4 | PETG (`1.27 g/cm³`) | `Ø8.0 × 36.0 mm` inter-deck structural pillar at `(X = ±32.5, Y = ±43.5)` (`65 × 87 mm` wide stance outside battery corridor) |
| `R3-10` | `parts/electronics_deck.scprt` | 1 | PETG (`1.27 g/cm³`) | Upper electronics plate (`120 × 98 × 3.5 mm`, `Z = 40..43.5 mm`) with isolated left-logic / right-power wire slots, dual ventilated driver bays, buck/fuse bay & rear `19.2 × 13 mm` KCD11 switch bulkhead |
| `R3-11` | `parts/esp32_c3_mount.scprt` | 1 | PETG (`1.27 g/cm³`) | Removable ESP32-C3 Mini cradle (`46 × 36 × 6 mm`, configurable LOLIN C3 Mini / SuperMini pocket), `14 mm` rear USB-C cutout, header-pin troughs & coaxial 2.4 GHz RF keep-out window |
| `R3-12` | `parts/upper_standoff.scprt` | 4 | PETG (`1.27 g/cm³`) | `Ø7.5 × 22.0 mm` semi-open electronics bay pillar at `(X = ±52.0, Y = ±41.0)` |
| `R3-13` | `parts/upper_cover.scprt` | 1 | PETG (`1.27 g/cm³`) | Removable protective top cover (`114 × 92 × 3 mm`, `Z = 65.5..68.5 mm`) with driver/buck cooling louvers, ESP32-C3 `BOOT/RESET` finger window & `Ø18 mm` LiDAR cable port |
| `R3-14` | `parts/camera_tilt_base.scprt` | 1 | PETG (`1.27 g/cm³`) | Independent forward clevis base (`22.5 × 48 × 16.5 mm`) with 4 × `Ø7 mm` elastomeric vibration-isolation grommet seats |
| `R3-15` | `parts/camera_tilt_cradle.scprt` | 1 | PETG (`1.27 g/cm³`) | Adjustable-tilt camera housing (`−25°..+35°` revolute trunnions with M3 heat-set insert bores), `21 × 12.5 mm` M2 Pi Cam v2/v3 pattern, ESP32-S3-CAM slots, lens bezel & ribbon notch |
| `R3-16` | `parts/ultrasonic_bracket.scprt` | 1 (+1 opt) | PETG (`1.27 g/cm³`) | Replaceable `26.0 mm`-pitch (`2 × Ø16.6 mm`) ultrasonic obstacle bracket (3.3V RCWL-1601 / HC-SR04); front & pre-drilled optional rear compatible |
| `R3-17` | `parts/lidar_riser.scprt` | 4 | PETG (`1.27 g/cm³`) | `Ø8.0 × 10.0 mm` modular LiDAR platform spacer on `40 × 40 mm` pattern around `(X = +6.0, Y = 0.0)` |
| `R3-18` | `parts/lidar_expansion_plate.scprt` | 1 | PETG (`1.27 g/cm³`) | Removable `86 × 86 × 4 mm` universal 360° LiDAR top deck (`Z = 78.5..82.5 mm`, `13 mm` above camera top) with `Ø18 mm` cable conduit & `Ø30–76 mm` radial slots/grid |
| `R3-19` | `parts/front_bumper.scprt` | 1 | TPU 95A / PETG | `106 mm` wide energy-absorbing front bumper (`12 mm` deep with horizontal crush pockets) and `Z = 7.5 mm` lowered ultrasonic acoustic clear saddle |
| `R3-20` | `parts/rear_bumper.scprt` | 1 | TPU 95A / PETG | `106 mm` wide energy-absorbing rear bumper with flush `Z = 4.0 mm` central battery-drawer extraction sill |
| `R3-21` | `parts/side_rail_guard.scprt` | 2 | TPU 95A / PETG | Left & Right `45 × 13 × 18 mm` protective side rails / rock sliders shielding BMS, chassis edges & lower wiring |
| `R3-22` | `parts/fit_calibration_coupon.scprt` | (gauge) | PETG (`1.27 g/cm³`) | FDM printer tolerance gauge (`68 × 22 × 6 mm`): M3 clearance (`Ø3.2–3.4`), M3 brass heat-set inserts (`Ø4.0–4.4`) & N20 `3 mm` D-shaft fit |

---

## 2. Master Dimensional Comparison Sheet (mm)

| Dimension / Specification | Car 1 — Semi-Open Modular N20 4WD (`01_Cute_N20_4WD`) | Car 2 — Rugged 37D 4WD (`02_Rugged_37D_Future_Proof`) |
|---|---:|---:|
| **Overall Length (`X`)** | **`174.0 mm`** (`−87.0 .. +87.0`) | `360.0 mm` (`−180.0 .. +180.0`) |
| **Overall Width (`Y`, Tyre-to-Tyre)** | **`143.0 mm`** (`−71.5 .. +71.5`) | `322.0 mm` (`−161.0 .. +161.0`) |
| **Overall Height (`Z`)** | **`94.5 mm`** (`−12.0 .. +82.5`; `80.5 mm` w/o LiDAR plate) | `190.0 mm` (`−24.0 .. +166.0`) |
| **Preserved Lower Chassis / Frame** | **`150.0 × 105.0 × 4.0 mm`** (`0.0 mm` delta from v1 baseline) | `330.0 × 242.0 × 24.0 mm` aluminium ladder frame |
| **Wheelbase (`X` axle-to-axle)** | **`104.0 mm`** (`X = ±52.0`, preserved exact) | `230.0 mm` (`X = ±115.0`) |
| **Track Width (`Y` midplanes)** | **`127.0 mm`** (`Y = ±63.5`) | `290.0 mm` (`Y = ±145.0`) |
| **Wheel Diameter × Width** | **`Ø50.0 × 16.0 mm`** (12 lugs, 6 mud ports) | `Ø100.0 × 32.0 mm` (18 lugs, 4 rim ports) |
| **Flush Static Ground Clearance** | **`12.0 mm`** (`Z = −12.0 .. 0.0`, recessed underbody screws) | `24.0 mm` (`Z = −24.0 .. 0.0`) |
| **Battery Compartment (Clear Cavity)** | **`76.0 × 36.0 mm`** rear slide-out drawer (`3S` placeholder `72 × 34 × 20 mm`) + separate `50 × 18 mm` 3S BMS plate | `200.0 × 80.0 mm` central cradle (`56.0 mm` height to deck) |
| **Upper Electronics Deck** | **`120.0 × 98.0 × 3.5 mm`** (`Z = 40.0..43.5`) + `22 mm` semi-open `upper_cover` (`Z = 65.5..68.5`) | `220.0 × 180.0 × 6.0 mm` (`Z = 84.0..90.0`) |
| **Unique `.scprt` / Assembled Bodies** | **`22` `.scprt` / `43` B-Rep bodies** (`96/96` sketches `dof = 0`) | `18` `.scprt` / `36` B-Rep bodies (`73/73` sketches `dof = 0`) |
| **Centre of Gravity & Stability Margin** | **`[+0.37, +0.07, +21.35] mm`** (`33.35 mm` above ground), **`51.63 mm` margin** | `114.13 mm` static stability margin |
