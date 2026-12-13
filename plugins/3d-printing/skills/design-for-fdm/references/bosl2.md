# Designing parts with BOSL2

Use the [BelfrySCAD/BOSL2 repository](https://github.com/BelfrySCAD/BOSL2)
as a parts and geometry library. Before writing a custom mechanism, search
the [topic index](https://github.com/BelfrySCAD/BOSL2/wiki/Topics) by
function, then use the [wiki's file index, name index and tutorials](https://github.com/BelfrySCAD/BOSL2/wiki)
to compare candidates. Start with the simplest one that fits the design.
For plain cutouts and blocks, built-in OpenSCAD primitives may suffice.

## Find the right building block

| Design task | Library entry points | Verify |
| --- | --- | --- |
| Tray, lid, bracket, rounded pocket | [shapes3d](https://github.com/BelfrySCAD/BOSL2/wiki/shapes3d.scad) · `cuboid`, `rect_tube`, `cyl` | Inner radius, opening, wall and floor after subtraction |
| Locate, repeat or cut features | [attachments](https://github.com/BelfrySCAD/BOSL2/wiki/attachments.scad), [distributors](https://github.com/BelfrySCAD/BOSL2/wiki/distributors.scad) · `attach`, `position`, `xcopies`, `diff` | Which object owns the cut, spacing and transform after resizing |
| Curved duct, grip, transition | [skin](https://github.com/BelfrySCAD/BOSL2/wiki/skin.scad) · `path_sweep`, `skin` | Section winding, twist, bend radius and self-intersection |
| Removable joint or linear guide | [joiners](https://github.com/BelfrySCAD/BOSL2/wiki/joiners.scad), [sliders](https://github.com/BelfrySCAD/BOSL2/wiki/sliders.scad) · `dovetail`, `rabbit_clip`, `slider`, `rail` | Lead-in, fit parameter semantics, travel and release |
| Pivot or folding part | [hinges](https://github.com/BelfrySCAD/BOSL2/wiki/hinges.scad) · `knuckle_hinge`, `living_hinge_mask` | Rotation envelope, pin access and layer direction at flexures |
| Fastener or its negative space | [screws](https://github.com/BelfrySCAD/BOSL2/wiki/screws.scad), [threading](https://github.com/BelfrySCAD/BOSL2/wiki/threading.scad) · `screw`, `screw_hole`, `trapezoidal_threaded_rod` | Head style, thread, clearance, axial reference and tool access |
| Rotating assembly | [gears](https://github.com/BelfrySCAD/BOSL2/wiki/gears.scad), [ball bearings](https://github.com/BelfrySCAD/BOSL2/wiki/ball_bearings.scad) · `spur_gear`, `ball_bearing` | Matched tooth system, center distance, backlash and measured bearing seat |
| Lightweight panel | [walls](https://github.com/BelfrySCAD/BOSL2/wiki/walls.scad) · `sparse_wall`, `hex_panel` | Spans, minimum strand count, stiff edges and local reinforcement |

## Use a module in a printable design

1. Follow the [checkout and example commands](examples.md). Keep the library
   outside the distributable model unless deliberately bundling it with its
   notices. Record the Git revision and `echo(bosl_version_str());`.
   Compare the installed file's `Includes`, `Usage` and `Arguments` with the
   wiki. BOSL2 is in beta and the wiki can move ahead of the checkout.
2. Include `<BOSL2/std.scad>` first. Check `std.scad` for what it already
   loads. For a specialist module add its documented include, such as
   `include <BOSL2/hinges.scad>`. Check whether the API returns data, creates
   solid geometry or supplies a mask to subtract.
3. Make a small test model with one feature. Choose a stable datum. `anchor`
   places a local reference at the origin, `spin` rotates about local Z,
   and `orient` directs that axis. `position` moves to a parent anchor while
   `attach` can also reorient a child. Inspect axes after flipping a part.
   Use deliberate overlap for booleans and keep it separate from fit gaps.
4. Expose the important dimensions as parameters. Test the chosen component
   alone, then in assembly and print orientation. Verify the exported mesh,
   section the joint and print a coupon before duplicating it across a model.

## Start with a box

[bosl2-box.scad](bosl2-box.scad) builds a tray and a loose locating lid.
The outer width is 68, the two 2 mm walls leave 64 inside, and a 0.30 gap
on each side makes the lip 63.40 wide. The corner radii shrink by the same
offset as the straight walls, keeping concentric corners. The ring overlaps
the lid by 0.10 for a robust union. The overlap does not change the fit.

Print both broad faces down. In assembly space move the lid center above
the tray, rotate 180° about X, and seat the underside on the rim. Check the
3 mm lip against contents, finger access and removal. For a different box,
set the cavity first, add wall stock, then choose the gap independently.
A lid that only needs locating can stop here. Add a retention feature only
when handling, orientation or load requires one.
