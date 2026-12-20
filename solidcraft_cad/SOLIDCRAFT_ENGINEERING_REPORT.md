# SolidCraft Parametric CAD Engineering Report, Technical Validation & Vehicle Comparison

**Project:** Native Parametric SolidCraft Mechanical CAD Rebuild of Two Robotics Rover Platforms  
**CAD Kernel & Engine:** SolidCraft `0.64.0` (Pure-Rust SMLib Exact B-Rep Kernel, Built-in Streamable HTTP MCP Server, Hardware Vulkan PBR Renderer)  
**Units:** Millimetres (`mm`), cubic millimetres (`mm³`), grams (`g`)  
**Coordinate Frame:** Right-handed Z-up (`Front = −X`, `Rear = +X`, `Left = −Y`, `Right = +Y`, `Chassis/Frame Underside Datum = Z = 0.0 mm`)  
**Reference Documents:**
- Phase 1 & 2 Inventory & Master Dimensions: `solidcraft_cad/DIMENSIONAL_REFERENCE_SHEET.md`
- Machine-Generated Validation Telemetry:
  - `solidcraft_cad/01_Cute_N20_4WD/validation/validation_report.json`
  - `solidcraft_cad/02_Rugged_37D_Future_Proof/validation/validation_report.json`

---

## 1. Executive Summary & Native Parametric Modelling Architecture

Both existing robotics vehicles in the repository—**Car 1 (`01_Cute_N20_4WD`)** and **Car 2 (`02_Rugged_37D_Future_Proof`)**—were independently rebuilt from scratch as **native, editable, feature-based SolidCraft 0.64.0 parametric CAD projects** (`*.scprt` part files and `*.scasm` linked assemblies) via SolidCraft's native MCP interface (`solidcraft-cli mcp --headless --http`).

- **Zero Imported Meshes:** No STL or tessellated mesh was imported into any SolidCraft part or assembly. Every solid body is an exact analytical B-Rep constructed from fully constrained 2D sketches (`dof == 0` verified by `sketch.solve` across all **126 sketches**), named user parameters (`parameters.add` + favorite dimensions), extrusions, cuts, multi-plane lofts, circular patterns, assigned physical materials, part numbers, and persistent `body.print_face` 3D-printing orientation tags.
- **Original Project Preserved Untouched:** All existing OpenSCAD files, STL exports, review reports, and web showcase files in `01_Cute_N20_4WD/`, `02_Rugged_37D_Future_Proof/`, `showcase/`, `review/`, and `images/` remain unmodified.

---

## 2. Overall Vehicle & Component Dimensional Specifications (Measured from SolidCraft B-Rep)

All dimensions below are measured directly on the compiled SolidCraft SMLib B-Rep solids (`measure` and `assembly.mass_properties`).

### 2.1 Overall Vehicle Specifications

