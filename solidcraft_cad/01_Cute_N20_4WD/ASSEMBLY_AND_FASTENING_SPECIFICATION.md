# Design 1 — Assembly, Fastening & Anycubic Kobra X Manufacturing Specification
## Fully Enclosed Rugged 4WD Robotic Rover (`01_Cute_N20_4WD/cute_rover_assembly.scasm`)

**Configuration:** Design 1 Only — Fully Enclosed Rugged 4WD Robotic Exploration Vehicle (**Zero LiDAR** — retains only the integrated recessed central front camera behind a protective transparent window and two recessed left/right front-bumper ultrasonic sensors).  
**Overall Envelope:** `180.0 × 143.0 × 72.0 mm` (`[−91.0, −71.5, −12.0]` to `[+89.0, +71.5, +60.0] mm`)  
**Preserved 4WD Drivetrain:** `104.0 mm` wheelbase (`X = ±52.0 mm`), `127.0 mm` track width (`Y = ±63.5 mm`), `Ø50.0 × 16.0 mm` 12-lug rugged wheels, **`12.0 mm` flush static ground clearance**, `SHAFT_Z = 13.0 mm`, exact N20 motor mounting coordinates (`X = ±40.8, ±63.2 mm`, `Y = ±39.5 mm`).  
**Target FDM Printer:** **Anycubic Kobra X (`260 × 260 × 260 mm` build volume)** — largest single component is `154.0 × 107.0 × 39.8 mm` (`59% × 41% × 15%` of build volume; `16 / 16` printable STLs bed-oriented flat at `Z_min = 0.000 mm` requiring **zero overhang supports**).

---

## 1. Separate Printable Body & Drivetrain Components (Anycubic Kobra X Schedule)

| Part # | File (`parts/*.scprt` & `exports/stl/*.stl`) | Qty | Recommended Material & Industrial Finish | Part Extents `X × Y × Z` (mm) | Bed Print Face (`Z_min = 0`) |
|---|---|---:|---|---|---|
| `D1-01` | `enclosed_lower_hull` | 1 | **PETG** — Matte Dark Graphite (`#18181b`) | `154.0 × 105.0 × 39.5` | Flat on `4 mm` lower belly (`0` supports) |
| `D1-02` | `n20_motor_bracket` | 4 | **PETG** — Dark Gunmetal (`#374151`) | `29.0 × 29.2 × 15.5` | Flat on `3.2 mm` base flange (`0` supports) |
| `D1-04` | `wheel_hub` | 4 | **PETG** — Dark Grey (`#3f3f46`) | `30.0 × 30.0 × 10.5` | Flat on inboard hub flange (`0` supports) |
| `D1-05` | `wheel_tyre` | 4 | **TPU 95A** — Matte Carbon Black (`#111827`) | `50.0 × 50.0 × 16.0` | Flat on outboard wheel face (`0` supports) |
| `D1-06` | `battery_platform` | 1 | **PETG** — Dark Graphite (`#27272a`) | `74.0 × 43.0 × 5.5` | Flat on underside (`0` supports) |
| `D1-08` | `internal_electronics_frame` | 1 | **PETG** — Dark Graphite (`#27272a`) | `146.0 × 90.0 × 3.5` | Flat on underside (`0` supports) |
| `D1-09` | `front_camera_mount` | 1 | **PETG** — Gunmetal (`#3f3f46`) | `10.0 × 36.0 × 27.5` | Flat on front upright face (`0` supports) |
| `D1-10` | `esp32_controller_mount` | 1 | **PETG** — Gunmetal (`#3f3f46`) | `35.0 × 34.0 × 5.5` | Flat on underside (`0` supports) |
| `D1-11` | `upper_body_shell` | 1 | **ASA** — Matte Dark Graphite (`#23272e`) | `154.0 × 107.0 × 39.8` | Upside-down on flat `Z = 60` roof (`0` supports) |
| `D1-12` | `camera_window` | 1 | **Clear PC / Acrylic / Clear PETG** | `29.0 × 10.6 × 2.0` | Flat (`2 mm` clear optical sheet or transparent print) |
| `D1-13` | `battery_access_cover` | 1 | **ASA** — Matte Black (`#18181b`) | `85.2 × 54.2 × 4.8` | Upside-down on flat top hatch face (`0` supports) |
| `D1-14` | `side_service_panel` | 2 | **ASA** — Subtle Dark Grey (`#3f3f46`) | `49.2 × 5.8 × 31.6` | Flat on outer side armor face (`0` supports) |
| `D1-15` | `rear_maintenance_panel` | 1 | **ASA** — Subtle Dark Grey (`#3f3f46`) | `7.6 × 99.0 × 19.0` | Flat on outer rear armor face (`0` supports) |
| `D1-16` | `front_bumper` | 1 | **TPU 95A** — Matte Carbon Black (`#141619`) | `14.0 × 107.0 × 25.5` | Flat on front impact face (`0` supports) |
| `D1-17` | `rear_bumper` | 1 | **TPU 95A** — Matte Carbon Black (`#141619`) | `12.0 × 107.0 × 19.8` | Flat on rear impact face (`0` supports) |
| `D1-18` | `fit_calibration_coupon` | 1 | **PETG** — Gunmetal (`#374151`) | `68.0 × 22.0 × 6.0` | Flat calibration gauge (print first!) |

