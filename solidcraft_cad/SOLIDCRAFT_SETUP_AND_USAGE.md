# SolidCraft Setup, Dock Shortcut & Usage Reference

Quick reference for launching, pinning, and opening the native parametric SolidCraft `0.64.0` CAD models on Ubuntu (GNOME / Wayland).

---

## 1. Installed Paths & Permissions

| Item | Path | Permissions / Owner |
|---|---|---|
| SolidCraft AppImage | `/opt/solidcraft/solidcraft.AppImage` | `755` (`-rwxr-xr-x`), `root:root` |
| Desktop Launcher | `~/.local/share/applications/io.tangencylabs.solidcraft.desktop` | `644` (`-rw-r--r--`) |
| Application Icon (256×256) | `~/.local/share/icons/hicolor/256x256/apps/io.tangencylabs.solidcraft.png` | `644` (`-rw-r--r--`) |

*(Note: This AppImage is static-pie linked and does not require `libfuse2`.)*

### Reinstall / Move from Downloads (if updating later)
```bash
sudo install -d -m 755 -o root -g root /opt/solidcraft && \
sudo mv ~/Downloads/solidcraft-0.64.0-linux-x86_64.AppImage /opt/solidcraft/solidcraft.AppImage && \
sudo chown root:root /opt/solidcraft/solidcraft.AppImage && \
sudo chmod 755 /opt/solidcraft/solidcraft.AppImage
```

### Optional CLI Symlink (`solidcraft` from any terminal)
```bash
sudo ln -sf /opt/solidcraft/solidcraft.AppImage /usr/local/bin/solidcraft
```

---

## 2. Desktop Entry & GNOME Dock Shortcut

File: `~/.local/share/applications/io.tangencylabs.solidcraft.desktop`

```ini
[Desktop Entry]
Type=Application
Name=SolidCraft
GenericName=3D CAD
Comment=Parametric 3D CAD
Exec=/opt/solidcraft/solidcraft.AppImage %f
Icon=/home/kesava/.local/share/icons/hicolor/256x256/apps/io.tangencylabs.solidcraft.png
Terminal=false
StartupNotify=true
StartupWMClass=io.tangencylabs.solidcraft
Categories=Graphics;3DGraphics;Engineering;
Keywords=cad;3d;parametric;sketch;step;stl;modelling;modeling;
MimeType=application/x-solidcraft;application/x-solidcraft-part;application/x-solidcraft-assembly;application/x-solidcraft-drawing;application/x-solidcraft-drawing-template;model/step;model/iges;model/stl;model/3mf;
X-Flatpak-RenamedFrom=ai.storyteller.solidcraft.desktop;
X-AppImage-Version=0.64.0
```

### Refresh Desktop Database & Pin to GNOME Dock
```bash
update-desktop-database ~/.local/share/applications
gtk-update-icon-cache -f -t ~/.local/share/icons/hicolor

# Check pinned apps
gsettings get org.gnome.shell favorite-apps
```

On **Ubuntu GNOME (Wayland)**, if a newly pinned icon doesn't appear on the dock immediately:
1. Press **Super**, type **SolidCraft**, and right-click → **Pin to Dash** (or launch it once), or
2. Log out and back in so GNOME Shell rescans `~/.local/share/applications/`.

---

## 3. Opening the Robotics Car Models in SolidCraft

### From Terminal

**Car 1 — Cute N20 4WD Rover** (`164.0 × 137.0 × 74.0 mm`):
```bash
/opt/solidcraft/solidcraft.AppImage \
  /home/kesava/Repo/robocar/solidcraft_cad/01_Cute_N20_4WD/cute_rover_assembly.scasm
```

**Car 2 — Rugged 37D 4WD Rover** (`360.0 × 322.0 × 190.0 mm`):
```bash
/opt/solidcraft/solidcraft.AppImage \
  /home/kesava/Repo/robocar/solidcraft_cad/02_Rugged_37D_Future_Proof/rugged_rover_assembly.scasm
```

### From Inside SolidCraft
1. Launch **SolidCraft**.
2. Go to **File → Open** and choose either:
   - `solidcraft_cad/01_Cute_N20_4WD/cute_rover_assembly.scasm` (or any part in `parts/*.scprt`)
   - `solidcraft_cad/02_Rugged_37D_Future_Proof/rugged_rover_assembly.scasm` (or any part in `parts/*.scprt`)

---

## 4. Quick Things to Inspect Once Open

- **Exploded View:** Go to **Exploded Views → Exploded Assembly** to toggle the coaxial drivetrain separation.
- **Edit Parametric Dimensions:** Open any individual `parts/*.scprt` file and go to **Modify → Change Parameters** (`CHASSIS_L`, `CHASSIS_W`, `WHEEL_D`, `RAIL_L`, `PCD_R`, etc.).
- **Check Kinematics / Joints:** Inspect the `revolute` axle joints (`Axle_FL..RR` on Car 1, `Axle37D_FL..RR` on Car 2) and differential-side `motion_link` couplings in the Joints browser.

---

## 5. Rebuilding / Re-validating from Python Scripts

To regenerate all `.scprt` parts, `.scasm` assemblies, STEP/STL exports, GPU renders, and validation JSON reports via SolidCraft's headless MCP server:

```bash
/tmp/robocar-venv/bin/python /home/kesava/Repo/robocar/solidcraft_cad/build_car1_cute.py
/tmp/robocar-venv/bin/python /home/kesava/Repo/robocar/solidcraft_cad/build_car2_rugged.py
```

### Related Documentation
- [README.md](file:///home/kesava/Repo/robocar/solidcraft_cad/README.md)
- [DIMENSIONAL_REFERENCE_SHEET.md](file:///home/kesava/Repo/robocar/solidcraft_cad/DIMENSIONAL_REFERENCE_SHEET.md)
- [SOLIDCRAFT_ENGINEERING_REPORT.md](file:///home/kesava/Repo/robocar/solidcraft_cad/SOLIDCRAFT_ENGINEERING_REPORT.md)