| Parameter | Car 1 — Cute N20 4WD (`cute_rover_assembly.scasm`) | Car 2 — Rugged 37D 4WD (`rugged_rover_assembly.scasm`) |
|---|---:|---:|
| **Assembly Bounding Box (`min` .. `max`, mm)** | `[−89.0, −68.5, −7.0]` .. `[+75.0, +68.5, +67.0]` | `[−180.0, −161.0, −24.0]` .. `[+180.0, +161.0, +166.0]` |
| **Overall Length (`X`)** | `164.0 mm` | `360.0 mm` |
| **Overall Width (`Y`, Outer Tyre-to-Tyre)** | `137.0 mm` | `322.0 mm` |
| **Overall Height (`Z`, Ground to Highest Point)** | `74.0 mm` | `190.0 mm` |
| **Wheelbase (`X`, Front-to-Rear Axle)** | `104.0 mm` (`X = ±52.0 mm`) | `230.0 mm` (`X = ±115.0 mm`) |
| **Front Track Width (`Y`, Wheel Midplanes)** | `123.0 mm` (`Y = ±61.5 mm`) | `290.0 mm` (`Y = ±145.0 mm`) |
| **Rear Track Width (`Y`, Wheel Midplanes)** | `123.0 mm` (`Y = ±61.5 mm`) | `290.0 mm` (`Y = ±145.0 mm`) |
| **Wheel Diameter × Width** | `Ø45.0 × 14.0 mm` (12 tread grooves) | `Ø100.0 × 32.0 mm` (18 tread grooves) |
| **Static Ground Clearance** | `7.0 mm` (`Z = −7.0 .. 0.0 mm`) | `24.0 mm` (`Z = −24.0 .. 0.0 mm`) |
| **Primary Chassis Dimensions** | `150.0 × 105.0 × 4.0 mm` monolithic PETG plate | `330.0 × 242.0 × 24.0 mm` 6061-T6 aluminium ladder frame (`24 × 24 mm` section) |
| **Upper Electronics Deck** | `120.0 × 98.0 × 3.0 mm` (`Z = 38.0 .. 41.0 mm`) | `220.0 × 180.0 × 6.0 mm` (`Z = 84.0 .. 90.0 mm`) |
| **Clear Inter-Deck Payload Bay Height** | `34.0 mm` (`28.6 mm` clear above battery floor) | `60.0 mm` (`56.0 mm` clear above battery floor) |
| **Battery Compartment Clear Cavity** | `62.0 × 32.0 mm` (`4.6 mm` rim wall, `2.4 mm` floor) | `200.0 × 80.0 mm` (`16.0 mm` rim wall, `4.0 mm` floor) |
| **Unique Parametric `.scprt` Definitions** | `14` (`12` assembled + `1` motor ref + `1` fit coupon) | `18` (`16` assembled + `1` motor ref + `1` opt bearing block) |
| **Assembled Solid Bodies (`measure.body_count`)** | `28` closed manifold B-Rep solids | `36` closed manifold B-Rep solids |
| **Total CAD Solid Volume** | `264,297.08 mm³` (`264.30 cm³`) | `2,695,542.56 mm³` (`2,695.54 cm³`) |
| **Estimated CAD Mass (Structure + Motor Envelopes, excl. Battery/PCBs/Screws)** | `436.00 g` | `6,244.77 g` |

### 2.2 Car 1 (`01_Cute_N20_4WD`) — Individual Parametric Part Specifications

| Part Number | File (`parts/*.scprt`) | Qty in Asm | CAD Extents `[X, Y, Z]` (mm) | Solid Volume (`mm³`) | Sketches (`dof=0`) | Timeline Features | Bed-Oriented Print Face |
|---|---|---:|---|---:|---:|---:|:---:|
| `C1-01` | `base_plate.scprt` | 1 | `[150.0, 105.0, 4.0]` | `59,102.72` | 2 | 4 | Yes (`Z=0` flat) |
| `C1-02` | `n20_motor_mount.scprt` | 4 | `[32.0, 34.9, 14.5]` | `6,931.63` | 8 | 16 | Yes (underside flat) |
| `C1-03` | `n20_motor_envelope.scprt` | 4 (ref) | `[12.0, 39.0, 12.0]` | `3,920.55` | 3 | 6 | N/A (Reference hardware) |
| `C1-04` | `wheel_hub_adapter.scprt` | 4 | `[30.0, 30.0, 10.0]` | `5,816.00` | 6 | 14 | Yes (flange face flat) |
| `C1-05` | `wheel.scprt` | 4 | `[45.0, 45.0, 14.0]` | `13,752.62` | 6 | 14 | Yes (outboard face flat) |
| `C1-06` | `battery_tray.scprt` | 1 | `[90.0, 42.0, 7.0]` | `11,810.33` | 4 | 8 | Yes (`Z=0` floor flat) |
| `C1-07` | `standoff.scprt` | 4 | `[8.0, 8.0, 34.0]` | `1,400.33` | 1 | 2 | Yes (end cap flat) |
| `C1-08` | `top_deck.scprt` | 1 | `[120.0, 98.0, 3.0]` | `33,747.03` | 1 | 2 | Yes (`Z=0` flat) |
| `C1-09` | `esp32_tray.scprt` | 1 | `[58.0, 32.0, 3.0]` | `5,137.05` | 1 | 2 | Yes (`Z=0` flat) |
| `C1-10` | `camera_mount.scprt` | 1 | `[24.0, 36.0, 26.0]` | `4,170.50` | 5 | 10 | Yes (rotated onto rear wall: `[26, 36, 24]`) |
| `C1-11` | `tof_sensor_bar.scprt` | 1 | `[17.0, 90.0, 30.0]` | `9,210.51` | 4 | 8 | Yes (rotated onto front face: `[30, 90, 17]`) |
| `C1-12` | `front_bumper.scprt` | 1 | `[30.0, 110.0, 16.0]` | `7,869.30` | 3 | 6 | Yes (`Z=0` base flat) |
| `C1-13` | `usb_c_charger_mount.scprt` | 1 | `[44.8, 29.8, 17.0]` | `5,965.09` | 8 | 16 | Yes (`Z=0` base flat) |
| `C1-14` | `fit_coupon.scprt` | (gauge) | `[60.0, 20.0, 5.0]` | `5,775.24` | 1 | 2 | Yes (`Z=0` flat) |