*(Non-printable reference check solids in `parts/`: `n20_motor_ref.scprt`, `battery_pack_ref.scprt`, `ultrasonic_transducer_ref.scprt`.)*

### Anycubic Kobra X Recommended Slicer Settings
- **Nozzle / Layer:** `0.4 mm` nozzle, `0.20 mm` layer height, `4` wall perimeters (`1.6 mm` shell), `5` top/bottom solid layers, `25–35%` gyroid infill.
- **ASA Exterior Panels (`upper_body_shell`, `battery_access_cover`, `side_service_panel`, `rear_maintenance_panel`):** Use a `5–8 mm` outer brim and draft shield / enclosure to prevent corner warp; ASA provides UV and outdoor weather resistance.
- **TPU 95A Components (`wheel_tyre`, `front_bumper`, `rear_bumper`):** `25%` cubic/gyroid infill so the internal horizontal bumper crush pockets flex progressively under impact while providing high-grip tyre traction.

---

## 2. Mechanical Fastening & Brass Heat-Set Insert Schedule

Every enclosure panel, bumper, and internal sub-assembly is mechanically fastened using conventional **M3 socket/button-head screws and M3 brass heat-set threaded inserts** (`Ø4.2 mm` melt-in bores pre-modeled throughout — zero glue or permanent sealing):

| Fastened Joint | Screw Size & Qty | Heat-Set Insert / Nut Location | Coordinates (`mm`) & Serviceability |
|---|---|---|---|
| **1. Upper Body Shell → Lower Hull** | `8 × M3 × 12 mm` SHCS | `8 × M3 × 5.7 mm` brass inserts in top of `enclosed_lower_hull` pillars (`Z = 39.5`) | `(±72.0, ±48.0)` & `(±31.0, ±49.0)`; recessed flush in angular roof shoulder; lifts off vertically along `+Z` (taking all 4 motor dirt-shield skirts up with it for open motor access) |
| **2. Top Battery Access Cover → Upper Shell** | `4 × M3 × 8 mm` SHCS / Captive Thumb Screws | `4 × M3 × 4.0 mm` brass inserts in roof rabbet corners (`Z = 56.8`) | `(±40.2, ±24.8)`; stepped dust-labyrinth lip; **allows full battery swap from top in 15 s without removing upper shell** |
| **3. Left & Right Side Service Panels → Hull** | `4 × M3 × 10 mm` SHCS (`2/panel`) | `4 × M3 × 4.0 mm` horizontal brass inserts in B-pillar rabbet flanges (`|Y| = 49.3, Z = 22.0`) | `(X = ±22.5, Z = 22.0)`; pops off laterally (`±Y`) to inspect/wire Left motor-driver shelf & Right BMS/buck shelf |
| **4. Rear Maintenance Panel → Rear Pillars** | `4 × M3 × 10 mm` SHCS | `4 × M3 × 5.0 mm` horizontal brass inserts in rear corner pillars (`X = +77.0`) | `(Y = ±46.5, Z = 24.0 & 35.5)`; removes independently of upper shell to expose rear ESP32 controller & power bus while keeping switch, charging port & USB-C accessible externally when closed |
| **5. Front Ultrasonic Bumper → Front Bulkhead** | `4 × M3 × 12 mm` SHCS | `4 × M3 × 5.0 mm` horizontal brass inserts in front bulkhead (`X = −77.0, Z = 11.0`) | `(Y = ±48.0 & ±8.5, Z = 11.0)`; deep `8.5 mm` front socket-head counterbores |
| **6. Rear Impact Bumper → Rear Bulkhead** | `4 × M3 × 12 mm` SHCS | `4 × M3 × 5.0 mm` horizontal brass inserts in lower rear sill (`X = +77.0, Z = 11.0`) | `(Y = ±48.0 & ±18.0, Z = 11.0)`; sits below `Z = 20.2 mm` rear maintenance panel so rear maintenance cover removes without touching rear bumper |
| **7. Internal Electronics Ring-Deck → Hull** | `8 × M3 × 8 mm` BHCS | `8 × M3 × 5.0 mm` vertical brass inserts in internal `Z = 22.5` hull ledges | `(±31.0, ±41.5)` & `(±70.5, ±39.0)`; frames central `76 × 45 mm` unobstructed battery extraction chimney |
| **8. N20 Motor Brackets → Lower Hull Floor** | `8 × M3 × 10 mm` SHCS (`2/motor`) | Flush underside `Ø6.4 × 1.6 mm` recesses (`M3` locknuts or `M3 × 4 mm` inserts) | Preserved `(X = ±40.8, ±63.2; Y = ±39.5)`; straight vertical hex-driver access when upper shell is lifted |
| **9. Battery Platform → Central Hull Floor** | `4 × M3 × 8 mm` Low-Profile Screws | Flush underside recesses + recessed top head pockets | `(X = ±26.0, Y = ±15.0)`; leaves flat snag-free bed with 3 pairs of under-bed adjustable Velcro strap tunnels |
| **10. Front Camera & Rear ESP32 Mounts** | `6 × M3 × 8 mm` BHCS (`2 + 4`) | M3 nuts / inserts under `internal_electronics_frame` (`Z = 26.0`) | Camera at `(X = −65.0, Y = ±12.0)` behind clear `29 × 10.6 × 2 mm` window; ESP32 at `(X = +42/+70, Y = −28.5/+0.5)` |
| **11. Wheel Hubs & Rugged Tyres (×4)** | `4 × M3 × 6 mm` Grub + `12 × M3 × 14 mm` SHCS | Captured M3 hex nuts (`0°` radial D-flat lock + `3×` axial wheel pockets) | Radial grub screw accessible through `Ø4.5 mm` wheel rim port |

