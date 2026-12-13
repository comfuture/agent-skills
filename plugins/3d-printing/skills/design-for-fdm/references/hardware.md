# Choosing fasteners and preparing holes

## Choose the simplest serviceable joint

Use a bolt-free seat or slide when it can carry the load and stay put.
Add only the retention needed. If that would require several fragile clips,
a hidden release or a separate lock, evaluate a standard fastener instead.

| Need | Candidate | Check before selection |
| --- | --- | --- |
| Occasional access, thick stock | Screw in a cut thread | Enough supported threads, stripping and creep in the polymer |
| Repeated disassembly, one-sided access | Machine screw in a brass heat-set insert | Room for a reinforced boss, heat and straight installation access |
| Rear access, high clamp demand or heat-sensitive part | Through-bolt, washer and nut or captive nut | Bearing area, rotation restraint, wrench clearance and escape path |

Try M3 for compact features. Evaluate M4 when more clamping or bearing area
is needed and there is room for the larger boss, washer and driver. A larger
hole can weaken a small boss. Choose from actual loads, edge stock, material,
available hardware and tests. Neither nominal size establishes a load rating.

## Clearance, tapped holes and screw length

All dimensions below are in mm. [ISO 273](https://www.iso.org/standard/4183.html)
covers pass-through holes. See the [metric chart on page 2](https://www.albanycountyfasteners.com/media/6b/b8/g0/1764944339/clearance-hole-chart.pdf?ts=1764944339#page=2)
for finished diameters and [Yamawa's hand tap chart](https://www.yamawa.com/Portals/0/resources/en/product-pdf/taps/IHT_J.pdf)
for the separate cut-tap options.

| Thread | Close / normal / loose through Ø | Normal radial gap | Cut-tap drill Ø, higher / lower engagement |
| --- | --- | --- | --- |
| M3 × 0.5 | 3.20 / 3.40 / 3.60 | 0.20 | 2.50 / 2.60 |
| M4 × 0.7 | 4.30 / 4.50 / 4.80 | 0.25 | 3.30 / 3.40 |

Leave the clamped part free to slide over the screw. Gauge the printed hole
and finish to the intended diameter. For the threaded part, confirm the drill
against the actual tap and polymer, then cut the thread. Do not force a machine
screw into a plain pilot. Use separate supplier dimensions for forming taps,
self-tapping screws and inserts. Try [mcad-fasteners.scad](mcad-fasteners.scad).

For a cap screw, subtract the clamped stack including washers from under-head
length to find penetration. Account for recessed heads, unthreaded shank,
tap lead, tip relief, blind depth and the actual available full threads.
Check a section through the axes, including driver access and inside clearance.
List thread, pitch, head, length, quantity, washers, receiving hardware,
tools, installation order and what remains unmeasured.

For example, a corner with a screw centered on each of two perpendicular
flats used a 5.2 height offset to keep paths apart. With an assumed 12 length,
an 8 stack leaves 4 penetration while a 1.65 side stack leaves 10.35.
These are case-specific assumptions. Choose lengths independently. Check both
swept cylinders, remaining web and heads on a full-size corner coupon.

## Heat-set brass inserts

Confirm the exact series, length, metal and compatible thermoplastic. A
thread designation specifies the screw interface only. Get the installation
bore, tolerance, taper, lead-in, flange recess, insertion direction, boss
diameter and depth from that insert's drawing. Reserve clearance for the
heated tip and displaced material. Do not substitute a tap drill, the outer
knurl diameter or a hole from a different insert with the same thread.

**Worked example for SPIROL Series 19 Long, brass option only.** The
[SPIROL design guide](https://www.spirol.com/assets/files/ins-threaded-inserts-design-guide-us.pdf)
gives straight-hole diameter D, knurl diameter A and length L. For this series
allow at least L plus two thread pitches in hole depth and at least 2A across
the boss. Include tolerances and extra floor stock when sizing a blind hole.

| Thread | A | L | Target bore D | Nominal L + 2 pitches | Trial boss Ø |
| --- | ---: | ---: | ---: | ---: | ---: |
| M3 × 0.5 | 4.75 | 5.74 | 3.99 ± 0.08 | 6.74 | 10 |
| M4 × 0.7 | 6.38 | 8.15 | 5.61 ± 0.08 | 9.55 | 13 |

1. Print [insert-boss.scad](insert-boss.scad) and then a coupon including
   the real surrounding wall in production orientation. Measure the cooled
   bore at both ends. Apply measured diameter compensation once. Keep seams,
   fuzzy skin and support residue out of the bore.
2. Use continuous perimeters, root fillets and ribs. Inspect a sliced section
   for voids near the knurls and a solid floor. [SPIROL's FDM tests](https://www.spirol.com/assets/files/inserts-for-3d-printed-assemblies-us.pdf)
   favor solid bosses and over 50% infill for insert performance. Try a local
   modifier so unrelated regions can stay light.
3. With the part supported, align the pilot squarely. Use a controlled heat
   tool and matching tip per the insert and polymer instructions. Set temperature
   and dwell on scrap. Seat slowly to the specified depth without forcing,
   overheating or pressing through the floor. Withdraw straight and let the
   assembly cool fully before threading. Keep hot tooling off visible surfaces.
4. Check seating, tilt, cracks, bulging and blocked threads. The screw must
   engage without bottoming or jacking out the insert. Test torque, spin-out,
   pull-out and repeated removal on a sacrificial sample at intended service
   conditions. Report the measured limits or mark them untested.
