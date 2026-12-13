"""Check standalone references, and render coupons when the tools are available."""

import os
import re
import shutil
import struct
import subprocess
import tempfile
import unittest
from collections import Counter, defaultdict
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1] / "plugins/3d-printing/skills/design-for-fdm"
REFS = SKILL / "references"
OPENSCAD = shutil.which("openscad")
BOSL2 = any(
    (Path(root) / "BOSL2/joiners.scad").is_file()
    for root in os.environ.get("OPENSCADPATH", "").split(os.pathsep) if root
)


class FdmExampleTests(unittest.TestCase):
    def test_standalone_references_are_reachable(self):
        pending = [SKILL / "SKILL.md"]
        seen = set()
        while pending:
            path = pending.pop()
            if path in seen:
                continue
            self.assertTrue(path.is_file(), path)
            seen.add(path)
            if path.suffix == ".md":
                for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                    if not link.startswith("https://"):
                        target = (path.parent / link.split("#")[0]).resolve()
                        self.assertIn(REFS, target.parents)
                        pending.append(target)
        self.assertEqual(seen - {SKILL / "SKILL.md"}, set(REFS.glob("*.md")) | set(REFS.glob("*.scad")))

    def check_coupon(self, filename, expected_parts, *options):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "coupon.stl"
            result = subprocess.run(
                [OPENSCAD, "--hardwarnings", "--export-format", "binstl", *options,
                 "-o", str(output), str(REFS / filename)],
                capture_output=True, text=True, timeout=90,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            mesh = output.read_bytes()

        # A successful render can still leave collapsed facets in float32 STL.
        count, = struct.unpack_from("<I", mesh, 80)
        self.assertEqual(len(mesh), 84 + count * 50)
        edges = Counter()
        neighbors = defaultdict(set)
        for face in struct.iter_unpack("<12x9f2x", mesh[84:]):
            a, b, c = face[:3], face[3:6], face[6:]
            self.assertEqual(len({a, b, c}), 3)
            for start, end in ((a, b), (b, c), (c, a)):
                edges[start, end] += 1
                neighbors[start].add(end)
        for (a, b), uses in edges.items():
            self.assertEqual((uses, edges[b, a]), (1, 1), (a, b))

        parts = 0
        while neighbors:
            pending = {next(iter(neighbors))}
            lowest = float("inf")
            while pending:
                vertex = pending.pop()
                lowest = min(lowest, vertex[2])
                pending.update(neighbors.pop(vertex).intersection(neighbors))
            self.assertAlmostEqual(lowest, 0, places=5)
            parts += 1
        self.assertEqual(parts, expected_parts)

    @unittest.skipUnless(OPENSCAD, "OpenSCAD required")
    def test_stock_and_mcad_examples(self):
        self.check_coupon("clearance.scad", 2)
        for size in (3, 4):
            with self.subTest(size=size):
                self.check_coupon("mcad-fasteners.scad", 2, "-D", f"size={size}")
                self.check_coupon("insert-boss.scad", 1, "-D", f"size={size}")

    @unittest.skipUnless(OPENSCAD and BOSL2, "Set OPENSCADPATH to the parent of BOSL2")
    def test_bosl2_examples(self):
        self.check_coupon("bosl2-box.scad", 2)
        self.check_coupon("bosl2-slide.scad", 2)
        self.check_coupon("bosl2-snap.scad", 3)