### 2.3 Car 2 (`02_Rugged_37D_Future_Proof`) — Individual Parametric Part Specifications

| Part Number | File (`parts/*.scprt`) | Qty in Asm | CAD Extents `[X, Y, Z]` (mm) | Solid Volume (`mm³`) | Sketches (`dof=0`) | Timeline Features | Bed-Oriented Print Face |
|---|---|---:|---|---:|---:|---:|:---:|
| `C2-01` | `side_rail.scprt` | 2 | `[330.0, 24.0, 24.0]` | `158,393.14` | 3 | 6 | Yes (`Z=0` flat) |
| `C2-02` | `cross_member.scprt` | 2 | `[194.0, 24.0, 24.0]` | `108,255.60` | 3 | 6 | Yes (`Z=0` flat) |
| `C2-03` | `motor_mount.scprt` | 4 | `[68.0, 30.0, 46.0]` | `20,910.23` | 7 | 14 | Yes (rotated onto faceplate: `[68, 46, 30]`) |
| `C2-04` | `motor_37d_envelope.scprt` | 4 (ref) | `[37.0, 37.0, 93.0]` | `73,051.64` | 6 | 12 | N/A (Reference hardware) |
| `C2-05` | `wheel_hub.scprt` | 4 | `[42.0, 42.0, 15.0]` | `13,524.15` | 8 | 18 | Yes (flange face flat) |
| `C2-06` | `wheel.scprt` | 4 | `[100.0, 100.0, 32.0]` | `205,674.87` | 7 | 17 | Yes (outboard face flat) |
| `C2-07` | `wheel_bearing_block.scprt` | (4 opt) | `[48.0, 48.0, 10.0]` | `19,752.05` | 2 | 4 | Yes (`Z=0` flat) |
| `C2-08` | `battery_tray.scprt` | 1 | `[208.0, 122.0, 20.0]` | `110,368.28` | 5 | 10 | Yes (`Z=0` floor flat) |
| `C2-09` | `deck_standoff.scprt` | 4 | `[14.0, 14.0, 60.0]` | `8,323.96` | 1 | 2 | Yes (end cap flat) |
| `C2-10` | `electronics_tray.scprt` | 1 | `[220.0, 180.0, 6.0]` | `229,469.77` | 1 | 2 | Yes (`Z=0` flat) |
| `C2-11` | `pi5_mount.scprt` | 1 | `[70.0, 90.0, 9.0]` | `22,864.26` | 2 | 4 | Yes (`Z=0` flat) |
| `C2-12` | `esp32_mount.scprt` | 1 | `[42.0, 65.0, 8.0]` | `11,159.03` | 2 | 4 | Yes (`Z=0` flat) |
| `C2-13` | `camera_mount.scprt` | 1 | `[24.0, 56.0, 38.0]` | `13,255.10` | 5 | 10 | Yes (rotated onto rear wall: `[38, 56, 24]`) |
| `C2-14` | `tof_bracket.scprt` | 1 | `[14.0, 140.0, 26.0]` | `23,040.25` | 3 | 6 | Yes (rotated onto faceplate: `[26, 140, 14]`) |
| `C2-15` | `lidar_mast.scprt` | 1 | `[54.0, 54.0, 70.0]` | `105,243.89` | 6 | 11 | Yes (`Z=0` base flange flat; 45° lofted top) |
| `C2-16` | `lidar_plate.scprt` | 1 | `[110.0, 110.0, 6.0]` | `68,900.07` | 1 | 2 | Yes (`Z=0` flat) |
| `C2-17` | `bumper.scprt` | 2 | `[29.0, 242.0, 30.0]` | `111,279.76` | 3 | 6 | Yes (flipped onto top rail tabs, zero support) |
| `C2-18` | `side_panel.scprt` | 2 | `[114.0, 4.0, 80.0]` | `34,722.75` | 1 | 2 | Yes (laid flat `[114, 80, 4]`) |

