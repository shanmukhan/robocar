# Dual 4WD Robocar — Complete Engineering Audit, CAD Corrections & Interactive 3D Showcase Report

**Audit Date:** 2026-12-21  
**Workspace:** `/home/kesava/Repo/robocar`  
**CAD Compiler / Backend:** OpenSCAD `2026.01.02.ai30348` (`--backend=Manifold`)  
**Mesh & Boolean Validator:** Python 3.12, `trimesh 5.2.5`, `manifold3d 4.0.0`, `numpy 2.5.5`, `scipy 1.18.1`  
**Showcase Runtime:** Three.js `r170` (ES Modules, vendored locally), `OrbitControls`, `STLLoader`, `CSS2DRenderer`

---

## 1. Executive Summary

Both vehicles in this repository—**Car 1 (`01_Cute_N20_4WD`)** and **Car 2 (`02_Rugged_37D_Future_Proof`)**—were recursively inspected, mechanically audited, corrected directly in parametric OpenSCAD, re-exported to watertight manifold STLs, validated with independent Boolean solid-interference and triangle self-intersection checks, and showcased in a responsive, zero-dependency Three.js interactive 3D web application (`showcase/`).

> **File Format Note (`.strl` vs `.stl`):** Recursive repository inspection found **0 `.strl` files** and **65 existing `.stl` files** (plus `.scad`, `.csg`, `.json`, `.csv`, `.md`, `.png`, `.py`, `.html`). All STL exports were freshly regenerated directly from the corrected parametric `.scad` master files; original source files and prior exports were preserved intact as backups before editing.

### Headline Verification Results

| Validation Gate | Car 1 — Cute N20 4WD | Car 2 — Rugged 37D 4WD | Status |
|---|---:|---:|---|
| OpenSCAD Compilation Errors / Warnings | 0 / 0 | 0 / 0 | **PASS** |
| Watertight Manifold Printable/Fabricable Exports (`Z_min = 0`) | 13 / 13 | 17 / 17 | **PASS** |
| Exact Triangle Self-Intersection Crossings | 0 (1,613,700+ pairs) | 0 (3,316,000+ pairs) | **PASS** |
| Placed Assembly Solids Checked | 28 | 36 | **PASS** |
| All-Pairs Solid Boolean Interferences (`>0.001 mm³`) | 0 / 378 pairs | 0 / 630 pairs | **PASS** |
| 360° Wheel Rotation Clearance Checks (4 wheels × 12 angles) | 4 / 4 PASS | 4 / 4 PASS | **PASS** |
| Vertical Service Extraction Checks (battery & motors) | 5 / 5 PASS | 5 / 5 PASS | **PASS** |
| Nominal Hardware / Tool Access & Charger Probes | 9 / 9 + 31 / 31 PASS | Parametric M2.5/M3/M4 verified | **PASS** |
| Live Browser WebGL & Interactive UI QA (Playwright Chromium) | 0 console / 0 HTTP errors | 0 console / 0 HTTP errors | **PASS** |
| Physical Hardware Fit / Production Release | Unverified (pending SKU freeze) | Unverified (pending SKU freeze) | **PROTOTYPE** |

---

## 2. Phase 1 — Complete Project Inventory

