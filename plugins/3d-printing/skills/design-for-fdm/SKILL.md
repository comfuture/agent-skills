---
name: design-for-fdm
description: Design or revise parts for filament 3D printing (FDM/FFF) from photos, dimensions, or CAD. Use for OpenSCAD and Blender modeling, bolt-free assembly, threaded inserts, joint clearances, fit coupons, assembly illustrations, build plates, and slicer or toolpath review.
license: MIT
---

# Design for FDM

Work in the user's language and units. Keep one dimensioned source of truth in mm
and a clear mapping from assembly axes to each part's print orientation. For a
review or a settings question, do only the relevant checks.

## Design priorities

- Trace the working load before orienting each part. Keep bending and tension
  along continuous strands where possible. Rotate or split to reduce supports
  without moving the likely fracture plane onto a layer boundary.
- Prefer simple bolt-free assembly. Start with a locating shoulder, slide or
  accessible snap. Remove redundant latches, loose keys and hidden locks.
  When load, service life or the brief calls for hardware, choose a suitable
  fastener and explain why. See [M3, M4 and brass inserts](references/hardware.md).
- For multicolor work, minimize filament changes and purge. Compare separate
  single-color parts or plates against extra seams and assembly effort.

## Establish the design

- Read the latest brief and supplied artifacts. Separate measured constraints,
  estimated photo proportions and open choices. Record what changed since the
  previous revision, including features to remove. Reuse only the assets the
  user identified. Treat past designs as examples, never as a parts list.
- [Check tools](references/tools.md) before modeling. Probe **both** Blender MCP
  and OpenSCAD. Use OpenSCAD for reproducible dimensions, cutters and coupons,
  and connected Blender for shape review, sections, assembly and final images.
  Use the working fallback if one is unavailable. If neither works, guide setup
  or install within the user's authorization, then verify with a real export.
- For OpenSCAD parts, use the [BOSL2 library guide](references/bosl2.md) to
  find suitable shapes, attachments, hinges, hardware, gears and other modules.
  Check the actual library revision before adapting an example.
- Parametrize unknowns and preserve interfaces when resizing. Follow the
  [reference and fabrication review](references/modeling.md) for photo matching,
  wall thickness, load paths, part splits and assembly checks. Show an
  early matched view if major proportions remain uncertain.

## Build and verify

1. Choose a stable print face and assembly path for each part. Aim for low,
   broad, self-supporting parts with continuous strands across stressed roots.
   Give the latest fastening and finish choices priority over earlier variants.
2. For mating parts, use the [fit tables and joint checks](references/fits.md).
   State which values are per face, diametral, axial or deliberate interference.
   Adapt the [runnable OpenSCAD examples](references/examples.md) for a
   full-scale coupon in production orientation. Carry measured corrections
   back to the source.
3. Render final solids, check dimensions, intersections and insertion motion,
   then inspect again after changes. Keep assembly transforms distinct from
   bed placement. Regenerate dependent views, coupons and plates together.
4. When printability, time, supports, finishes or sliced output matter, follow
   [plate and toolpath checks](references/slicing.md). Verify actual extrusion
   paths. State which checks remain open if a profile or slicer is missing.
   Keep local slicing separate from sending a job to a printer.

## Show the result

For a completed model, **display** the dimensioned views, illustrated assembly
sequence, finished render and each plate as applicable. Include critical
sections and fit details. Use the [handoff checklist](references/modeling.md#handoff)
to link reproducible source and outputs from the same revision. Distinguish
CAD checks, slicer predictions and physical observations. Never infer tested
fit, durability or load capacity from a render or a successful slice.