---

## 3. Phase 6 — Mechanical Assembly & Kinematic Joint Architecture

Both assemblies (`cute_rover_assembly.scasm` and `rugged_rover_assembly.scasm`) link external `.scprt` part definitions via `component.insert_design` (`reuse: true` for repeated instances, preserving proper `SO(3)` rigid-body transforms without reflection matrices) and enforce realistic mechanical degrees of freedom:

1. **Datum Grounding (`occurrence.ground`):**
   - Car 1 grounds `base_plate:1` at `Z = 0..4 mm`.
   - Car 2 grounds `side_rail:1` at `Y = −109 mm, Z = 0..24 mm`.
2. **Bolted Structural Sub-Frame (`joint.rigid_group`):**
   - All bolted structural plates, motor mounts, clamped/bolted motor housings, standoffs, upper decks, electronics carriers, bumpers, and sensor brackets are locked into a rigid assembly group (`19` structural joints on Car 1; `27` structural joints on Car 2), leaving **zero floating occurrences** (`floating == []`).
3. **Drivetrain Revolute Joints & Differential Motion Links:**
   - Each of the 4 wheel hubs connects to its coaxial motor output shaft via a `revolute` joint (`Axle_FL`, `Axle_RL`, `Axle_FR`, `Axle_RR` on Car 1 at `[±52.0, ±54.5, 15.5]`; `Axle37D_FL`, `Axle37D_RL`, `Axle37D_FR`, `Axle37D_RR` on Car 2 at `[±115.0, ±129.0, 26.0]`) turning strictly about the `±Y` axle vector.
   - Each tyre/wheel bolts to its wheel hub via a dedicated `rigid` joint (`WheelBolts_*`).
   - Two `joint.motion_link` constraints (`ratio = 1.0`) synchronize `FL ↔ RL` and `FR ↔ RR` to represent left/right differential skid-steer channel coupling, leaving exactly **2 independent drivetrain degrees of freedom** (left drive channel and right drive channel) with **zero kinematic conflicts** (`conflicts == []`).
4. **Native Coaxial Exploded Assembly Views (`explode.create`):**
   - Stored directly inside each `.scasm` document under the view name `"Exploded Assembly"` (activated non-destructively via `explode.show`).
   - All four motor–hub–wheel sub-assemblies explode **strictly coaxially** along `±Y` (`ΔZ = 0` relative to motor shaft centerline), while decks, standoffs, and electronics carriers explode vertically along `+Z` and bumpers pull axially along `±X`.

---

## 4. Phase 5 — Mechanical & Robotics Engineering Evaluation and Improvements

### 4.1 Operating Environment Suitability