| Path | Purpose | Car Association | Dependencies | Identified Issues (Before This Audit) |
|---|---|---|---|---|
| `README.md`, `MANIFEST.txt`, `RESEARCH_NOTES.md` | Top-level CAD pack guide, file manifest, motor/print basis | Shared | References both masters | Outdated notes saying Car 2 was uncorrected and had no STL exports; discontinued Pololu #2826 noted in historical review |
| `01_Cute_N20_4WD/cute_rover_complete.scad` | Authoritative parametric master SCAD (28 placed components) | Car 1 (Cute N20) | Self-contained (`$fn=96`) | 9.4 mm lateral USB-C cradle overhang past 76 mm deck; tight 0.02 mm axial N20 clearance + 0.98 mm rear wall; 5 mm nominal ground clearance tight under M3 nuts; unused `camera_front_mount()` alias |
| `01_Cute_N20_4WD/parts/*.scad` (14 files) | Individual printable wrappers + `assembly.scad` | Car 1 (Cute N20) | `use <../cute_rover_complete.scad>` | Clean (`$fn=96` set, practical print orientations) |
| `01_Cute_N20_4WD/exports/*` (13 sets) | Exported printable STL/CSG/PNG files | Car 1 (Cute N20) | Generated from `parts/*.scad` | Needed regeneration after deck, motor-mount, and clearance corrections |
| `01_Cute_N20_4WD/audit/*` | Prior audit baseline (`audit/baseline/`), tooling, JSON evidence | Car 1 (Cute N20) | Python `trimesh`/`manifold3d` | `validate_cad.py` & `check_charger_access.py` checked `manifold3d 3.x` string `'Error.NoError'`; needed `4.x` `'No error'` compatibility and updated default metrics |
| `02_Rugged_37D_Future_Proof/rugged_rover_complete.scad` | Authoritative parametric master SCAD (now 36 placed components) | Car 2 (Rugged 37D) | Self-contained | **24+ critical engineering blockers** (see Section 4): parallel floating crossmembers, 0 mm clearance, wheels intersecting rails & side bumpers, wrong 37D PCD (`R=17.9` vs `15.5`), broken pilot bore, missing motors/mounts/hubs in assembly, inverted battery tray, floating decks/LiDAR mast, blind cable bores, broken 15 mm thick side panel, M3 holes on M2.5 Pi 5 pattern |
| `02_Rugged_37D_Future_Proof/parts/*.scad` (17 → 18 files) | Individual component wrappers (`deck_standoffs.scad` added) | Car 2 (Rugged 37D) | `use <../rugged_rover_complete.scad>` | Missing `$fn=96` (fell back to coarse 5-sided small holes); lacked practical `*_print()` orientations; missing `deck_standoffs.scad` |
| `02_Rugged_37D_Future_Proof/exports/*` (NEW — 17 sets) | Validated printable/fabricable STL/CSG/PNG exports | Car 2 (Rugged 37D) | Generated from `parts/*.scad` | Previously completely absent |
| `02_Rugged_37D_Future_Proof/audit/*` (NEW) | Preserved original backup (`audit/baseline/`), validation tooling, 36 component STLs, orthographic views | Car 2 (Rugged 37D) | OpenSCAD + Python validator | Previously absent |
| `images/*.png` (7 files) | Concept / marketing infographics | Shared | External artwork | Concept illustrations only (dimensions/styling diverge from actual parametric CAD; never treated as CAD truth) |
| `review/*` | Historical BOM, supplier imagery, 58 findings log | Shared | Historical analysis | Preserved unchanged for historical traceability |
| `showcase/*` (NEW) | Interactive Three.js 3D web showcase (`index.html`, `styles.css`, `viewer.js`, `dimensions.js`, `app.js`, vendored Three.js r170, binary STLs, `data/vehicles.json`) | Both Cars | Served over local HTTP | Newly engineered Phase 4 deliverable |

**Relationship Between Both Car Designs:**  
The two vehicles share no direct SCAD `include`/`use` file dependencies—each directory is a standalone parametric CAD package—but both now adhere to a **unified engineering datum and architecture**: right-handed Z-up coordinate system (Front = `−X`, Rear = `+X`, Axle = `Y`, Chassis/Frame underside = `Z = 0`, Ground = `Z = −GROUND_CLEARANCE`), `$fn = 96` across masters and wrappers, printable modules normalized to `Z ≥ 0`, shared fastener coordinate arrays, indexed `assembly_component(i)` exports, and `manifold3d` all-pairs Boolean validation.

---

## 3. Phase 2 — Engineering & Robotics Audit

### A. Mechanical & 3D-Printability Assessment

