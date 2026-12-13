# Reference, fabrication and assembly review

## Convert the brief into checks

Start with purpose, loads, service access, production quantity, printer,
material, available tools and visible faces. Identify what locates each part
and what retains it. If the same feature can do both reliably, eliminate
the extra lock. Test the assembly order before adding internal mechanisms.

The following are example requests from a photo-based enclosure project.
Apply only the checks that match the current brief.

| Example request | Evidence to produce |
| --- | --- |
| “This is a different product. Reuse only the badge.” | Start from the new silhouette. Compare the same camera angle with the new photo and identify reused artwork separately. |
| “The device dimensions will come later.” | Mark the envelope as provisional. Show usable internal space after ribs and mounts. Rebuild a second size without scaling holes or gaps. |
| “Look again at the corners and handle.” | Show matched crops of guard radius, reveal, handle curvature, foot width, attachment and clearance for fingers. |
| “Make it lighter and replace the slide with real screws.” | Remove the key, groove, fake heads and superseded adhesive. Section the new load path and compare sliced mass with the same profile. |

Use a known span for scale. Without one, record dimensionless ratios, perspective
uncertainty and provisional mm. Match focal length and viewpoint before judging
shape. Compare a silhouette overlay, front/side/top projections, seams,
recesses and edge breaks. Iterate on the model, then render again from
the same camera. Never infer hidden fittings from a photograph alone.

## Design around the bed and assembly

- Name parts and maintain a record of quantity, material, color, assembly
  transform, print transform, plate and any purchased hardware. Keep width,
  height, depth, wall, radii, openings, hardware, features and gaps independent.
  Reject negative stock, broken edges, blocked ports and overlapping keep-outs.
  Regenerate and test at nominal and another plausible size. Scaling the whole
  3MF also scales threads, webs and clearances.
- Choose a broad planar contact patch. Split at natural seams, rotate, chamfer
  downward ledges or use printable hole profiles before adding supports.
  Inspect the actual first layer. A bounding box touching Z=0 can hide a tiny
  contact point. Check rocking, curled edges and thin towers. If supports are
  needed, plan removal access and keep scars off visible and mating faces.
- Trace loads through perimeter strands, especially at tabs, handle feet,
  bosses and screw seats. Avoid tension peeling across Z layers. Round roots,
  thicken local walls and tie bosses into ribs before increasing global infill.
  When thinning panels check flex, face flatness and remaining walls at holes.
  Recheck load paths in the slicer. A press-in handle needs a physical load
  test before treating it as a carrying handle.
- For repeated details, check whether the narrowest webs and islands survive
  slicing. If a brief specifically calls for a grille, vary pitch and web
  independently and report the clipped through-open area divided by active
  panel area. State exclusions and backing obstructions.

## Verify geometry and motion

Render each printable solid at export resolution. Check units, bounds,
watertightness, normals, positive volume, expected shell count, thin slivers
and unintended internal faces. Reimport exported parts. Transform them into
assembly coordinates and use intersection solids or mesh collision tests.
Distinguish contact, clearance, intentional snap deflection and actual clashes.

Sweep each part from outside to its seat in assembly order. Include the full
rail, entry relief, tool and fastener envelopes, cable bends and fingers.
Check intermediate positions and reverse removal. Refine around minimum gaps
or use swept volumes where sampled poses could miss a collision. Section the
tightest location. Repeat after moving a hole or changing wall thickness.

## Handoff

Use one revision and part IDs throughout. Open and visually review every view
at delivery size. Show the images inline or in an accessible illustrated sheet.

1. Dimensioned front, side and top views with units, datum, hole centers,
   external envelope and usable cavity. Section the critical joint through
   its center and label gap, seating depth, orientation and hardware.
2. Assembled and exploded views with numbered parts and insertion arrows.
   Add step images for hidden operations, direction changes and tightening
   order. Include hardware quantities, tools, finishing and removal notes.
3. A finished perspective render and close-ups matched to the reference.
   Distinguish cosmetic texture from printable features. Show a top or
   oblique view per actual plate using its saved orientation, colors and IDs.
4. Link editable source, parameters, dependency versions and rebuild commands,
   meshes, coupon, assembly guide, editable multi-plate project and a separate
   sliced copy when generated. Cross-check IDs and counts. Label assumptions,
   measurements still needed, actual checks and untested fit or performance.
   Keep user files, artwork and machine-specific data out of shared examples.
