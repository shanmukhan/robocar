#!/usr/bin/env python3
"""Export and validate all Rugged 37D 4WD printable parts, placed components, and assembly."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import itertools
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

os.environ.setdefault("MPLCONFIGDIR", "/tmp/rugged-cad-matplotlib")

import manifold3d as m
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
import numpy as np
from PIL import Image
import trimesh

# Reuse exact mesh metrics inspector from Car 1 audit tooling
REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "01_Cute_N20_4WD" / "audit" / "tooling"))
from mesh_metrics import inspect

PROJECT = Path(__file__).resolve().parents[2]
NO_ERROR = {"Error.NoError", "No error"}

COMPONENT_NAMES = [
    "side_rail_left", "side_rail_right",
    "cross_member_front", "cross_member_rear",
    "motor_mount_fl", "motor_mount_rl", "motor_mount_fr", "motor_mount_rr",
    "motor_37d_fl", "motor_37d_rl", "motor_37d_fr", "motor_37d_rr",
    "wheel_fl", "wheel_rl", "wheel_fr", "wheel_rr",
    "wheel_hub_fl", "wheel_hub_rl", "wheel_hub_fr", "wheel_hub_rr",
    "battery_tray",
    "deck_standoff_fl", "deck_standoff_fr", "deck_standoff_rl", "deck_standoff_rr",
    "electronics_tray",
    "pi5_mount", "esp32_mount",
    "camera_mount", "tof_bracket",
    "lidar_mast", "lidar_plate",
    "bumper_front", "bumper_rear",
    "side_panel_left", "side_panel_right",
]
EXPECTED_SOLIDS = {"deck_standoffs": 4}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_mesh(p: Path):
    raw = trimesh.load_mesh(p, process=False)
    v, inv = np.unique(raw.vertices, axis=0, return_inverse=True)
    return trimesh.Trimesh(vertices=v, faces=inv[raw.faces], process=False)


def to_solid(mesh):
    return m.Manifold(m.Mesh64(
        vert_properties=np.ascontiguousarray(mesh.vertices, dtype=np.float64),
        tri_verts=np.ascontiguousarray(mesh.faces, dtype=np.uint64),
    ))


def render_job(job, binary, stage, timeout):
    started = time.monotonic()
    staged_outputs = [stage / f'{job["id"]}_{p.name}' for p in job["outputs"]]
    staged_summary = stage / f'{job["id"]}.summary.json'
    cmd = [binary, "--backend=Manifold"]
    for p in staged_outputs:
        cmd.extend(["-o", str(p)])
    cmd.extend(["--summary=all", f"--summary-file={staged_summary}"])
    if any(p.suffix == ".png" for p in job["outputs"]):
        cam = "--camera=-540,-600,400,0,0,70" if job["id"] == "visual_assembly" else "--camera=-260,-300,220,0,0,20"
        cmd.extend([
            "--imgsize=1600,1200", cam,
            "--projection=o", "--viewall", "--autocenter", "--render=1",
            "--colorscheme=Tomorrow",
        ])
    cmd.append(str(job["source"]))
    try:
        run = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout)
        out, rc = run.stdout, run.returncode
    except Exception as e:
        out, rc = f"ERROR: {e}\n", -1
    staged_log = stage / f'{job["id"]}.log'
    staged_log.write_text(out)
    diagnostics = re.findall(r"(?im)^.*(?:\bERROR:|\bWARNING:|Can't open file|not found|not a valid 2-manifold).*$", out)
    missing = [str(final) for staged, final in zip(staged_outputs, job["outputs"]) if not staged.exists() or staged.stat().st_size == 0]
    try:
        summary = json.loads(staged_summary.read_text())
    except Exception:
        summary = None
    failed = bool(rc or diagnostics or missing or summary is None)
    result = {
        "id": job["id"], "role": job["role"],
        "source": str(job["source"]), "source_sha256": sha256(job["source"]),
        "returncode": rc, "elapsed_seconds": round(time.monotonic() - started, 3),
        "diagnostics": diagnostics, "missing_or_empty_outputs": missing,
        "summary_valid": summary is not None, "success": not failed,
        "artifacts": [{"path": str(final), "sha256": sha256(staged), "bytes": staged.stat().st_size}
                      for staged, final in zip(staged_outputs, job["outputs"]) if staged.exists()],
    }
    return job, result, list(zip(staged_outputs, job["outputs"])) + [(staged_log, job["log"]), (staged_summary, job["summary"])]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--openscad", required=True)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--part-previews", action="store_true")
    args = ap.parse_args()

    binary = str(Path(shutil.which(args.openscad)).resolve())
    audit = PROJECT / "audit"
    exports = PROJECT / "exports"
    logs = audit / "render_logs"
    components = audit / "components"
    for d in [exports, logs, components]:
        d.mkdir(parents=True, exist_ok=True)

    master = PROJECT / "rugged_rover_complete.scad"
    wrappers = sorted(p for p in (PROJECT / "parts").glob("*.scad") if p.stem != "assembly")
    ver = subprocess.run([binary, "--version"], text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30).stdout.strip()

    jobs = []
    for w in wrappers:
        outs = [exports / f"{w.stem}.stl", exports / f"{w.stem}.csg"]
        if args.part_previews:
            outs.append(exports / f"{w.stem}.png")
        jobs.append({"id": w.stem, "role": "printable_or_fabricable", "source": w, "outputs": outs,
                     "log": logs / f"{w.stem}.log", "summary": logs / f"{w.stem}.summary.json"})

    for i in range(len(COMPONENT_NAMES)):
        name = f"component_{i:02d}"
        w = components / f"{name}.scad"
        w.write_text(f"// Generated placed component, units mm.\n$fn = 96;\nuse <{master}>;\nassembly_component({i});\n")
        jobs.append({"id": name, "role": "placed_assembly_component", "source": w,
                     "outputs": [components / f"{name}.stl"],
                     "log": logs / f"{name}.log", "summary": logs / f"{name}.summary.json"})

    jobs.append({"id": "visual_assembly", "role": "visual_only_assembly", "source": master,
                 "outputs": [PROJECT / "rugged_rover_complete.stl", PROJECT / "rugged_rover_complete.csg",
                             PROJECT / "rugged_rover_assembled_preview.png"],
                 "log": logs / "visual_assembly.log", "summary": logs / "visual_assembly.summary.json"})

    with tempfile.TemporaryDirectory(prefix=".export_rugged_", dir=audit) as tmp:
        stage = Path(tmp)
        completed = []
        with ThreadPoolExecutor(max_workers=args.jobs) as ex:
            futs = [ex.submit(render_job, j, binary, stage, 300) for j in jobs]
            for f in as_completed(futs):
                job, res, copies = f.result()
                completed.append((job, res, copies))
                print(f'{job["id"]}: {"OK" if res["success"] else "FAILED"} ({res["elapsed_seconds"]}s)', flush=True)
        all_ok = all(r["success"] for _, r, _ in completed)
        for _, _, copies in completed:
            for src, dst in copies:
                if src.exists():
                    src.replace(dst)
        manifest = {
            "generated_at_utc": datetime.now(timezone.utc).isoformat(),
            "openscad_version": ver,
            "master_source_sha256": sha256(master),
            "source_sha256": {"rugged_rover_complete.scad": sha256(master)},
            "printable_parts": len(wrappers),
            "placed_components": len(COMPONENT_NAMES),
            "success": all_ok,
            "jobs": sorted([r for _, r, _ in completed], key=lambda r: r["id"]),
        }
        (audit / "export_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
        if not all_ok:
            print("EXPORT FAILED", file=sys.stderr)
            return 1

    # --- VALIDATION ---
    failures = []
    parts = []
    for p in sorted(exports.glob("*.stl")):
        r = inspect(p)
        r["path"] = str(p.relative_to(PROJECT))
        expected = EXPECTED_SOLIDS.get(p.stem, 1)
        ok = (r["watertight"] and r["winding_consistent"] and r["is_volume"]
              and r["all_edges_have_two_faces"] and r["zero_area_faces"] == 0
              and r["duplicate_faces_ignoring_winding"] == 0 and r["finite_vertex_coordinates"]
              and r["connected_closed_positive_solids"] == expected
              and abs(r["bounds_mm"][0][2]) < 1e-5
              and r["manifold3d_import_status"] in NO_ERROR)
        r["expected_solids"] = expected
        r["pass"] = bool(ok)
        if not ok:
            failures.append(f"Part topology/origin failed: {p.stem} (zmin={r['bounds_mm'][0][2]}, solids={r['connected_closed_positive_solids']}, status={r['manifold3d_import_status']})")
        parts.append(r)

    placed, solids, comp_reports = [], [], []
    for i, cname in enumerate(COMPONENT_NAMES):
        p = components / f"component_{i:02d}.stl"
        mesh = load_mesh(p)
        placed.append(mesh)
        solids.append(to_solid(mesh))
        rr = inspect(p)
        rr["path"] = str(p.relative_to(PROJECT))
        rr["name"] = cname
        if not rr["watertight"] or not rr["all_edges_have_two_faces"]:
            failures.append(f"Placed component invalid: {cname}")
        comp_reports.append(rr)

    # All-pairs Boolean interference check (630 pairs!)
    intersections = []
    pairs = 0
    excluded_aabb = 0
    for i, j in itertools.combinations(range(len(COMPONENT_NAMES)), 2):
        pairs += 1
        low = np.maximum(placed[i].bounds[0], placed[j].bounds[0])
        high = np.minimum(placed[i].bounds[1], placed[j].bounds[1])
        if np.any(high <= low + 1e-6):
            excluded_aabb += 1
            continue
        ov = solids[i] ^ solids[j]
        vol = abs(ov.volume())
        st = str(ov.status())
        item = {"a": COMPONENT_NAMES[i], "b": COMPONENT_NAMES[j], "volume_mm3": vol, "status": st,
                "pass": vol < 0.001 and st in NO_ERROR}
        intersections.append(item)
        if not item["pass"]:
            failures.append(f"Interference {COMPONENT_NAMES[i]} / {COMPONENT_NAMES[j]}: {vol:.6f} mm3 ({st})")

    # 360-deg wheel rotation check for all 4 wheels (12..15)
    wheel_centers = [[-115, -145, 26], [115, -145, 26], [-115, 145, 26], [115, 145, 26]]
    rotation_checks = []
    for idx, wi in enumerate(range(12, 16)):
        max_ov = 0.0
        tested = 0
        center = wheel_centers[idx]
        for angle in range(0, 360, 30):
            rot = trimesh.transformations.rotation_matrix(np.deg2rad(angle), [0, 1, 0], center)
            moving = placed[wi].copy()
            moving.apply_transform(rot)
            ms = to_solid(moving)
            for j in set(range(len(COMPONENT_NAMES))) - {wi, wi + 4}:
                if np.any(np.minimum(moving.bounds[1], placed[j].bounds[1]) <= np.maximum(moving.bounds[0], placed[j].bounds[0]) + 1e-6):
                    continue
                tested += 1
                ov = abs((ms ^ solids[j]).volume())
                max_ov = max(max_ov, ov)
        passed = max_ov < 0.001
        rotation_checks.append({"wheel": COMPONENT_NAMES[wi], "tested_overlaps": tested, "maximum_overlap_mm3": max_ov, "pass": passed})
        if not passed:
            failures.append(f"Wheel rotation interference: {COMPONENT_NAMES[wi]} ({max_ov:.6f} mm3)")

    # Vertical service lift checks: battery tray (20) after removing upper deck (25..31)
    service_checks = []
    for i in [20, 8, 9, 10, 11]:
        removed = {25, 26, 27, 28, 30, 31, i}
        if 8 <= i <= 11:
            removed.update({i - 4, i + 4, i + 8})  # remove matching motor_mount, wheel, hub
        max_ov = 0.0
        tested = 0
        for dz in [0.5, 2, 5, 15, 40, 80]:
            moving = placed[i].copy()
            moving.apply_translation([0, 0, dz])
            ms = to_solid(moving)
            for j in set(range(len(COMPONENT_NAMES))) - removed:
                if np.any(np.minimum(moving.bounds[1], placed[j].bounds[1]) <= np.maximum(moving.bounds[0], placed[j].bounds[0]) + 1e-6):
                    continue
                tested += 1
                max_ov = max(max_ov, abs((ms ^ solids[j]).volume()))
        passed = max_ov < 0.001
        service_checks.append({"part": COMPONENT_NAMES[i], "tested_overlaps": tested, "maximum_overlap_mm3": max_ov, "pass": passed})
        if not passed:
            failures.append(f"Service lift obstructed: {COMPONENT_NAMES[i]} ({max_ov:.6f} mm3)")

    rails_min_z = min(placed[0].bounds[0][2], placed[1].bounds[0][2])
    wheels_min_z = min(placed[i].bounds[0][2] for i in range(12, 16))
    envelope = np.vstack([x.bounds for x in placed])
    emin, emax = envelope.min(0), envelope.max(0)

    val_report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "master_source_sha256": sha256(master),
        "versions": {n: importlib.metadata.version(n) for n in ["trimesh", "manifold3d", "numpy"]},
        "printable_parts": parts,
        "placed_components": comp_reports,
        "assembly_pair_count": pairs,
        "pairs_excluded_by_nonoverlapping_aabbs": excluded_aabb,
        "boolean_intersections": intersections,
        "sampled_wheel_rotations": rotation_checks,
        "service_paths": service_checks,
        "nominal_dimensions_mm": {
            "overall_length": 360.0, "overall_width_tyres": 322.0, "overall_height": 190.0,
            "frame_rails": [330.0, 242.0, 24.0], "wheelbase": 230.0, "track_width": 290.0,
            "wheel_diameter": 100.0, "wheel_width": 32.0, "nominal_ground_clearance": 24.0,
            "shaft_z_above_frame": 26.0, "battery_cavity": [200.0, 80.0],
            "battery_vertical_clearance_to_deck": 56.0, "electronics_deck": [220.0, 180.0, 6.0],
            "electronics_deck_z": 84.0, "lidar_plate_top_z": 166.0,
        },
        "measured_assembly_bounds_mm": [emin.tolist(), emax.tolist()],
        "measured_assembly_extents_mm": (emax - emin).tolist(),
        "static_ground_clearance_mm": float(rails_min_z - wheels_min_z),
        "failures": failures,
        "pass": not failures,
    }
    (audit / "validation_results.json").write_text(json.dumps(val_report, indent=2) + "\n")

    # Render orthographic dimension sheet + part contact sheet
    if args.part_previews:
        fig, axes = plt.subplots(5, 4, figsize=(16, 20), layout="constrained")
        for ax in axes.flat:
            ax.axis("off")
        for ax, r in zip(axes.flat, parts):
            path = PROJECT / r["path"]
            ax.imshow(Image.open(path.with_suffix(".png")))
            ax.axis("off")
            ext = " × ".join(f"{v:.1f}" for v in r["extents_mm"])
            ax.set_title(f'{path.stem}\n{ext} mm; {r["expected_solids"]} solid(s)', fontsize=10)
        fig.suptitle("Rugged 37D 4WD CAD — validated printable/fabricable exports", fontsize=15)
        fig.savefig(audit / "parts_preview.png", dpi=140)
        plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(16, 8), layout="constrained")
    for ax, indices, title in zip(axes, [(0, 1), (0, 2)], ["Top: front is −X; axles along Y", "Side: nominal ground at Z=−24 mm"]):
        for i, mesh in enumerate(placed):
            col = ("#b8bec6" if i <= 3 else "#7c8691" if i <= 7 else "#c9cfd6" if i <= 11
                   else "#262a2e" if i <= 15 else "#d49b35" if i <= 19 else "#d96b27" if i == 20
                   else "#9aa3ad" if i <= 24 else "#38414a" if i == 25 else "#2f855a" if i == 26
                   else "#2b6cb0" if i == 27 else "#e07a22" if i <= 29 else "#4a5568" if i <= 31
                   else "#2d3748" if i <= 33 else "#475569")
            poly = PolyCollection(mesh.triangles[:, :, indices], facecolors=col, edgecolors="none", alpha=0.88)
            ax.add_collection(poly)
        ax.autoscale_view()
        ax.set_aspect("equal")
        ax.grid(alpha=0.2)
        ax.set_title(title)
        ax.set_xlabel("X (mm)")
        ax.set_ylabel("Y (mm)" if indices == (0, 1) else "Z (mm)")
        if indices == (0, 2):
            ax.axhline(-24, color="#2f855a", lw=1.4, ls="--")
            ax.annotate("Frame bottom Z=0\nGround clearance 24 mm", xy=(0, 0), xytext=(20, -45), arrowprops={"arrowstyle": "->"})
            ax.annotate("Electronics deck Z=84\nStandoffs 60 mm", xy=(40, 84), xytext=(95, 110), arrowprops={"arrowstyle": "->"})
            ax.annotate("LiDAR plate top Z=166\nOverall H=190 mm", xy=(0, 166), xytext=(75, 175), arrowprops={"arrowstyle": "->"})
        else:
            ax.annotate("FRONT −X", xy=(-180, 0), xytext=(-225, 35), arrowprops={"arrowstyle": "->"})
            ax.text(-215, -200, "Length 360 mm | Width 322 mm (Track 290 mm)\nWheelbase 230 mm | Wheels Ø100 × 32 mm", fontsize=10)
        ax.set_xlim(-230, 230)
        ax.set_ylim((-210, 200) if indices == (0, 1) else (-55, 200))
    fig.suptitle(f'Rugged 37D 4WD — Corrected Source Geometry (mm)\nStatic ground clearance {val_report["static_ground_clearance_mm"]:.3f} mm | Overall 360 × 322 × 190 mm', fontsize=14)
    fig.savefig(audit / "assembly_dimensions.png", dpi=160)
    plt.close(fig)

    for p in parts:
        print(f'{Path(p["path"]).name}: pass={p["pass"]} solids={p["connected_closed_positive_solids"]} extents={[round(x,2) for x in p["extents_mm"]]}')
    print(f'Rugged Assembly: {pairs} pairs; {len(intersections)} Boolean tests; {len(failures)} failures')
    for f in failures:
        print("FAIL:", f)
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