1. **Car 1 — Cute N20 4WD (`01_Cute_N20_4WD`)**:
   - **Structure:** Two-deck PETG sandwich (`150 × 105 × 4 mm` base plate, four `Ø8 × 34 mm` standoffs at `(±50, ±14)`, and `120 × 98 × 3 mm` upper electronics deck). Widening the upper deck from `76 mm` to `98 mm` removed the `9.4 mm` unsupported lateral cantilever on the rear-right USB-C charger cradle while preserving `5.5 mm` lateral clearance to the inner wheel faces (`Y = ±54.5 mm`).
   - **Motor Mounting & Wheel Coupling:** Open-top rectangular N20 saddles now provide calibrated `0.4 mm` axial clearance (up from `0.02 mm`), `0.3 mm/side` lateral clearance, a `2.0 mm` (4-perimeter) rear stop wall (up from fragile `0.98 mm`), and dual transverse zip-tie channels. Wheels couple via connected hubs with 3× axial M3×14 bolts (captured inboard hex nuts) and a radial headless M3 grub screw in the free `30°` sector accessible through a `Ø4.4 mm` wheel window.
   - **Printability:** All 13 parts fit comfortably on standard `220 × 220 mm` desktop FDM beds, start at `Z = 0`, and use practical support-minimizing orientations (`wheel_print()`, `camera_mount_print()`, `tof_sensor_bar_print()`). Recommended material: PETG (0.2 mm layers, 4 perimeters); TPU optional for bumper/tyres.

2. **Car 2 — Rugged 37D 4WD (`02_Rugged_37D_Future_Proof`)**:
   - **Hybrid Aluminium + PETG/ASA Structure:** Primary load-bearing chassis uses two `330 × 24 × 24 mm` aluminium side rails joined by two `194 × 24 × 24 mm` aluminium crossmembers (`X = ±66 mm`, M4 horizontal end-bolted). Precision `Ø39 mm` open-top U-pockets milled at `X = ±115 mm` give `1.0 mm` radial clearance around the `Ø37 mm` 37D motors while retaining a continuous `6.5 × 24 mm` (`156 mm²`) solid aluminium web underneath.
   - **37D Motor Interface & Positive D-Shaft Coupling:** Six M3 faceplate holes now sit on the exact Pololu 37D regular hexagon radius **`R = 15.5 mm` (`Ø31 mm` PCD, `15.5 mm` neighbor pitch)** with recessed `Ø6.4 × 2.5 mm` outer counterbores and a `Ø14.0 mm` pilot bore (`6.8 mm` solid metal ligament between pilot and every M3 hole). Motor L-brackets lock onto both the top (`2× M4`) and outer face (`2× M4`) of each side rail with stiffening ribs clear of wrench access. Each `Ø100 × 32 mm` wheel receives a matching stepped hub pocket, 4× M4 counterbored bolts, and a true **6 mm D-shaped bore** plus radial M4 captured-nut set screw engaging `12.0 mm` of the 20 mm shaft (`4.5 mm` from inboard face, accessible via a `Ø5.2 mm` radial wheel window).
   - **Optional Bearing Support:** `wheel_bearing_block()` was corrected from an incompatible 608 (`Ø22 OD / Ø8 ID`) bore to a genuine **626-2RS** (`Ø19.15 mm` seat × `6.2 mm` deep + `Ø14 mm` retention shoulder) pillow block. It is exported as an optional standalone part for extended-shaft builds and deliberately omitted from default direct-drive assembly so hub shaft engagement remains `12.0 mm`.
   - **Printability:** Every printed module uses support-free bed orientations (`motor_mount_print()`, `bumper_print()`, `camera_mount_print()`, `tof_bracket_print()`, `side_panel_print()`, `wheel_print()`, and a `45°` self-supporting top-flange chamfer on `lidar_mast()`). Long 330 mm rails and 242 mm bumpers require aluminium fabrication or ≥250 mm print beds.

### B. Robotics & Terrain Readiness Evaluation