| Surface / Condition | Car 1 (`01_Cute_N20_4WD` — `Ø45 mm` wheels, `7.0 mm` clearance) | Car 2 (`02_Rugged_37D_Future_Proof` — `Ø100 mm` wheels, `24.0 mm` clearance) |
|---|---|---|
| **Indoor Tiles / Hard Floors** | **Optimal.** Compact `164 × 137 mm` footprint, low `436 g` structural mass, minimal skid-steer scrub torque. Recommend TPU 95A tyres or silicone O-ring sleeves over PETG treads. | **Capable (High Grip).** Wide `290 mm` track and `>6.2 kg` chassis/motor mass require soft TPU tyres and ramped PWM acceleration to avoid floor scuffing during pivot turns. |
| **Outdoor Packed Soil & Dirt** | **Limited / Dry Smooth Paths Only.** `7.0 mm` underbody clearance and open N20 gearboxes risk dust ingress and bottoming out on ruts `>6 mm`. | **Well Suited.** `24.0 mm` rail clearance, sealed rear-encoder 37D cans, `32 mm` wide 18-lug treads, and `80 mm` tall side splash panels protect the lower battery bay. |
| **Small Stones (`5–20 mm`)** | **Unsuitable (`>5 mm`).** Stones larger than `7 mm` strike `base_plate` (`Z = 0`). | **Well Suited (up to `~20 mm`).** `Ø100 mm` wheel radius (`R = 50 mm`) provides a low obstacle contact angle (`<45°` for `15 mm` stones) and `24 mm` clear underbody span. |
| **Grass** | **Unsuitable.** `7.0 mm` belly clearance drags on turf blades, stalling miniature N20 gearmotors. | **Short / Mown Lawn Only (`≤25 mm` compressed).** `24.0 mm` static clearance handles short dry lawn; tall or wet thick grass requires larger `Ø120–130 mm` wheels. |
| **Moderate Slopes (`10°–20°`)** | **Indoor Ramps (`≤12°–15°`).** Low CoG (`~21 mm` height) prevents tipping (`48.35 mm` static stability margin), limited mainly by N20 torque and tyre friction. | **Outdoor Slopes (`≤20°`).** Central between-rails battery placement (`Z = 8..24 mm`) yields a `114.13 mm` static stability margin inside the `230 × 290 mm` wheel contact polygon. |

### 4.2 Subsystem Engineering Review & Documented Refinements

1. **Chassis & Printability:**
   - Car 1 maintains `4.0 mm` base thickness (`3.0 mm` upper deck) with rounded `R5 mm` stress-relieved corners; Car 2 uses `24 × 24 mm` aluminium rails (`6.5 mm` continuous web beneath milled `Ø39 mm` motor U-pockets) joined by `24 × 24 × 194 mm` crossmembers and a `6.0 mm` upper deck.
   - Every printable SolidCraft part has its primary flat build-plate face tagged via `body.print_face`, and `lidar_mast.scprt` uses a native **45° multi-plane lofted frustum** transitioning from the `38 × 38 mm` column to the `54 × 54 mm` top flange so all 30 printable parts slice at `Z_min = 0.0 mm` with **zero sacrificial overhang supports**.
2. **Wheels, Hubs & Axle Alignment (Justified Refinements):**
   - **Tread Lug Phase Alignment (Both Cars):** In the original OpenSCAD wheels, groove cuts landed directly on cardinal `90°/270°` axes (`0.051 mm` height loss on Car 1; `0.0625 mm` on Car 2). Offsetting the circular groove pattern by half a pitch (`15°` on Car 1's 12-groove wheel; `5°` on Car 2's 18-groove wheel) preserves identical lug geometry and count while placing solid cylindrical tyre arcs at `0°/90°/180°/270°`, achieving exact `Ø45.000 mm` / `Ø100.000 mm` standing diameters and exact `7.000 mm` / `24.000 mm` ground clearances.
   - **Positive Torque Lock & Access:** Car 1 hubs use a `30°` radial M3 captured square/hex nut pocket aligned with a `Ø4.4 mm` wheel Allen-driver window (avoiding interference with the 3× axial M3 wheel bolts at `90°/210°/330°`). Car 2 hubs model the **true `Ø6.25 mm / 5.65 mm flat` D-bore** with a radial M4 captured-nut set screw at `0°` (`+X`) aligned with a `Ø5.2 mm` radial wheel driver port, plus exact Pololu 37D **regular-hexagon `R = 15.5 mm` (`Ø31 mm` PCD)** 6× M3 counterbored motor mount holes.
