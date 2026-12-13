# From plates to checked extrusion paths

## Prepare the project

Use the supplied slicer and machine profile when available. Check for Bambu
Studio, OrcaSlicer or PrusaSlicer and inspect the installed build's help for
supported loading, plate selection, slicing and export options. A GUI project
may retain settings that a bare STL or CLI import drops. If machine, nozzle
or material is unknown, use a labeled estimate for comparisons and leave
machine-specific output pending. Keep the original project unchanged.

- Record versions, build volume and keep-outs, nozzle, plate, filament,
  process preset, layer height, extrusion widths, cooling and overrides.
  Map assembly faces into bed coordinates. Lay each part on the intended face.
  Apply [object spacing](fits.md#desktop-trials) and check the first layer,
  skirt, brim, support footprint, purge tower and travel envelope.
- Minimize color swaps, especially those repeated on every layer. Compare
  separate single-color plates, removable accents and changes confined to
  a few layer heights. Balance extra seams and alignment work against purge
  mass and time. Confirm quantities and check actual swaps and purge per
  plate, including any tower.
  Do not reduce purge below what the material transition needs.
- Save an editable multi-plate 3MF when supported. Slice **every** plate into
  separate output or a distinct sliced project. Reopen both and confirm plate
  transforms, assignments and modifiers survived. Keep printer start/end
  routines intact. Investigate warnings against the exact preset, and report
  unresolved warnings before use. Do not upload or start a print without a
  request to do so.

## Inspect by layer

1. Scroll from the bed through first contact, islands, overhangs, bridge
   anchors, roofs, small details and last layers. Overlay actual extrusion
   width. Check missing thin walls, seam bulges, nozzle clearance and floating
   starts. For a slope, compare horizontal step per layer with the previous
   bead width and the tested overlap for that material and cooling profile.
2. Separate internal bridges across infill from unsupported exterior spans.
   For support-free work confirm zero support paths **and** inspect underside
   coverage. Check bridge length, direction, anchors and cooling. Reorient,
   split or add chamfers if needed. When supports remain, show contacts and
   verify access to remove them without trapping material.
3. Follow continuous walls around bosses, holes and flexures. Use the
   [insert checks](hardware.md#heat-set-brass-inserts) for local reinforcement. Compare local
   solid regions and wall counts before raising infill. For an unloaded
   enclosure, one trial is three walls, 15% infill and 1.0 mm top thickness
   (five 0.20 layers). Check actual lines and unsupported roof spans. Compare
   mass and time after changes. Reinforce stressed regions separately and
   check for layer splitting with a physical trial.
4. Record each plate's objects, colors, estimated time, grams, swaps, support
   use, warnings and inspected layer numbers. If the slicer exposes metadata
   or checksums, cross-check against the actual plate files. An empty report
   or missing feature labels leave the corresponding checks open.

## Slow down near the top

Find the first solid roof layer from preview, including lower terraces. Top
surface speed alone can miss the solid fill beneath it. For example, a 20 mm
part with a 1 mm roof at 0.20 has its roof above Z=19.0. Try a local height
range from 18.6 through 20.0 to include two lead-in layers. Set the local
solid infill and visible wall speeds to around 60–75% of their baseline and
try 20–30 mm/s for exposed top skin if slower than the preset. These are
trial caps. Preserve slower bridge, cooling and volumetric limits.

Use a [height range or local modifier](https://help.prusa3d.com/article/modifiers_1767)
where supported. Restrict it to the relevant object or terrace. For variable
layers use actual Z boundaries. Compare speed-colored extrusion paths before,
within and after the interval. If needed, check modal G-code feed `F` in
mm/min divided by 60 for mm/s on the target extrusion moves. Commanded feed
can exceed achieved speed on short segments. If the build lacks range
overrides, report which feature speeds actually changed.

### Reproduce the speed check

Slice a 42 × 28 × 6 mm block with the broad face on the bed. These runs
used Bambu Studio 02.09.02.62, X2D 0.4 mm, Generic PLA, 0.20 mm Standard,
15% infill and a 1 mm minimum top shell. In the height-range run, override
**Internal solid infill** to 60 mm/s and **Top surface** to 38 mm/s from
Z 5.2 to 6.0 mm only. Reload the project and check that the range survived.

| Run | Solid infill at Z 5.4, 5.6 and 5.8 mm | Top surface at Z 6 mm | Ironing |
| --- | ---: | ---: | ---: |
| Baseline | 158.28 | 159.12 | Off |
| Top surface only at 38 | 158.28 | 38 | Off |
| Height range with both overrides | 60 | 38 | Off |
| Top surface at 38 plus topmost ironing at 21 | 158.28 | 38 | 21 |

These commanded speeds in mm/s are specific to the test profile. For instance the baseline top setting was 200 mm/s,
but the generated extrusion moves requested 159.12 mm/s. Ignore travel
and retractions when comparing these features.

## Requested finishes

- **[Ironing](https://help.prusa3d.com/article/ironing_177488)** works on
  accessible horizontal top surfaces. Confirm which surfaces face up on the
  plate. Select topmost or all exposed tops as requested. Start with the
  material preset and try a small flat patch. Tune flow, spacing and speed
  one at a time. Check the extra pass in preview, added time, edge buildup,
  drag and effects on lettering, holes and seats.
- **[Fuzzy skin](https://help.prusa3d.com/article/fuzzy-skin_246186)** perturbs
  perimeter paths. Mark the requested faces in assembly coordinates, then
  map to printed walls. For sides, top and bottom of a case, printing an open
  sleeve on its end can turn all four into vertical walls. Horizontal caps
  need reorientation or a separately agreed surface treatment. Use painted
  regions, modifiers or separate parts. External-wall mode alone may also
  texture guards and unwanted edges. Mask corners, seams, hole interiors,
  rails, seats, mating bands and any clean borders. Budget for outward peaks.
  Test a patch for texture, thickness and point distance.
- Verify **both** selected and excluded regions. Compare with a smooth control
  slice using the same transforms. At multiple low, middle and high layers
  sample outer-wall extrusion centerlines on each target away from seams and
  openings. Project onto the local surface normal and compare deviation range
  and point spacing against the control. Use a local curve reference on
  corners. Check masked regions remain smooth. Account for line-width offsets,
  absolute/relative moves, extrusion resets, arcs and travel. If the format
  is opaque, provide annotated path close-ups and flag any unverified areas.
  A render shader or an enabled checkbox alone cannot confirm a printed finish.