| Robotics Criterion | Car 1 — Cute N20 4WD | Car 2 — Rugged 37D 4WD |
|---|---|---|
| **Indoor Tile / Smooth Floors** | **Well suited** (`Ø45 mm` wheels, `7.0 mm` clearance / `~4.5 mm` under M3 nuts, compact `164 × 137 mm` footprint) | **Well suited** (high precision via 4× AB quadrature encoders & closed-loop PID) |
| **Outdoor Dirt, Soil, Small Stones, Grass** | **Limited** (`7 mm` clearance & `45 mm` rigid printed wheels will snag on stones/tall grass; designed primarily for indoor/smooth surfaces) | **Well suited** (`24.0 mm` ground clearance, `Ø100 × 32 mm` off-road wheels, `230 × 290 mm` wide stance, protective side panels & bumpers; purchased rubber tyres strongly recommended over printed PETG tyres for real traction) |
| **Moderate Slopes & CoG** | Centered lower 2S battery tray keeps CoG low; N20 torque must be matched to selected gear ratio | Low-CoG centered battery bay (`Z = 28..78 mm`, right at axle height `Z = 26 mm`) and wide `290 mm` track resist roll/pitch tipping; rigid 4WD chassis without suspension may lift one wheel on severe ruts (verify motor continuous torque & stall current for target grade) |
| **Electronics Protection & Cable Routing** | Open two-deck frame (indoor use); through-cut deck cable slot (`14 × 24 mm`) + rear-left M3 bay for DRV8833/regulator; central base slots remain covered by battery floor | Enclosed center bay with vented side panels, dual `28 × 14 mm` through-cut deck cable slots, battery XT60/BMS end notches, and continuous `Ø16 mm` internal LiDAR mast conduit from deck to top plate |
| **Future Sensor & Compute Expansion** | ESP32-S3 + Camera + 3× VL53L0X ToF + USB-C 2S charger; limited deck/payload budget for Raspberry Pi or LiDAR | Full dual-compute stack: Raspberry Pi 5 (true `58 × 49 mm` M2.5 risers + `36 × 48 mm` through-vent) + ESP32-S3 + center `360°` LiDAR (`Z = 166 mm`, clear of camera at `Z = 128 mm`) + forward camera + 3× front ToF bar + side bays for MDD10A drivers, IMU, GPS/RTK |

---

## 4. Phase 3 — Before-and-After Engineering Issue Summary

### Car 1 (`01_Cute_N20_4WD`) — Backup at `01_Cute_N20_4WD/audit/backup_pre_audit2/` (Original v1 preserved in `audit/baseline/`)

| ID | Issue Identified | Correction Applied | Verified Outcome |
|---|---|---|---|
| C-01 | `usb_c_charger_mount()` overhung the `76 mm` upper deck laterally by `9.4 mm` (31.5% cantilevered) with off-center bolts | Widened `DECK_W` from `76 mm` to `98 mm` (`Y ∈ [-49, 49]`) and added symmetrical rear-left M3 accessory holes `(27, -28.5)`, `(51, -28.5)` | Zero cantilever (`1.6 mm` deck margin outside cradle), `5.5 mm` wheel clearance, 31/31 charger checks PASS |
| C-02 | `n20_motor_mount()` had `0.02 mm` axial overrun (zero FDM allowance) and fragile `0.98 mm` rear stop wall | Added `MOTOR_AXIAL_CLEARANCE = 0.4 mm` and thickened `MOUNT_REAR_WALL = 2.0 mm` (4 perimeters) | Smooth FDM axial fit while maintaining `1.1 mm` standoff clearance & `0.52 mm` battery-tray clearance |
| C-03 | `5.0 mm` nominal ground clearance left only `~1.6 mm` beneath under-base M3 hex nuts | Raised `GROUND_CLEARANCE` to `7.0 mm` (`SHAFT_Z = 15.5 mm`, static tread clearance `6.95 mm`) | `~4.5 mm` usable clearance even under M3 hardware; all 4 wheel rotations PASS |
| C-04 | Unused `camera_front_mount()` dead alias & ungrouped constants; validator incompatible with `manifold3d 4.0` | Removed dead alias, organized centralized config with 17 parametric assertions, updated validator for `manifold3d 3.x/4.x` | 378/378 pairs 0 interferences; 13/13 STLs 0 crossings; 9/9 hardware probes PASS |

