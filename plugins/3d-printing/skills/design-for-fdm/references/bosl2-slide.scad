// SPDX-License-Identifier: MIT
// Original caller of BOSL2 joiners.scad. See examples.md for sources.
// Both bases sit on Z=0. Flip the grooved block over to slide along Y.
include <BOSL2/std.scad>
include <BOSL2/joiners.scad>
gap = 0.30; // mm normal to each mating face
travel = 32;
assert(gap > 0 && gap < 1 && travel > 0);

module rail(gender) {
    dovetail(gender, width=12, height=4, angle=20, slide=travel,
             chamfer=0.5, $slop=gap);
}

union() {
    cuboid([20, travel, 3], anchor=BOTTOM);
    up(3) rail("male");
}
right(26) difference() {
    cuboid([20, travel, 8], anchor=BOTTOM);
    up(8) rail("female");
}
