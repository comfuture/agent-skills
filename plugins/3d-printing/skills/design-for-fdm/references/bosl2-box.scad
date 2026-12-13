// SPDX-License-Identifier: MIT
// Original BOSL2 caller. A tray and loose locating lid, both on Z=0.
// See examples.md and bosl2.md for assembly and library notes. Units in mm.
include <BOSL2/std.scad>
$fn = 64;
width = 68;
depth = 44;
height = 22;
wall = 2;
radius = 6;
gap = 0.30; // per side
lip = 3;
assert(wall > 0 && gap > 0 && lip > 0 && height > wall + lip);
assert(radius > 2*wall + gap && 2*radius < min(width, depth));
assert(2*(wall+gap+wall) < min(width, depth));

module footprint(inset, h) {
    cuboid([width-2*inset, depth-2*inset, h], rounding=radius-inset,
           edges="Z", anchor=BOTTOM);
}

difference() {
    footprint(0, height);
    up(wall) footprint(wall, height);
}

// Print with the outside down. Flip about X and seat on the tray rim.
right(width+6) union() {
    footprint(0, wall);
    up(wall-0.1) difference() {
        footprint(wall+gap, lip+0.1);
        down(0.1) footprint(2*wall+gap, lip+0.3);
    }
}