---

## 3. Assembly Sequence & Maintenance Access

1. **Heat-Set Insert Installation:** First print `fit_calibration_coupon.stl` to confirm soldering-iron insert fit, then press the `28` M3 brass heat-set inserts into `enclosed_lower_hull` (`8` top split-line, `8` internal deck ledges, `4` side-panel rabbets, `4` front bumper, `8` rear bumper + rear maintenance panel) and `4` inserts into `upper_body_shell`'s top battery-hatch rabbet.
2. **Lower Drivetrain & Battery Bed:** Bolt `battery_platform` (threading a 10 mm Velcro strap through its under-floor tunnels) and the 4 `n20_motor_bracket`s + 12V N20 motors onto the `Z = 4.0 mm` hull floor. Route motor leads inward through the `8 mm` notches in the `|Y| = 23 mm` longitudinal structural ribs so wires stay completely isolated from the central battery bay and rotating shafts.
3. **Front & Rear Bumpers + Recessed Ultrasonics:** Seat the Left and Right ultrasonic sensors (`Y = ±26.5 mm, Z = 13.5 mm`, configurable `US_BORE_D = 18.5 mm`) into `front_bumper`, feed their leads through the coaxial `Ø19.5 mm` front hull ports, and bolt `front_bumper` and `rear_bumper` onto the hull ends.
4. **Internal Ring Electronics Frame:** Bolt `internal_electronics_frame` onto the `Z = 22.5 mm` ledges. Mount the front camera on `front_camera_mount` (`Z_lens = 45.8 mm`), mount the controller on `esp32_controller_mount` at the rear, and mount motor drivers (Left shelf) and BMS/buck converter (Right shelf).
5. **Rear & Side Service Panels:** Wire the recessed main power switch (`19.2 × 13.0 mm`) and charging port (`12.0 × 8.5 mm`) on `rear_maintenance_panel`, then fasten `rear_maintenance_panel` (`4 × M3`) and the Left/Right dust-baffled `side_service_panel`s (`2 × M3` each).
6. **Upper Body Shell, Camera Window & Top Battery Hatch:** Slide the `29.0 × 10.6 × 2.0 mm` transparent `camera_window` into the internal front nose pocket of `upper_body_shell`, lower `upper_body_shell` onto `Z = 39.5 mm` (its 4 wheel-arch skirts automatically enclose the top half of all 4 motor bays!) and secure with `8 × M3` screws. Drop the flat battery straight down through the top opening, cinch the Velcro strap, plug the connector, and fasten `battery_access_cover` (`4 × M3`).
