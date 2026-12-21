#!/usr/bin/env python3
"""
Reusable SolidCraft 0.64.0 Native Parametric CAD & MCP Client Framework.
Drives SolidCraft's built-in Streamable HTTP MCP server (`solidcraft-cli mcp --headless --http`)
to construct constrained 2D sketches (dof=0), parametric feature trees, assemblies with joints,
exploded views, B-Rep interference/kinematic validations, STEP/STL exports, and GPU renders.
"""
import json
import math
import os
import shutil
import subprocess
import time
import urllib.request
from pathlib import Path


def _resolve_solidcraft_cli() -> Path:
    candidates = []
    if os.environ.get("SOLIDCRAFT_CLI"):
        candidates.append(Path(os.environ["SOLIDCRAFT_CLI"]))
    which_cli = shutil.which("solidcraft-cli")
    if which_cli:
        candidates.append(Path(which_cli))
    candidates.extend([
        Path("/Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli"),
        Path.home() / "Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli",
        Path("/opt/solidcraft/solidcraft-cli"),
        Path("/tmp/solidcraft-app/squashfs-root/usr/bin/solidcraft-cli"),
    ])
    for c in candidates:
        if c.exists():
            return c
    return candidates[0]


SOLIDCRAFT_CLI = _resolve_solidcraft_cli()


class PartScript:
    """Builds a clean, deterministic SolidCraft command list with dof=0 constrained sketches."""

    def __init__(self, name: str):
        self.name = name
        self.commands = []
        # Sentinel 0 mm anchor parameter so every coordinate expression can reference a parameter
        # and automatically lock to the sketch coordinate system at dof = 0.
        self.param("ZERO", "0 mm", "Origin datum anchor")

    def cmd(self, command: str, **params):
        clean = {k: v for k, v in params.items() if v is not None}
        self.commands.append({"command": command, "params": clean})
        return self

    def param(self, name: str, expression: str, comment: str = "", favorite: bool = False, unit: str = None):
        p = {"name": name, "expression": expression}
        if comment:
            p["comment"] = comment
        if unit is not None:
            p["unit"] = unit
        self.commands.append({"command": "parameters.add", "params": p})
        if favorite:
            self.commands.append({"command": "parameters.favorite", "params": {"name": name, "favorite": True}})
        return self

    def expr(self, v) -> str:
        """Turn numbers or strings into parameter-anchored expressions so SolidCraft locks dof=0."""
        if isinstance(v, (int, float)):
            return f"ZERO + ({v} mm)"
        s = str(v).strip()
        return f"ZERO + ({s})" if not any(c.isalpha() for c in s.replace("mm", "").replace("deg", "")) else s

    def material(self, name: str, density_g_cm3: float, color: str, metallic: float = 0.08, roughness: float = 0.36):
        self.cmd(
            "material.create",
            name=name,
            density_g_cm3=density_g_cm3,
            color=color,
            pbr={"metallic": metallic, "roughness": roughness, "dielectric_ior": 1.5},
        )
        return self

    def assign_material(self, body: str, material: str):
        self.cmd("material.assign", bodies=[body], material=material)
        return self

    def appearance(self, body: str, color: str, metallic: float = 0.1, roughness: float = 0.35):
        self.cmd(
            "appearance.assign",
            bodies=[body],
            color=color,
            pbr={"metallic": metallic, "roughness": roughness, "dielectric_ior": 1.5},
        )
        return self

    def sketch(self, name: str, plane="XY", offset=None):
        p = {"name": name, "plane": plane}
        if offset is not None:
            p["offset"] = str(offset)
        self.cmd("sketch.create", **p)
        return self

    def rounded_rect(self, x0, y0, x1, y1, r):
        self.cmd(
            "sketch.rectangle.rounded",
            p0=[self.expr(x0), self.expr(y0)],
            p1=[self.expr(x1), self.expr(y1)],
            radius=self.expr(r),
        )
        return self

    def rect(self, x0, y0, x1, y1):
        self.cmd(
            "sketch.rectangle.two_point",
            p0=[self.expr(x0), self.expr(y0)],
            p1=[self.expr(x1), self.expr(y1)],
        )
        return self

    def center_rect(self, cx, cy, w, h):
        self.rect(f"({cx}) - ({w})/2", f"({cy}) - ({h})/2", f"({cx}) + ({w})/2", f"({cy}) + ({h})/2")
        return self

    def circle(self, cx, cy, d):
        self.cmd(
            "sketch.circle.center",
            center=[self.expr(cx), self.expr(cy)],
            diameter=self.expr(d),
        )
        return self

    def hex_af(self, cx, cy, af, flat_horizontal: bool = True, first_line_id: str = "l1"):
        """Circumscribed regular hexagon with across-flats = af and locked orientation (dof=0)."""
        self.cmd(
            "sketch.polygon.circumscribed",
            center=[self.expr(cx), self.expr(cy)],
            diameter=self.expr(af),
            sides=6,
            angle=30 if flat_horizontal else 0,
        )
        if flat_horizontal:
            self.cmd("sketch.constraint.horizontal", line=first_line_id)
        else:
            self.cmd("sketch.constraint.vertical", line=first_line_id)
        return self

    def closed_poly(self, pts):
        self.cmd(
            "sketch.line",
            points=[[self.expr(x), self.expr(y)] for x, y in pts],
            closed=True,
        )
        return self

    def end_sketch(self):
        self.cmd("sketch.solve")
        self.cmd("sketch.finish")
        return self

    def extrude(self, name: str, distance, operation: str = "new", direction: str = "positive",
                body_name: str = None, targets=None):
        self.cmd(
            "solid.extrude",
            name=name,
            distance=str(distance),
            operation=operation,
            direction=direction,
            body_name=body_name,
            targets=targets,
        )
        return self

    def fillet(self, name: str, body: str, edges: list, radius):
        self.cmd("solid.fillet", name=name, body=body, edges=edges, radius=radius)
        return self

    def chamfer(self, name: str, body: str, edges: list, distance):
        self.cmd("solid.chamfer", name=name, body=body, edges=edges, distance=distance)
        return self

    def circular_pattern(self, name: str, features: list, count, axis="Z", angle="360 deg"):
        self.cmd("solid.pattern.circular", name=name, features=features, axis=axis, count=count, angle=angle)
        return self

    def print_face(self, body: str, point: list):
        self.cmd("body.print_face", body=body, point=point)
        return self

    def metadata(self, part_number: str, description: str):
        self.cmd("document.metadata.set", values={"part_number": part_number, "description": description})
        return self

    def to_dict(self):
        return {"commands": self.commands}


