# OpenSCAD fit examples

Run from this reference directory with a new output directory. These are
original MIT examples. The three `bosl2-` files require the external library.
See [designing with BOSL2](bosl2.md) to find modules for other parts.

```sh
out=$(mktemp -d)
openscad --hardwarnings -o "$out/gauge.stl" clearance.scad
openscad --hardwarnings -o "$out/m3.stl" mcad-fasteners.scad
openscad --hardwarnings -D 'size=4' -o "$out/insert-m4.stl" insert-boss.scad
```

For an existing BOSL2 checkout, set `OPENSCADPATH` to the directory **containing**
`BOSL2/` for the command. Otherwise, when fetching dependencies is allowed,
the following uses a temporary checkout of the tested revision.

```sh
git clone https://github.com/BelfrySCAD/BOSL2.git "$out/BOSL2"
git -C "$out/BOSL2" checkout --detach 8158a70535ac09fd6d84235a168610f941e10217
OPENSCADPATH="$out" openscad --hardwarnings -o "$out/box.stl" bosl2-box.scad
OPENSCADPATH="$out" openscad --hardwarnings -D 'gap=0.30' -o "$out/slide.stl" bosl2-slide.scad
OPENSCADPATH="$out" openscad --hardwarnings -D 'socket_gap=0.20' -o "$out/snap.stl" bosl2-snap.scad
```

Use F6 Render in the GUI if needed. Check diagnostics, reimport the STL in
mm and count solid components. Confirm every piece rests on Z=0, inspect a
section and check layer preview. Split disconnected shells into objects if
the slicer needs individual placement. These are geometry trials. Use the
[fit guide](fits.md) for production coupons.

| File | Expected geometry and use |
| --- | --- |
| [clearance.scad](clearance.scad) | Two solids. Try the 10 mm square plug in five windows, 10.40 through 10.80 left to right. Keep the plug's print axis aligned with the hole axis. Set `-D 'gaps=[0.25,0.30,0.35]'` to narrow the trial. |
| [mcad-fasteners.scad](mcad-fasteners.scad) | Two rounded pads. Put the 3 mm plate over the 10 mm block. Gauge the through-hole and prepare the pilot for the chosen cut tap. For horizontal holes, regenerate in the real orientation. |
| [insert-boss.scad](insert-boss.scad) | One blind boss. Both hardware examples default to M3. Use `-D 'size=4'` for M4. Check [supplier, bore and depth](hardware.md) before printing. |
| [bosl2-box.scad](bosl2-box.scad) | Two solids. Flip the lid onto the open tray. Check the locating ring, corner offsets and seating plane. |
| [bosl2-slide.scad](bosl2-slide.scad) | Two blocks. Flip the socket 180° about Y, align the open ends and slide along Y. Compare `gap` variants without expanding the male. Check the shoulders as well as the inclined faces. |
| [bosl2-snap.scad](bosl2-snap.scad) | Three solids. Insert the flat double clip into two opposed sockets with its 5 mm thickness along their narrow dimension. Change `socket_gap` independently of clip compression and snap. `rabbit_clip` needs separate depth allowance, here 5.40 minus 5.00 total. |

## Catch a bad export

A successful F6 render can still produce a faulty STL. In a trial with
OpenSCAD 2026.09.18, an earlier BOSL2 `snap_pin` model left degenerate
facets after reimport despite a clean render log. Exporting that trial
with `--backend=CGAL` produced three closed solids. The distributed snap
example uses a flat `rabbit_clip` instead. If this happens, check available
backends with `openscad --help`, retry with a different backend or revise
the joint, then measure the reimported file again.

For example, run this with Trimesh installed after generating the clip above.
Keep open fragments in the count and disable automatic repair during the split.

```sh
python3 - "$out/snap.stl" <<'PYTHON'
import sys
import trimesh

mesh = trimesh.load(sys.argv[1], force="mesh")
parts = mesh.split(only_watertight=False, repair=False)
assert mesh.is_volume and len(parts) == 3
assert all(p.is_volume and abs(p.bounds[0, 2]) < 0.001 for p in parts)
PYTHON
```

## Sources and licenses

- [OpenSCAD's CSG example](https://github.com/openscad/openscad/blob/master/examples/Basics/CSG.scad)
  illustrates stock booleans (distribution examples under CC0). The gauge uses
  only built-ins. [OpenSCAD libraries](https://files.openscad.org/documentation/manual/Libraries.html)
  describes library lookup. Check the distributed `MCAD/boxes.scad` for
  `roundedCube`. If missing, use a compatible [MCAD version](https://github.com/openscad/MCAD/blob/master/boxes.scad)
  in a project library folder. That file credits Marius Kintel, BSD-2-Clause.
- [BOSL2 joiners](https://github.com/BelfrySCAD/BOSL2/wiki/joiners.scad)
  documents `dovetail`, `rabbit_clip` and alternatives such as `snap_pin`.
  Include `std.scad` before `joiners.scad`. Check [source at the tested revision](https://github.com/BelfrySCAD/BOSL2/blob/8158a70535ac09fd6d84235a168610f941e10217/joiners.scad)
  for anchors and parameter semantics. The [library license](https://github.com/BelfrySCAD/BOSL2/blob/master/LICENSE)
  is BSD-2-Clause. Check individual notices before redistribution, especially
  the separate attribution and share-alike notice for `snap_pin`.
- No upstream library code or generated meshes are bundled. Tested with
  OpenSCAD 2026.09.18. Check warnings and geometry again on other builds.