### Car 2 (`02_Rugged_37D_Future_Proof`) — Original Baseline Preserved at `02_Rugged_37D_Future_Proof/audit/baseline/`

| ID | Issue Identified (Original Baseline) | Correction Applied | Verified Outcome |
|---|---|---|---|
| R-01 | Crossmembers (`250 mm` along X at `Y=±55`) ran parallel to side rails (`Y=±125`) with a `44 mm` gap | Sized `CROSS_L = 194 mm` flush between rails, rotated `90°` at `X = ±66 mm`, added matched horizontal M4 end joints | Rigid closed ladder frame; 0 overlap, 0 gap |
| R-02 | `0.0 mm` ground clearance (rails at `Z=0`, wheel bottom at `Z=0`); chassis dragged on ground | Established `Z=0` frame underside datum, `GROUND_CLEARANCE = 24.0 mm`, `SHAFT_Z = 26.0 mm` | Measured static ground clearance = **`24.000 mm`** |
| R-03 | Wheels (`Y=134..166`) overlapped rails (`Y=111..139`) by 5 mm and collided with side-mounted bumpers (`Y=±150`) | Derived `WHEEL_INBOARD_Y = 129 mm` (`8 mm` clear of rails/bumpers, `2 mm` clear of motor plates); moved bumpers to true `±X` ends (`X=±165..±180`) | All 4 wheels pass 360° rotation checks with 0.000 mm³ collision |
| R-04 | Motors, motor mounts, hubs & side panels were completely absent from `assembly()` | Placed all 36 components via indexed `assembly_component(0..35)` with milled `Ø39 mm` rail motor pockets (`6.5 mm` solid web below) | Full mechanically grounded assembly; 630/630 pairs 0 interferences |
| R-05 | 37D bolt circle `R = 17.9 mm` was wrong (`Ø35.8 mm` > motor body) and `Ø30 mm` bore broke screw seats | Corrected to exact `R = 15.5 mm` regular hexagon (`Ø31 mm` PCD) + `Ø14 mm` pilot bore + `6 mm` L-bracket with top/side M4 bolts & recessed M3 counterbores | `6.8 mm` solid metal ligament around every M3 hole; support-free `motor_mount_print()` |
| R-06 | `wheel_hub()` had round `Ø6.15` bore with no torque lock; `wheel()` had no hub pocket or M4 holes | Built true **6 mm D-shaft bore** + captured M4 radial set screw (`0°` sector) + 4× M4 axial nut pockets; added matching stepped wheel pocket, 4× M4 counterbores & `Ø5.2 mm` driver window | `12.0 mm` positive shaft engagement; full wrench access |
| R-07 | `wheel_bearing_block()` used `Ø22 mm` 608 cavity (8 mm ID) incompatible with 6 mm shaft | Redesigned for 626-2RS (`Ø19.15 mm` seat + `Ø14 mm` retention shoulder) as optional extended-shaft standalone export | Watertight manifold export; preserves 12 mm direct-drive shaft engagement |
| R-08 | `battery_tray()` had an inverted roof (`Z=8..12`, hollow bottom) and bolts inside cavity; floated above electronics | Rebuilt with solid `4 mm` floor, open top (`200 × 80 × 16 mm`), 4 external M4 mounting ears on crossmembers (`X=±66, Y=±54`), strap slots & cable notches | Low-CoG centered placement (`4 mm` clear of motor encoders, `56 mm` height to deck) |
| R-09 | `electronics_tray`, `pi5_mount`, `esp32_mount`, `lidar_plate` & `lidar_mast` floated unsupported; LiDAR mast sat 47 mm ABOVE plate with half-blind bore; cable & Pi vents were capped | Added 4× `60 mm` structural `deck_standoffs` (`Z=24..84`), full through-cut cable slots & Pi ventilation, true `58 × 49 mm` M2.5 Pi 5 risers, grounded `70 mm` LiDAR mast (`Z=90..160`) with through `Ø16 mm` cable bore and 45° top chamfer supporting `lidar_plate` (`Z=160..166`) | Complete continuous load path from tyres to LiDAR plate; zero floating geometry |
| R-10 | `camera_mount` & `tof_bracket` were placed sideways (`Y=-155/-160`) floating; `side_panel` violated `rounded_box` radius (`15 mm` thick blob with half-holes) | Moved forward camera to front deck edge (`X=-98`), 3× ToF bar onto front bumper (`X=-172.5, Z=30`), rebuilt `4 mm` vented center-bay side panels (`8 mm` clear of tyres, centered rail bolts) | True `−X` forward orientation; unobstructed camera, ToF & 360° LiDAR views |
| R-11 | Wrappers lacked `$fn=96`, print orientations, and any exported STLs | Updated all 18 `parts/*.scad` wrappers with `$fn=96` & `*_print()` rotations; exported 17 STL/CSG/PNG sets + 36 placed STLs + complete assembly | 17/17 watertight manifold (`Z_min=0`), 0 self-intersections across 3.3M+ triangle pairs |

