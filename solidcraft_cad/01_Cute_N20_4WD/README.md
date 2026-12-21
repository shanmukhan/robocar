# Semi-Open Modular 4WD N20 Robotic Rover — Native SolidCraft CAD Project (`01_Cute_N20_4WD`)

Complete, editable, manufacturable **SolidCraft 0.64.0** mechanical redesign of Car 1 (`*.scprt` parametric parts, `*.scasm` kinematically constrained assembly, native ISO A2/A3 2D engineering drawings, STEP/STL exports, and 10 hardware-GPU technical views).

- **Updated In-Place:** Both `cute_rover_assembly.scasm` and `modular_n20_rover_assembly.scasm` in this folder contain the complete 43-body redesigned Semi-Open Modular 4WD N20 Rover linked to all 22 `parts/*.scprt` models.
- **Preserved Original v1 Baseline:** The original v1 Cute N20 SolidCraft project is archived intact in `baseline_v1_original/` (and original lower chassis dimensions `150.0 × 105.0 × 4.0 mm` and wheelbase `104.0 mm` are preserved exact in the redesign).

---

## Opening in SolidCraft on macOS

```bash
open -a SolidCraft /Users/shanmukhan/Developer/repo/robocar/solidcraft_cad/01_Cute_N20_4WD/cute_rover_assembly.scasm
```
*(If an older tab of `cute_rover_assembly.scasm` was already open in `SolidCraft.app`, close that tab with `Cmd + W` without saving and re-open `cute_rover_assembly.scasm` so SolidCraft loads the updated files from disk.)*

---

## V1 → V2 Redesigned Part Mapping (`parts/*.scprt`)

| V1 Baseline Part (`baseline_v1_original/parts/`) | Redesigned Modular Part (`parts/`) | Key Redesign Upgrade |
|---|---|---|
| `base_plate.scprt` | `lower_chassis.scprt` | Preserved `150×105×4 mm` + integral battery drawer guide rails & flush underside M3 recesses |
| `n20_motor_mount.scprt` | `n20_motor_bracket.scprt` | Configurable `N20_GBOX_L/W/H` & `N20_CAN_L`, front gearbox datum stop, gussets, solder-tab hood |
| `n20_motor_envelope.scprt` | `n20_motor_ref.scprt` | 12V N20 motor reference solid with true `3.0 mm` D-shaft (`1.00 mm` flat) |
| `wheel_hub_adapter.scprt` | `wheel_hub.scprt` | Analytical `Ø3.24 / 1.14 mm flat` D-bore + `0°` radial M3 grub-screw nut lock |
| `wheel.scprt` | `wheel_tyre.scprt` | `Ø50 × 16 mm` 12-lug all-terrain wheel (`12.0 mm` flush ground clearance) + 6 mud ports |
| `battery_tray.scprt` | `battery_tray.scprt` + `battery_pack_ref.scprt` | Rear slide-out drawer (`76 × 36 mm` cavity, captive Velcro grooves, rear M3 latch) + 3S placeholder |
| `usb_c_charger_mount.scprt` | `bms_mount_plate.scprt` | Dedicated ventilated 3S BMS carrier (`50 × 18 mm` configurable pocket) isolated in lower-right bay |
| `standoff.scprt` | `deck_standoff.scprt` | `36 mm` structural pillars relocated to wide `65 × 87 mm` stance `(±32.5, ±43.5)` |
| `top_deck.scprt` | `electronics_deck.scprt` | `120 × 98 × 3.5 mm` deck with isolated logic/power wire slots, dual driver vents & rear KCD11 switch panel |
| `esp32_tray.scprt` | `esp32_c3_mount.scprt` | Removable ESP32-C3 Mini cradle (rear USB-C cutout, pin troughs, coaxial 2.4 GHz RF keep-out) |
| *(new)* | `upper_standoff.scprt` + `upper_cover.scprt` | `22 mm` semi-open protective electronics cover with cooling louvers & C3 `BOOT/RESET` access port |
| `camera_mount.scprt` | `camera_tilt_base.scprt` + `camera_tilt_cradle.scprt` | Vibration-isolated 2-piece clevis-hinged tilt camera (`−25°..+35°`, Pi Cam v2/v3 & ESP32-S3-CAM) |
| `tof_sensor_bar.scprt` | `ultrasonic_bracket.scprt` | `26.0 mm`-pitch (`2 × Ø16.6 mm`) ultrasonic bracket (front installed + optional rear pre-drilled) |
| *(new)* | `lidar_riser.scprt` + `lidar_expansion_plate.scprt` | Removable `86 × 86 mm` universal 360° LiDAR top platform (`Ø18 mm` cable bore + `Ø30–76 mm` slots) |
| `front_bumper.scprt` | `front_bumper.scprt` + `rear_bumper.scprt` + `side_rail_guard.scprt` | Crush-cell front bumper (acoustic saddle), rear bumper (flush battery sill) & left/right rock-sliders |
| `fit_coupon.scprt` | `fit_calibration_coupon.scprt` | M3 clearance (`Ø3.2–3.4`), M3 brass heat-set insert (`Ø4.0–4.4`) & N20 `3 mm` D-shaft fit gauge |