3. **Electronics & Future Sensor Expansion:**
   - **Car 1 Expansion:** Carries ESP32 / ESP32-S3 (`esp32_tray`), SoBotz 2S USB-C boost charger (`usb_c_charger_mount`), forward camera (`camera_mount`), and 3× VL53L0X ToF bar (`tof_sensor_bar`). As a documented refinement, `top_deck.scprt` now includes a dedicated **`58 × 23 mm` M2.5 (`Ø2.9 mm`) mounting pattern** on its open left bay (`Y = −44.5, −21.5 mm`) so a **Raspberry Pi Zero 2 W** can bolt directly alongside the ESP32 tray without modifying deck dimensions, while small 2D LiDAR pucks (e.g., LD19 / LD06) can mount over the central deck grid.
   - **Car 2 Expansion:** Simultaneously accommodates **Raspberry Pi 5** (`pi5_mount`, `49 × 58 mm` M2.5 integral risers + under-board cooling vent), **ESP32-S3** (`esp32_mount`), **360° 2D LiDAR** (`lidar_mast` + `110 × 110 mm` `lidar_plate` with continuous `Ø16 mm` internal cable conduit), wide-angle/stereo camera (`camera_mount`), 3-zone forward ToF/Ultrasonic array (`tof_bracket`), dual `28 × 14 mm` deck wire slots, side-bay M3 grids (`Y = ±52, ±72 mm`) for dual H-bridge drivers and buck converters, and identical M4 accessory bores on the **rear bumper** for drop-in rear ultrasonic/ToF collision sensors.

---

## 5. Phase 7 — Technical Validation Results & Known Limitations

### 5.1 Automated SolidCraft B-Rep & Kinematic Validation Summary

| Validation Gate | Tool / Method | Car 1 (`01_Cute_N20_4WD`) | Car 2 (`02_Rugged_37D_Future_Proof`) | Status |
|---|---|---|---|---|
| **2D Sketch Constraint Solve** | `sketch.solve` (`dof == 0`) | `53 / 53` sketches `dof = 0` | `73 / 73` sketches `dof = 0` | **PASS** |
| **Feature Timeline Health** | `measure.timeline` | `110` features, `0` errors, `0` warnings | `146` features, `0` errors, `0` warnings | **PASS** |
| **Static B-Rep Interference** | `inspect.interference` (SMLib exact solid boolean) | `0` overlaps (`47` candidate pairs, `0` unchecked) | `0` overlaps (`54` candidate pairs, `0` unchecked) | **PASS** |
| **Kinematic Assembly Solve** | `joint.list` | `27` joints, `2` links, `0` conflicts, `0` floating | `35` joints, `2` links, `0` conflicts, `0` floating | **PASS** |
| **Dynamic 360° Wheel Rotation Sweep** | `motion.study` (24 steps, `0°→360°`) + `motion.interference` | `clear = true`, `truncated = false` | `clear = true`, `truncated = false` | **PASS** |
| **Tip-Over Contact Polygon Stability** | `assembly.stability` (4 tyre contact points) | `stable = true` (`48.35 mm` CoM margin) | `stable = true` (`114.131 mm` CoM margin) | **PASS** |
| **Parametric Edit & Rebuild Test** | MCP `check_parameters` | `base_plate` `CHASSIS_L: 150 → 160 mm` (`0` errors) | `side_rail` `RAIL_L: 330 → 350 mm` (`0` errors) | **PASS** |
| **STEP Interoperability Export** | ISO-10303-21 `MANIFOLD_SOLID_BREP` check | `15 / 15` `.step` files valid | `19 / 19` `.step` files valid | **PASS** |
| **3D-Print STL Orientation & Watertightness** | `body.print_face` + `trimesh` check | `13 / 13` printable STLs watertight & `Z_min = 0.000 mm` | `17 / 17` printable STLs watertight & `Z_min = 0.000 mm` | **PASS** |

