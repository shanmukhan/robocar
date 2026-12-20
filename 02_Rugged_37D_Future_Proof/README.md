# Rugged Future-Proof 4WD — Audited & Corrected Parametric CAD

**Status:** CAD geometry audited, corrected, and validated (0 interferences across 630 assembly pairs; 17/17 watertight manifold exports with 0 triangle self-intersections). Exact purchased motor, battery, driver, and LiDAR hardware dimensions remain to be measured before final production fabrication.

Original unmodified source files and before-correction renders are preserved under [`audit/baseline/`](audit/baseline/).

![Corrected Rugged 37D 4WD Assembly](rugged_rover_assembled_preview.png)

## Verified CAD Dimensions (mm)

- **Overall Envelope:** `360.0 × 322.0 × 190.0 mm` (Front = `−X`, Rear = `+X`, Axle = `Y`, Frame underside = `Z = 0`)
- **Structural Frame:** `330.0 × 242.0 × 24.0 mm` aluminium ladder frame (`24 × 24 mm` side rails + two `194 mm` crossmembers at `X = ±66 mm` with milled `Ø39 mm` U-pockets retaining a `6.5 mm` solid aluminium web under each motor)
- **Wheelbase / Track Width:** `230.0 mm` (`X = ±115 mm`) / `290.0 mm` (`Y = ±145 mm`)
- **Wheels & Hubs:** `Ø100.0 × 32.0 mm` off-road wheels; `Ø6 mm` true D-shaft locking hub with radial M4 captured-nut set screw (`12.0 mm` shaft engagement) and 4× M4 counterbored axial bolts
- **Ground Clearance:** `24.0 mm` under aluminium side rails and front/rear bumpers
- **37D Motor Interface:** `6 mm` L-brackets bolted to rail top & outer faces; exact Pololu 37D regular hexagon pattern (`R = 15.5 mm` / `Ø31 mm` PCD, 6× M3 recessed counterbores, `Ø14 mm` pilot bore)
- **Battery Compartment:** Low-CoG center tray on crossmembers (`200 × 80 mm` internal cavity, `4 mm` floor, external M4 mounting ears, `56 mm` vertical clearance to upper deck)
- **Upper Electronics Deck:** `220 × 180 × 6 mm` at `Z = 84 mm` on four `60 mm` structural pillars (`Z = 24..84 mm`), with dual `28 × 14 mm` through-cut cable slots
- **Compute & Autonomy:** Raspberry Pi 5 carrier (true `58 × 49 mm` M2.5 risers + through-vent), ESP32-S3 carrier, forward deck camera (`X = −98`), front bumper 3× ToF bar (`X = −172.5, Z = 30`), and center `70 mm` LiDAR mast (`Ø16 mm` full through-bore, support-free `45°` top flange) supporting `110 × 110 × 6 mm` LiDAR plate at `Z = 160..166 mm`

## Files & Exports

- `rugged_rover_complete.scad` — Authoritative parametric master (`$fn = 96`, centralized config, 15 engineering assertions, indexed `assembly_component(0..35)`)
- `parts/*.scad` — 18 wrappers (17 individual printable/fabricable parts with practical `*_print()` orientations + `assembly.scad`)
- `exports/*.stl` — 17 validated watertight manifold STL/CSG/PNG sets (`Z_min = 0`):
  - Structural aluminium (preferred): `side_rail` (×2), `cross_member` (×2), `motor_mount` (×4), `deck_standoffs` (1 pack of 4)
  - PETG/ASA printed modules: `battery_tray` (×1), `electronics_tray` (×1), `pi5_mount` (×1), `esp32_mount` (×1), `camera_mount` (×1), `tof_bracket` (×1), `lidar_mast` (×1), `lidar_plate` (×1), `bumper` (×2), `side_panel` (×2)
  - Drivetrain prototypes (purchased rubber tyres & metal hubs preferred): `wheel` (×4), `wheel_hub` (×4), plus optional `wheel_bearing_block` (626-2RS `Ø19 OD / Ø6 ID` for extended-shaft builds only)
- **Do not print `rugged_rover_complete.stl` or `parts/assembly.scad`.** They include generic 37D motor envelopes and contacting assembled parts.

## Validation & Reproduction

```bash
cd 02_Rugged_37D_Future_Proof
python3 audit/tooling/export_and_validate_rugged.py --openscad /path/to/openscad --part-previews
python3 ../01_Cute_N20_4WD/audit/tooling/check_self_intersections.py exports/*.stl --output audit/printable_self_intersections.json
```

See [`audit/validation_results.json`](audit/validation_results.json), [`audit/assembly_dimensions.png`](audit/assembly_dimensions.png), [`audit/parts_preview.png`](audit/parts_preview.png), and root [`../ENGINEERING_AUDIT_REPORT.md`](../ENGINEERING_AUDIT_REPORT.md).
