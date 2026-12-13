# Fit selection in millimeters

## Identify the gap

Manufacturing tolerance is the allowed variation in a dimension. Clearance
is the space designed between surfaces. Label a gap `g` **per side**. For two
opposed faces or a round shaft, `opening = male size + 2g`. A 10.00 plug
with 0.20 per side needs a 10.40 opening. A request for 0.20 total gives
10.20. A single axial stop needs the gap only once. Keep intentional overlap
at a detent separate from free space along the shank.

Check worst-case total clearance as smallest finished opening minus largest
finished plug. Include shrinkage, seam, first-layer flare, texture, coatings,
hole bias and registration error. A 10.40 opening that loses 0.15 and a 10.00
plug that grows 0.10 leave only 0.15 total before misalignment. Avoid applying
the same correction in CAD and the slicer.

## Published values and their limits

- [Prusa's modeling guide](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135)
  suggests at least 0.30 for moving parts. It gives no universal fit or
  explicit radial convention. Do not silently double this recommendation.
- [Stratasys FDM assemblies, Tables 1–2](https://www.stratasys.com/siteassets/3dlc/higher-education/fdm_bestpractice_assemblies.pdf?v=48f430)
  gives machine-specific separations for building components together.
  Its note for machines without stated accuracy such as uPrint specifies
  at least 0.51 in XY and two layers in Z (0.40 at 0.20 layers).
  Check the applicable machine, support and orientation table first.
- A build plate of unrelated objects needs space for process features.
  [PrusaSlicer arrangement](https://help.prusa3d.com/article/auto-arrange-tool_1770)
  allows adjustable spacing. Use the profile's constraints. There is no
  common FDM standard for an easy drop-in fit or plate spacing.

## Desktop trials

These are **coupon starting values** for a calibrated printer with a 0.4
nozzle and 0.2 layers. Honor a stated gap. Measure the final parts in the
intended material and orientation before choosing a production value.

| Use | Start (mm) | Test |
| --- | --- | --- |
| Independent objects printed by layer | 6 edge to edge with no brim | Increase beyond the sum of facing brim/support extensions plus a free margin. Check travel and machine keep-outs. Sequential printing requires full head and gantry clearance. |
| Separate, easy drop-in cover | 0.25–0.35 per side (0.50–0.70 total) | Lower freely without wedging. Check corner radii, rocking and removal. |
| Straight slide or short dovetail | 0.20–0.35 per mating face, try 0.30 first | Check full travel, binding at seams and play. Also try 0.40 on long or warp-prone slides. |
| Snap or rounded detent | 0.20–0.30 per free side, trial 0.10–0.25 local bite | Measure deflection, retention, whitening and release over repeated cycles. Vary bite separately. |
| Print-in-place experiment | 0.50–0.60 surface gap XY and 0.40–0.60 Z (2–3 layers) | Use machine minima where larger. Check bridging, fused paths and trapped support. |

Print [clearance.scad](clearance.scad) for a first comparison. Then crop both
real mating parts at **1:1** with nearby walls, roots, corners and stops.
Preserve production orientation, material, nozzle, layer height, seam, wall
count, finish and compensation. Mark variants and sweep one dimension in
0.05 steps. Record CAD and cooled measurements, insertion effort, play,
retention, cracks and cycle count. Retest a full-length slide for bow.
If no physical trial is available, label the choice provisional.

## Slides and snaps

Prefer a low integral rail over a thin double key standing 119 mm tall.
The latter had little bed contact and was vulnerable to wobble, slow short
layers and failed extrusion. Add an entry chamfer, clearance at the far stop,
a withdrawal path and relief for first-layer flare. Verify the key can
actually enter after adjacent parts are fitted. In BOSL2 `dovetail`, `$slop`
offsets the female faces along their normals. Give both halves the same
nominal geometry. The `extra` used for boolean overlap is a separate value.

Avoid knife-edge catches and upright hooks that peel layers apart. Orient
the flexure in XY, round its root, leave bending room, and check strain and
fatigue for the actual polymer. A thick handle foot with a groove and a
rounded bump inside the opening can replace an internal locking bar if one
side can deflect. Example only, a 0.44 projection across a 0.20 side gap
requires 0.24 local deflection before seating. This untested overlap cannot
predict force or carrying strength. Verify the lead-in, groove depth, release
and available material behind the groove.

## When hardware is needed

For frequent disassembly, high clamping demand or fragile locking features,
compare through-bolts, tapped stock and [M3 or M4 brass inserts](hardware.md).
Keep the screw clearance, pilot and insert pocket as separate parameters.