### 5.2 Honest Engineering Limitations (What Cannot Be Validated Automatically in CAD)

1. **No Structural FEA / Impact Load Certification:** Geometric non-interference and static CoM stability do **not** certify structural strength, fatigue life, layer-adhesion delamination resistance, or bumper crash energy absorption. Physical load and drop testing on printed prototypes is required before quoting payload ratings.
2. **Unverified Physical Vendor Component Tolerances:** Exact dimensions of commercial off-the-shelf items not accompanied by vendor STEP datasheets in the repository—specifically N20 gearbox tolerance variations across suppliers, 37D rear encoder housing length (`93 mm` nominal envelope), battery pack shrink-wrap + XT30/XT60 wire-bend envelopes, and H-bridge/buck-converter PCB hole patterns—must be verified with digital calipers against purchased hardware (and adjusted via the top-level SolidCraft parameters + `fit_coupon.scprt` test print).
3. **Skid-Steer Dynamic Scrub & Grass Drag:** Rigid 4WD skid-steering relies on lateral tyre slip during turns; actual turning current draw, motor thermal rise, and wheel slip on loose dirt or damp grass must be characterized empirically with motor current telemetry.
4. **Fasteners, Wiring Harnesses & Electronics Mass Excluded from CAD Mass:** `assembly.mass_properties` includes all structural parts and steel motor reference envelopes (`436.0 g` for Car 1; `6,244.8 g` for Car 2) but intentionally excludes unmodelled M2.5/M3/M4 screws, LiPo/LiFePO4 cells, PCBs, and wiring looms rather than fabricating decorative geometry.

---

## 6. Phase 9 — Side-by-Side Comparison of Completed SolidCraft Designs