---

## 5. Final Dimensional Specification Sheet (Derived Strictly from Validated CAD)

All linear measurements are in **millimetres (mm)** from the validated OpenSCAD Manifold STL geometry.

| Parameter | Car 1 — Cute N20 4WD | Car 2 — Rugged 37D 4WD |
|---|---|---|
| **Overall Length** | **164.0 mm** (`X: −89.0 .. +75.0`) | **360.0 mm** (`X: −180.0 .. +180.0`) |
| **Overall Width (Tyre-to-Tyre)** | **137.0 mm** (`Y: −68.5 .. +68.5`) | **322.0 mm** (`Y: −161.0 .. +161.0`) |
| **Overall Height** | **73.95 mm** (`Z: −6.95 .. +67.0`; `74.0 mm` nom.) | **190.0 mm** (`Z: −24.0 .. +166.0`) |
| **Chassis / Structural Frame** | `150.0 × 105.0 × 4.0 mm` PETG base plate | `330.0 × 242.0 × 24.0 mm` aluminium ladder frame (`24 × 24 mm` rails/crossmembers) |
| **Wheelbase** | **104.0 mm** (`X = ±52.0`) | **230.0 mm** (`X = ±115.0`) |
| **Front Track Width** | **123.0 mm** (`Y = ±61.5`) | **290.0 mm** (`Y = ±145.0`) |
| **Rear Track Width** | **123.0 mm** (`Y = ±61.5`) | **290.0 mm** (`Y = ±145.0`) |
| **Wheel Diameter × Width** | **Ø45.0 mm** (`44.90 mm` tread mesh) × **14.0 mm** | **Ø100.0 mm** × **32.0 mm** |
| **Ground Clearance** | **7.0 mm** nominal (**6.95 mm** static tread) | **24.0 mm** nominal & static |
| **Axle Height above Frame Datum `Z=0`** | `15.5 mm` | `26.0 mm` |
| **Wheel-to-Chassis / Mount Clearance** | `2.0 mm` axial to gearbox face (`0.5 mm` to saddle nose); `5.5 mm` lateral to upper deck | `2.0 mm` axial to motor plate; `8.0 mm` lateral to rails/bumpers; `4.0 mm` to side panels; `8.0 mm` wheel-arch to side panels |
| **Upper Electronics Deck** | `120.0 × 98.0 × 3.0 mm` at `Z = 38.0 .. 41.0` (`34 mm` spacers) | `220.0 × 180.0 × 6.0 mm` at `Z = 84.0 .. 90.0` (`60 mm` pillars) |
| **Battery Compartment (Clear Cavity)** | `62.0 × 32.0 mm` (`28.6 mm` clear height to deck; 2S planned) | `200.0 × 80.0 mm` (`56.0 mm` clear height to deck; 4S LFP / 3S LiPo planned) |
| **Motor Interface** | Generic N20 rectangular saddle (`25+6 mm` envelope, `Ø3 × 8 mm` shaft — **unverified SKU**) | Pololu 37D / JGB37-520 family (`R=15.5 mm` 6× M3 hex PCD, `Ø14 mm` pilot, `Ø6 × 20 mm` D-shaft, `12 mm` engagement — **verify exact purchased SKU**) |
| **Controller / Compute Mounts** | ESP32-S3 generic `58 × 32 mm` tray + rear-right USB-C 2S charger cradle (`39 × 18 × 6.3 mm` envelope) | Raspberry Pi 5 carrier (`58 × 49 mm` M2.5 risers + through-vent) + ESP32-S3 `42 × 65 mm` carrier |
| **Camera Position** | Front deck (`X = −48, Y = 0, Z = 41..67`, faces `−X`) | Front deck edge (`X = −98, Y = 0, Z = 90..128`, faces `−X`) |
| **Front ToF Sensor Bar** | Front (`X = −80, Z = 4..34`; 3× `Ø8 mm` apertures at `Y = −32, 0, +32`) | Front bumper top (`X = −172.5, Z = 30..56`; 3× `Ø10 mm` apertures at `Y = −45, 0, +45`) |
| **LiDAR Mount** | Not included on compact rover | Center mast (`X = 0, Y = 0, Z = 90..160`) + `110 × 110 × 6 mm` top plate (`Z = 160..166`) |
| **Chassis Material** | PETG (3D printed) | Aluminium 6061/6063 frame & motor brackets + PETG/ASA printed modules |
| **Drive Configuration** | 4WD differential / skid-steer | 4WD differential / skid-steer with 4× AB quadrature encoders |
| **Total Mass / Motor Torque / Battery Capacity** | **Unverified** (depends on purchased SKU & infill) | **Unverified** (depends on purchased SKU, battery & aluminium gauge) |

