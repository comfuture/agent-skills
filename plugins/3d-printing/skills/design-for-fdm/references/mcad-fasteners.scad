// SPDX-License-Identifier: MIT
// Original caller of OpenSCAD's bundled MCAD/boxes.scad (BSD-2-Clause).
// Left plate passes the screw. Right block is drilled and cut-tapped.
// See hardware.md and examples.md for sources. Dimensions in mm.
use <MCAD/boxes.scad>
$fn = 72;
size = 3; // M3 x 0.5 or M4 x 0.7
assert(size == 3 || size == 4);
through = size == 3 ? 3.4 : 4.5;
pilot = size == 3 ? 2.5 : 3.3;
assert(pilot > 0 && pilot < size && through > size && through < 10);

module pad(thickness, bore) {
    difference() {
        roundedCube([16, 16, thickness], r=2, sidesonly=true, center=false);
        translate([8, 8, -0.5]) cylinder(h=thickness+1, d=bore);
    }
}

pad(3, through);
translate([22, 0, 0]) pad(10, pilot);