| Engineering Criterion | Car 1 — Cute N20 4WD (`01_Cute_N20_4WD`) | Car 2 — Rugged 37D 4WD (`02_Rugged_37D_Future_Proof`) | Engineering Assessment & Trade-Off |
|---|---|---|---|
| **Overall Envelope (`L × W × H`)** | `164.0 × 137.0 × 74.0 mm` | `360.0 × 322.0 × 190.0 mm` | Car 1 occupies **9.2% of Car 2's bounding volume** (`1.66 L` vs `22.03 L`), enabling desktop/maze agility; Car 2 scales up `2.20×` in length and `2.35×` in width for outdoor stability. |
| **Wheelbase** | `104.0 mm` | `230.0 mm` | Car 1 turns tightly in narrow indoor corridors (`<250 mm`); Car 2's `230 mm` pitch span resists pitch oscillation over outdoor bumps and ramps. |
| **Track Width (Front / Rear)** | `123.0 mm / 123.0 mm` | `290.0 mm / 290.0 mm` | Both use favorable wide track-to-wheelbase ratios (`1.18` vs `1.26`) for skid-steer turning and lateral roll stability (`48.4 mm` vs `114.1 mm` CoM stability margin). |
| **Ground Clearance** | `7.0 mm` | `24.0 mm` | Car 1 is strictly an indoor/smooth-surface platform; Car 2 provides `3.43×` greater ground clearance for dirt, gravel (`≤20 mm`), thresholds, and short grass. |
| **Wheel Size (`D × W`)** | `Ø45.0 × 14.0 mm` (12 lugs) | `Ø100.0 × 32.0 mm` (18 lugs, rim ports) | Car 2's `2.22×` larger diameter and `2.29×` wider contact patch dramatically lower ground pressure and obstacle climb angle. |
| **Motor & Hub Arrangement** | 4× N20 micro-gearmotors (`12 × 10 mm` can, `Ø3 mm` shaft) in zip-tie open PETG saddles; M3 radial nut-locked hub (`30°`). | 4× 37D 12V encoder gearmotors (`Ø37 × 93 mm`, `Ø6 mm` D-shaft) bolted via 6× M3 (`Ø31 mm` hex PCD) to `6 mm` L-brackets; true D-bore + M4 set-screw hub + optional 626-2RS pillow block. | Car 1 minimizes cost and print time for light indoor loads; Car 2 delivers closed-loop quadrature odometry and positive metal-to-D-flat torque transmission. |
| **Chassis Structure** | Dual parallel FDM PETG plates (`4 mm` base + `3 mm` deck) on 4× `Ø8 × 34 mm` M3 standoffs. | Hybrid `24 × 24 mm` 6061-T6 aluminium ladder frame (`2× 330 mm` rails + `2× 194 mm` crossmembers) + `6 mm` upper deck on 4× `Ø14 × 60 mm` M4 standoffs + side panels. | Car 1 can be fabricated 100% on any `180 × 180 mm` desktop FDM printer; Car 2 separates structural bending/impact loads into aluminium bar stock while keeping complex brackets printable. |
| **Battery Compartment** | `62 × 32 × 28.6 mm` clear lower bay (`2S LiPo / Dual-14500`, external M3 tabs + under-base strap slots + dedicated USB-C boost charger cradle). | `200 × 80 × 56.0 mm` clear between-rails cradle (`3S LiPo / 4S LiFePO4` up to `~5–6 Ah`, external M4 crossmember ears, dual strap slots, XT60/BMS end cutouts). | Both place battery mass at the lowest central datum between the axles; Car 1 optimizes onboard USB-C convenience, while Car 2 provides `~16×` battery volume capacity for multi-hour autonomy + Pi 5 compute. |
| **Electronics Mounting** | `120 × 98 mm` upper deck: ESP32 carrier (`58 × 32 mm`), USB-C charger cradle, `14 × 24 mm` wire slot, plus newly added `58 × 23 mm` M2.5 Pi Zero 2 W left-bay pattern. | `220 × 180 mm` upper deck: dedicated Pi 5 carrier (`70 × 90 mm`, integral M2.5 risers + cooling vent) + ESP32-S3 carrier (`42 × 65 mm`) + dual `28 × 14 mm` wire slots + side driver grids. | Car 1 suits single-MCU (`ESP32-S3`) or lightweight companion (`Pi Zero 2 W`) control; Car 2 natively hosts full Linux SLAM/vision compute (`Pi 5`) isolated from high-current motor drivers. |
| **Sensor Expansion** | Forward camera L-bracket + 3-aperture VL53L0X ToF bar (`Y = −32, 0, +32 mm`). Limited mast load capacity for spinning LiDAR. | Forward wide camera L-bracket + 3-zone ToF/Ultrasonic bumper bar (`Y = −45, 0, +45 mm`) + elevated `110 × 110 mm` 360° LiDAR tower (`Z = 166 mm` with `Ø16 mm` internal cable bore) + rear bumper M4 sensor ports. | Car 1 provides clean forward obstacle avoidance and FPV/tinyML vision; Car 2 provides unobstructed 360° 2D SLAM LiDAR line-of-sight above all deck electronics. |
| **Mechanical Complexity** | **Low** (`14` unique parts, `28` assembled bodies, `27` joints, single M3 fastener standard). | **Moderate-High** (`18` unique parts, `36` assembled bodies, `35` joints, M2.5 / M3 / M4 multi-tier fastener hierarchy). | Car 1 can be assembled in `<30 minutes` with one 2.5 mm hex driver; Car 2 is a multi-tier modular robotics development platform. |
| **Manufacturing Complexity** | **Pure Desktop 3D Print.** `~174 cm³` total printed polymer (`~220 g` PETG/TPU); fits on a single `180 × 180 mm` build plate; zero supports. | **Hybrid CNC/Cut Aluminium + Large-Bed 3D Print.** Requires `250 × 250 mm` print bed (for `242 mm` bumpers & `220 × 180 mm` deck) plus cut/drilled `24 × 24 mm` aluminium stock (or heavy-wall CF-PETG/ASA print substitution); zero FDM overhang supports. | Neither vehicle is universally "better": **Car 1** is the superior rapid-prototyping, classroom, and indoor swarm platform, whereas **Car 2** is the superior outdoor autonomous SLAM/ROS 2 field rover. |