### Unverified Physical Hardware Release Conditions
Geometric validation proves watertight meshes and zero CAD solid collisions against declared parametric envelopes—**it does not certify physical production fit for unpurchased components**. Before final quantity fabrication:
1. Measure actual purchased N20 and 37D/JGB37-520 motors (gearbox length, shaft eccentricity, D-flat depth, encoder overhang) and update master parameters if different.
2. Print `01_Cute_N20_4WD/exports/fit_coupon.stl` and one motor mount + wheel hub per car to calibrate FDM printer tolerances.
3. Verify purchased battery pack dimensions (including XT30/XT60 connector bend radius), motor driver boards (DRV8833 / MDD10A / BTS7960), 5 V buck converters, fuses, switches, and purchased rubber tyre hub offsets.

---

## 6. How to Run the Interactive 3D HTML Showcase Locally

The showcase uses standard ES Modules and vendored Three.js `r170` assets (`showcase/vendor/`) with zero build step and zero external CDN requirements. Because browsers block ES module `fetch()` over `file://`, serve the repository root over local HTTP:

```bash
cd /home/kesava/Repo/robocar
python3 -m http.server 8000
```

Then open:

- **`http://localhost:8000/showcase/`**

### Interactive Features Verified
- **Dedicated 3D CAD Studios** for both **Cute N20 4WD** (28 individual binary STLs, 3.30 MB) and **Rugged 37D 4WD** (36 individual binary STLs, 7.75 MB).
- **Full Camera Control:** Mouse drag to rotate, scroll to zoom, right-drag/Shift-drag to pan, plus animated `Iso`, `Front`, `Rear`, `Left`, `Right`, `Top`, `Bottom`, and `Reset` presets.
- **Exact 3D Dimension Overlays:** Toggleable mm dimension lines with arrowheads, dashed witness lines, and color-coded badges (`Overall`, `Drivetrain/Clearance`, `Component`) + `Show All` / `Hide All`.
- **View Modes:** `Standard`, selective `Open View` (`Remove Deck` or `Ghost 14%` exposing internal drivetrain & battery bays without blank-ghosting the whole car), and `Exploded View` with `0–100%` separation slider and deduplicated 3D part labels.
- **Component Inspection:** Click any part in 3D or in the Assembly Tree to highlight it, inspect its exact CAD `X × Y × Z` mm dimensions, volume (`cm³`), SCAD module, and material, or toggle individual part visibility.
- **Side-by-Side Comparison & Audit Summary:** Complete 12-axis comparison matrix and verified orthographic CAD views.
