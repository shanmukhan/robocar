# Engineering Inventory & Master Dimensional Reference Sheet

**Project:** Native Parametric SolidCraft CAD Suite (`SolidCraft 0.64.0`, SMLib B-Rep Kernel)  
**Units:** Millimetres (`mm`) throughout  
**Coordinate Convention:** Right-handed Z-up (`Front = −X`, `Rear = +X`, `Left = −Y`, `Right = +Y`, `Lower Hull Underside = Z = 0.0 mm`, `Ground Plane = Z = −12.0 mm`)

---

## 1. Design 1 Component Inventory (`solidcraft_cad/01_Cute_N20_4WD`)

| Part ID | SolidCraft Part File | Qty | Material | Extents `X × Y × Z` (mm) | Functional Role & Fastening |
|---|---|---:|---|---|---|
| `D1-01` | `parts/enclosed_lower_hull.scprt` | 1 | PETG Matte Graphite | `154.0 × 105.0 × 39.5` | Ribbed monocoque lower tub (`4 mm` sealed belly, internal longitudinal/transverse ribs, wheel-arch portals, `28` M3 heat-set insert bores) |
| `D1-02` | `parts/n20_motor_bracket.scprt` | 4 | PETG Gunmetal | `29.0 × 29.2 × 15.5` | Preserved configurable 12V N20 motor brackets (`2× M3` top screws each) |
| `D1-03` | `parts/n20_motor_ref.scprt` | 4 (ref) | Steel (Ref) | `12.0 × 34.5 × 10.0` | Preserved 12V N20 geared motor + 3 mm D-shaft reference solid |
| `D1-04` | `parts/wheel_hub.scprt` | 4 | PETG Dark Grey | `30.0 × 30.0 × 10.5` | Preserved positive-lock 3 mm D-bore hub (`0°` radial M3 grub lock + `3× M3` wheel bolts) |
| `D1-05` | `parts/wheel_tyre.scprt` | 4 | TPU 95A Carbon Black | `50.0 × 50.0 × 16.0` | Preserved `Ø50 × 16 mm` 12-lug rugged tyres (`12.0 mm` flush ground clearance) |
| `D1-06` | `parts/battery_platform.scprt` | 1 | PETG Dark Graphite | `74.0 × 43.0 × 5.5` | Central low-CoG flat adaptable battery platform (`4× M3` flush screws + 3 pairs of under-bed Velcro strap slots) |
| `D1-07` | `parts/battery_pack_ref.scprt` | 1 (ref) | Placeholder (Ref) | `66.0 × 36.0 × 18.0` | Adaptable flat battery placeholder volume |
| `D1-08` | `parts/internal_electronics_frame.scprt` | 1 | PETG Dark Graphite | `146.0 × 90.0 × 3.5` | Internal ring-deck at `Z = 22.5 mm` (`8× M3` into hull ledges) framing `76 × 45 mm` central battery chimney |
| `D1-09` | `parts/front_camera_mount.scprt` | 1 | PETG Gunmetal | `10.0 × 36.0 × 27.5` | Recessed central front camera bracket (`2× M3`) behind protective clear window |
| `D1-10` | `parts/esp32_controller_mount.scprt` | 1 | PETG Gunmetal | `35.0 × 34.0 × 5.5` | Enclosed rear controller carrier (`4× M3`) with RF antenna keep-out window |
| `D1-11` | `parts/upper_body_shell.scprt` | 1 | ASA Matte Graphite | `154.0 × 107.0 × 39.8` | Angular faceted upper monocoque shell (**Zero LiDAR**), 4 downward motor dirt shields, recessed camera hood & `8× M3` perimeter screws |
| `D1-12` | `parts/camera_window.scprt` | 1 | Clear PC / PETG | `29.0 × 10.6 × 2.0` | Protective transparent front camera window seated in nose pocket |
| `D1-13` | `parts/battery_access_cover.scprt` | 1 | ASA Matte Black | `85.2 × 54.2 × 4.8` | Quick-release flush central top battery cover (`4× M3` into roof inserts, stepped dust-labyrinth lip) |
| `D1-14` | `parts/side_service_panel.scprt` | 2 | ASA Subtle Dark Grey | `49.2 × 5.8 × 31.6` | Removable Left & Right maintenance panels (`2× M3` each) with zero-line-of-sight S-labyrinth dust louvers |
| `D1-15` | `parts/rear_maintenance_panel.scprt` | 1 | ASA Subtle Dark Grey | `7.6 × 99.0 × 19.0` | Removable rear electronics cover (`4× M3`) with recessed power-switch, charge-port & USB-C shrouds + dust louvers |
| `D1-16` | `parts/front_bumper.scprt` | 1 | TPU 95A Carbon Black | `14.0 × 107.0 × 25.5` | Angular front bumper (`4× M3`) with Left & Right (`Y = ±26.5`) recessed ultrasonic mounts & crush cells |
| `D1-17` | `parts/rear_bumper.scprt` | 1 | TPU 95A Carbon Black | `12.0 × 107.0 × 19.8` | Angular rear impact bumper (`4× M3`) with internal crush cells |
| `D1-18` | `parts/fit_calibration_coupon.scprt` | (gauge) | PETG Gunmetal | `68.0 × 22.0 × 6.0` | Anycubic Kobra X calibration coupon (M3/M4 clearance, M3/M4 inserts & 3 mm D-shaft) |
| `D1-19` | `parts/ultrasonic_transducer_ref.scprt` | 2 (ref) | Aluminum (Ref) | `12.0 × 18.0 × 18.0` | Left & Right recessed ultrasonic sensor reference envelopes |

---

## 2. Master Dimensional Summary

| Specification | Design 1 — Fully Enclosed Rugged 4WD Rover (`01_Cute_N20_4WD`) |
|---|---:|
| **Overall Length × Width × Height** | **`180.0 × 143.0 × 72.0 mm`** (`[−91.0, −71.5, −12.0]` .. `[+89.0, +71.5, +60.0]`) |
| **Enclosed Body Hull (`L × W × H`)** | `154.0 × 107.0 × 60.0 mm` (`180.0 mm` with integrated TPU bumpers) |
| **Preserved Wheelbase / Track Width** | **`104.0 mm`** (`X = ±52.0`) / **`127.0 mm`** (`Y = ±63.5`) |
| **Preserved Wheels & Ground Clearance** | **`Ø50.0 × 16.0 mm`** rugged tyres / **`12.0 mm`** flush static clearance |
| **LiDAR Provisions** | **None (`100%` removed per specification)** |
| **Integrated Sensors** | `1×` Central recessed camera (`Y = 0, Z = 45.8`) behind `2 mm` clear window + `2×` Recessed front-bumper ultrasonics (`Y = ±26.5, Z = 13.5`) |
| **Anycubic Kobra X (`260³ mm`) Check** | **PASS** — max part `154.0 × 107.0 × 39.8 mm`; `16 / 16` printable STLs at `Z_min = 0.000 mm` (`0` supports) |
| **Centre of Gravity & Stability** | **`[−2.02, −0.14, +19.58] mm`** (`31.58 mm` above ground), **`49.98 mm`** static stability margin |