class SolidCraftMCPSession:
    """Context manager driving SolidCraft 0.64.0's native Streamable HTTP MCP server."""

    def __init__(self):
        self.proc = None
        self.url = None
        self.token = None
        self.sid = None
        self.req_id = 0

    def __enter__(self):
        info_file = Path(f"/tmp/sc-mcp-{int(time.time()*1000)}.json")
        info_file.unlink(missing_ok=True)
        self.proc = subprocess.Popen(
            [
                str(SOLIDCRAFT_CLI), "mcp", "--headless",
                "--http", "127.0.0.1:0",
                "--http-info-file", str(info_file),
                "--allow-any-path", "--structured",
            ],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        for _ in range(80):
            if info_file.exists() and info_file.stat().st_size > 0:
                break
            time.sleep(0.05)
        info = json.loads(info_file.read_text())
        info_file.unlink(missing_ok=True)
        self.url = info["url"]
        self.token = info["token"]

        _, self.sid = self._rpc("initialize", {
            "protocolVersion": "2025-03-26",
            "capabilities": {},
            "clientInfo": {"name": "robocar-solidcraft-builder", "version": "1.0"},
        })
        self._rpc("notifications/initialized", notify=True)
        return self

    def __exit__(self, exc_type, exc, tb):
        if self.proc:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=5)
            except Exception:
                self.proc.kill()

    def _rpc(self, method: str, params: dict = None, notify: bool = False):
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "Authorization": f"Bearer {self.token}",
        }
        if self.sid:
            headers["Mcp-Session-Id"] = self.sid
        body = {"jsonrpc": "2.0", "method": method}
        if not notify:
            self.req_id += 1
            body["id"] = self.req_id
        if params is not None:
            body["params"] = params
        req = urllib.request.Request(self.url, data=json.dumps(body).encode(), headers=headers, method="POST")
        with urllib.request.urlopen(req, timeout=120) as resp:
            new_sid = resp.headers.get("Mcp-Session-Id") or self.sid
            raw = resp.read().decode()
            if notify or not raw.strip():
                return None, new_sid
            payload = json.loads(raw)
            if "error" in payload:
                raise RuntimeError(f"MCP RPC error on {method}: {payload['error']}")
            return payload.get("result"), new_sid

    def call_tool(self, name: str, arguments: dict = None):
        res, _ = self._rpc("tools/call", {"name": name, "arguments": arguments or {}})
        if res.get("isError"):
            txt = "\n".join(c.get("text", "") for c in res.get("content", []))
            raise RuntimeError(f"SolidCraft MCP tool `{name}` failed:\n{txt}")
        if "structuredContent" in res and "result" in res["structuredContent"]:
            return res["structuredContent"]["result"]
        txt = "\n".join(c.get("text", "") for c in res.get("content", []))
        try:
            return json.loads(txt)
        except Exception:
            return txt

    def execute(self, command: str, **params):
        return self.call_tool("call_command", {"id": command, "params": params})

    def build_and_verify_part(
        self,
        part: PartScript,
        out_root: Path,
        expected_bbox: tuple,
        printable: bool = True,
        bbox_tol: float = 0.06,
    ) -> dict:
        """
        Builds a part through SolidCraft MCP, verifies dof=0 on every sketch, 0 timeline errors,
        closed B-Rep solid, expected bounding box, print-face assignment, and exports .scprt, .step, .stl.
        """
        scripts_dir = out_root / "scripts"
        parts_dir = out_root / "parts"
        step_dir = out_root / "exports" / "step"
        stl_dir = out_root / "exports" / "stl"
        for d in (scripts_dir, parts_dir, step_dir, stl_dir):
            d.mkdir(parents=True, exist_ok=True)

        script_path = scripts_dir / f"{part.name}.json"
        script_path.write_text(json.dumps(part.to_dict(), indent=2) + "\n")

        self.execute("file.new", name=part.name)
        self.call_tool("batch", {"commands": part.commands, "verbose": False, "report": True})

        insp = self.execute("document.inspect", measure=True, sketch_counts=True)

        # 1. Check timeline errors
        tl_errors = [f for f in insp.get("timeline", []) if f.get("error")]
        if tl_errors:
            raise RuntimeError(f"[{part.name}] Timeline errors: {tl_errors}")

        # 2. Check every sketch has dof == 0
        bad_sketches = [
            {"name": s["name"], "dof": s["dof"], "status": s["status"]}
            for s in insp.get("sketches", [])
            if s.get("dof") != 0 or s.get("status") != "solved"
        ]
        if bad_sketches:
            raise RuntimeError(f"[{part.name}] Under-constrained sketches (dof != 0): {bad_sketches}")

        # 3. Check closed solid & exact bounding box
        bodies = insp.get("bodies", [])
        if len(bodies) != 1 or not bodies[0].get("closed"):
            raise RuntimeError(f"[{part.name}] Expected 1 closed B-Rep solid, got: {bodies}")
        b = bodies[0]
        bmin, bmax = b["bbox"]["min"], b["bbox"]["max"]
        emin, emax = expected_bbox
        err = max(
            max(abs(a - e) for a, e in zip(bmin, emin)),
            max(abs(a - e) for a, e in zip(bmax, emax)),
        )
        if err > bbox_tol:
            raise RuntimeError(
                f"[{part.name}] BBox mismatch! Measured {bmin}..{bmax}, expected {emin}..{emax} (err={err:.4f} mm)"
            )

        # 4. Save native SolidCraft part (.scprt) and STEP (.step)
        scprt_path = parts_dir / f"{part.name}.scprt"
        step_path = step_dir / f"{part.name}.step"
        self.execute("file.save", path=str(scprt_path))
        self.execute("file.export", path=str(step_path))

        # 5. Verify print face & export bed-oriented STL
        stl_path = None
        pf_status = None
        if printable:
            pf = self.execute("body.print_faces")
            pf_status = pf
            if not pf.get("all_set"):
                raise RuntimeError(f"[{part.name}] Print face not set: {pf}")
            stl_path = stl_dir / f"{part.name}.stl"
            self.execute("file.export", path=str(stl_path), lay_on_print_faces=True)

        return {
            "part": part.name,
            "scprt": str(scprt_path.relative_to(out_root)),
            "step": str(step_path.relative_to(out_root)),
            "stl": str(stl_path.relative_to(out_root)) if stl_path else None,
            "sketch_count": len(insp.get("sketches", [])),
            "all_sketches_dof_zero": True,
            "feature_count": len(insp.get("timeline", [])),
            "parameter_count": sum(1 for p in insp.get("params", []) if not p.get("model") and p["name"] != "ZERO"),
            "bbox_min_mm": [round(x, 4) for x in bmin],
            "bbox_max_mm": [round(x, 4) for x in bmax],
            "extents_mm": [round(bmax[i] - bmin[i], 4) for i in range(3)],
            "volume_mm3": round(b["volume_mm3"], 3),
            "area_mm2": round(b["area_mm2"], 3),
            "faces": b["faces"],
            "edges": b["edges"],
            "closed": b["closed"],
            "print_face": pf_status["bodies"][0]["face"] if pf_status else None,
        }


