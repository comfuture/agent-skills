// SPDX-License-Identifier: MIT
// SPIROL Series 19 Long heat-set example ONLY. See hardware.md.
// Dimensions in mm. Match the actual insert and measured shrinkage first.
$fn = 96;
size = 3; // M3 x 0.5 or M4 x 0.7
assert(size == 3 || size == 4);
knurl = size == 3 ? 4.75 : 6.38;
length = size == 3 ? 5.74 : 8.15;
pitch = size == 3 ? 0.5 : 0.7;
hole = size == 3 ? 3.99 : 5.61;
correction = 0; // diametral CAD adjustment for a measured undersize
floor_thickness = 2;
depth = length + 2*pitch + 0.4; // trial allowance above nominal minimum
boss = ceil(2*knurl);
assert(floor_thickness > 0 && hole + correction > 0 && hole + correction < knurl);

difference() {
    cylinder(d=boss, h=depth + floor_thickness);
    translate([0, 0, floor_thickness]) cylinder(d=hole+correction, h=depth+1);
}
