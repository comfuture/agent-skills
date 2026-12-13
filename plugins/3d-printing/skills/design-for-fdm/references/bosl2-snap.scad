// SPDX-License-Identifier: MIT
// Original caller of BOSL2 joiners.scad. See examples.md for sources.
// A flat double clip and two blocks with sockets facing up. Dimensions in mm.
include <BOSL2/std.scad>
include <BOSL2/joiners.scad>
socket_gap = 0.20;
depth_extra = 0.40; // total, across the extrusion
assert(socket_gap > 0 && socket_gap < 0.5 && depth_extra > 0 && depth_extra < 2);

module clip(type, depth) {
    rabbit_clip(type, length=16, width=12, thickness=1.6, snap=0.8,
                depth=depth, compression=0.1, clearance=socket_gap);
}

clip("double", 5);
for (x = [22, 48])
    right(x) difference() {
        cuboid([20, 16, 20], anchor=BOTTOM);
        up(20) clip("socket", 5 + depth_extra);
    }
