# Exploded View Alignment Conventions & Lessons Learned

Reference note for authoring and validating exploded views in SolidCraft assemblies (`.scasm`) and the Three.js showcase (`showcase/data/vehicles.json`).

## Incident Summary (Design 1 — `cute_rover_assembly.scasm`)

Two axial-alignment defects occurred in the initial exploded view:

1. **Motor Shaft / Hub / Wheel Z-Offset (`10.0 mm` step):**
   - Each `n20_motor_ref` was translated `+10 mm` in `Z` to clear its upward-open saddle bracket (`n20_motor_bracket`), while `wheel_hub` and `wheel_tyre` stayed at `Z_offset = 0` (`Z = 13.0 mm`).
   - Result: at 100% explode, the motor shaft axis sat at `Z = 23.0 mm` while the hub and wheel centers sat at `Z = 13.0 mm`.
2. **Front Ultrasonic Y-Offset (`±6.0 mm` step):**
   - `ultrasonic_transducer_ref:1` and `:2` were translated `[-36, ±6, -10]` while `front_bumper` was translated `[-58, 0, -10]`.
   - Result: the sensors drifted laterally off the centerline of their bumper pockets (`Y = ±26.5 mm`).

## Fix Applied

- Kept every drivetrain axis coaxial along `(X, Z)` by leaving `n20_motor_ref`, `wheel_hub`, and `wheel_tyre` at the same `(dx, dz)` and moving the supporting structure downward instead:
  - `enclosed_lower_hull`: `[0, 0, -22]`
  - `n20_motor_bracket` (4×): `[±8, ±14, -13]`
  - `n20_motor_ref` (4×): `[±8, ±14, 0]`
  - `wheel_hub` (4×): `[±8, ±46, 0]`
  - `wheel_tyre` (4×): `[±8, ±78, 0]`
- Removed the lateral `±6 mm` `Y` offset on the two ultrasonic refs so both translate `[-36, 0, -10]`, collinear with `front_bumper` (`[-58, 0, -10]`) along `−X`.
- Mirrored the exact same explode vectors in `showcase/build_assets.py` and regenerated `showcase/data/vehicles.json`.

## Rules for Future Exploded Views

1. **Preserve every mating axis in 2 of 3 coordinates:**
   - Any group of coaxial parts (motor shaft → coupling/hub → wheel; fastener → washer → boss; sensor → pocket/window) must share **identical offsets perpendicular to the disassembly axis**.
   - Only vary the coordinate along the axis of insertion/removal (e.g. `Y` for left/right wheels, `X` for front/rear bumper sensors, `Z` for vertical hatches and covers).
2. **Move brackets/housings away, not shafts out of line:**
   - When a motor needs vertical clearance from an open-top saddle, translate the **bracket and hull downward** (`-dz`) rather than lifting the motor away from its wheel axis.
3. **Keep SolidCraft and HTML showcase vectors in a single sync pass:**
   - Whenever `explode_moves` changes in `solidcraft_cad/d1_assembly_validate.py`, apply the identical vectors in `showcase/build_assets.py`, re-render `07_exploded_enclosure_panels.png`, and regenerate `showcase/data/vehicles.json`.
4. **Verify numerically before rendering:**
   - Run an assertion checking that each coaxial chain has equal perpendicular offsets and matching centers at `t = 1.0`:
     ```python
     # Example check for Y-axis drivetrain (X, Z must match)
     assert abs((motor_x + mx) - (hub_x + hx)) < 0.05
     assert abs((motor_x + mx) - (wheel_x + wx)) < 0.05
     assert abs((motor_z + mz) - (hub_z + hz)) < 0.05
     assert abs((motor_z + mz) - (wheel_z + wz)) < 0.05
     ```
   - Inspect the final exploded render visually from an isometric angle to verify every mating line reads clearly.