def rot_x_matrix(deg: float, tx: float, ty: float, tz: float) -> list:
    r = math.radians(deg)
    c, s = round(math.cos(r), 12), round(math.sin(r), 12)
    return [
        1, 0, 0, tx,
        0, c, -s, ty,
        0, s, c, tz,
        0, 0, 0, 1,
    ]


def rot_z_matrix(deg: float, tx: float, ty: float, tz: float) -> list:
    r = math.radians(deg)
    c, s = round(math.cos(r), 12), round(math.sin(r), 12)
    return [
        c, -s, 0, tx,
        s, c, 0, ty,
        0, 0, 1, tz,
        0, 0, 0, 1,
    ]


def snapshot_cli(design_path: Path, out_png: Path, view: str = "iso", script_path: Path = None,
                 width: int = 1400, height: int = 1000, extra_args: list = None):
    out_png.parent.mkdir(parents=True, exist_ok=True)
    cmd = [str(SOLIDCRAFT_CLI), "snapshot"]
    if script_path:
        cmd.extend([str(script_path), "--in", str(design_path)])
    else:
        cmd.extend(["--in", str(design_path)])
    cmd.extend(["--out", str(out_png), "--width", str(width), "--height", str(height), "--quality", "fine"])
    if view is not None:
        cmd.extend(["--view", view])
    if extra_args:
        cmd.extend(extra_args)
    run = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60)
    if run.returncode != 0 or not out_png.exists():
        raise RuntimeError(f"Snapshot failed for {out_png.name}:\n{run.stdout}")
