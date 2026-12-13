// SPDX-License-Identifier: MIT
// Original OpenSCAD CSG example. See examples.md for sources and use.
// Try the loose square plug in each through-window from left to right.
gaps = [0.20, 0.25, 0.30, 0.35, 0.40]; // mm per side
plug = 10;
height = 4;
pitch = plug + 2 * max(gaps) + 4;
assert(min(gaps) > 0 && plug > 0 && height > 0);

difference() {
    translate([-pitch/2, -pitch/2, 0])
        cube([len(gaps)*pitch, pitch, height]);
    for (i = [0:len(gaps)-1]) {
        opening = plug + 2*gaps[i];
        echo(index=i, gap=gaps[i], opening=opening);
        translate([i*pitch, 0, height/2])
            cube([opening, opening, height + 1], center=true);
    }
}
translate([0, -pitch - 5, height])
    cube([plug, plug, 2*height], center=true);
