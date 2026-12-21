#!/usr/bin/env python3
"""
Common macOS/Linux SolidCraft 0.64.0 helper layer for Car 3:
Semi-Open Modular 4WD N20 Robotic Rover (`03_SemiOpen_Modular_N20_Rover`).
Preserves `sc_builder.py` and existing Car 1 / Car 2 projects untouched.
"""
import math
import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SC_CAD_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SC_CAD_DIR))

import sc_builder as scb  # noqa: E402

# Auto-resolve SolidCraft CLI on macOS or Linux without modifying sc_builder.py on disk
MAC_CLI = Path("/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli")
ENV_CLI = Path(os.environ["SOLIDCRAFT_CLI"]) if "SOLIDCRAFT_CLI" in os.environ else None

if ENV_CLI and ENV_CLI.exists():
    scb.SOLIDCRAFT_CLI = ENV_CLI
elif MAC_CLI.exists():
    scb.SOLIDCRAFT_CLI = MAC_CLI

OUT_ROOT = SC_CAD_DIR / "01_Cute_N20_4WD"
MIRROR_OUT_ROOT = SC_CAD_DIR / "03_SemiOpen_Modular_N20_Rover"

PartScript = scb.PartScript
SolidCraftMCPSession = scb.SolidCraftMCPSession
rot_x_matrix = scb.rot_x_matrix
rot_z_matrix = scb.rot_z_matrix
snapshot_cli = scb.snapshot_cli


def mat_mul4(a: list, b: list) -> list:
    """Multiply two row-major 4x4 homogeneous transform matrices."""
    out = [0.0] * 16
    for r in range(4):
        for c in range(4):
            out[r * 4 + c] = round(sum(a[r * 4 + k] * b[k * 4 + c] for k in range(4)), 12)
    return out


def rot_y_matrix(deg: float, tx: float, ty: float, tz: float) -> list:
    r = math.radians(deg)
    c, s = round(math.cos(r), 12), round(math.sin(r), 12)
    return [
        c, 0, s, tx,
        0, 1, 0, ty,
        -s, 0, c, tz,
        0, 0, 0, 1,
    ]


def wheel_world_matrix(sx: int, sy: int, wheelbase: float = 104.0, wheel_inboard_y: float = 55.5,
                       shaft_z: float = 13.0) -> list:
    """
    Pure SO(3) rigid placement for wheel_hub and wheel_tyre (whose local +Z is outboard axle
    and local +X is the D-flat / radial grub-screw direction):
    - Right side (sy = +1): Rx(-90 deg) -> local +Z -> +Y, local +X -> +X (matches motor Rz(0)).
    - Left side  (sy = -1): Rz(180 deg) * Rx(-90 deg) -> local +Z -> -Y, local +X -> -X (matches motor Rz(180)).
    """
    tx = sx * (wheelbase / 2.0)
    ty = sy * wheel_inboard_y
    if sy == 1:
        return rot_x_matrix(-90.0, tx, ty, shaft_z)
    base_rx = rot_x_matrix(-90.0, 0.0, 0.0, 0.0)
    rz_180 = rot_z_matrix(180.0, tx, ty, shaft_z)
    return mat_mul4(rz_180, base_rx)
