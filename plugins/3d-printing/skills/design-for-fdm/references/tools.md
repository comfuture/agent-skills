# Tool checks and recovery

## Check the actual connection

1. Discover the host's Blender MCP tools. If exposed, request scene info
   (often `get_scene_info`) or a read-only add-on status. Check the returned
   message for connection errors even on a successful tool call. Distinguish
   missing tools, unreachable add-on and a working session. Inspect units and
   existing objects before editing. Work in a separate collection or scene,
   preserve unsaved work and save to a new file. Use object bounds, a viewport
   capture and rendered views to iterate.
2. Independently check `openscad --version` and `blender --version`. Try
   `command -v` on POSIX or `Get-Command` in PowerShell. On macOS also check
   `/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD` and
   `/Applications/Blender.app/Contents/MacOS/Blender`. On Windows check
   Program Files for OpenSCAD and Blender Foundation version folders.
3. Exercise OpenSCAD with the [stock coupon](clearance.scad) using the
   [example commands](examples.md). Confirm actual closed solids. A CSG
   preview cannot establish that a boolean rendered correctly.
4. For a disconnected bridge, check that the matching add-on is enabled and
   running in the intended Blender instance and that the host configuration
   agrees. Retry scene info after correcting the cause. If Blender is installed,
   use its background CLI with a task-owned script and fresh output directory.

```sh
blender --background --factory-startup --python-exit-code 1 --python render.py
```

Have the script load the exported parts, apply recorded transforms, frame the
assembly and write stills. Check one known span after import. For example, use
one scene unit per mm with metric scale 0.001 and import raw STL coordinates
without a second conversion. Check that a 10 mm plug spans 10 scene units.
Use actual mesh dimensions for drawings. Put presentation bevels, lighting and
materials in a render copy. If only OpenSCAD works, export orthographic and
exploded PNGs using the installed CLI's `--help` options, or project sections
to SVG and annotate them. Check for headless graphics errors and empty files.
With only Blender, keep dimensions and transforms in a script or modifiers,
apply scale before measuring and verify exported meshes.

## If neither tool works

Identify the OS, available package manager and the user's install scope.
Offer the smallest useful setup. When authorized, perform it, then rerun the
probes and export. Otherwise give the matching command or download link and
continue with dimensions, source and a clearly unverified test plan.

- Use the [OpenSCAD downloads](https://openscad.org/downloads.html) or
  [Blender downloads](https://www.blender.org/download/). For example, on
  Debian/Ubuntu check `apt-cache policy openscad blender` and install the
  chosen package with `sudo apt install openscad` or `sudo apt install blender`
  when system installation is allowed. For a portable build, unpack the
  appropriate official archive in an approved location and call it by path.
- Blender MCP is a separate bridge. Reuse the configured provider if possible.
  For the [community MCP for Blender](https://github.com/ahujasid/mcp-for-blender),
  check current prerequisites and package identity. Its manual setup uses
  `uvx mcp-for-blender install-addon` and, for Codex,
  `codex mcp add blender -- uvx mcp-for-blender`. Only configure the add-on
  and host when authorized. Enable the bridge in Blender, reconnect the client
  and test scene info. Keep the bridge local and review scripts before running
  them in a live scene.
- Missing BOSL2, MCAD or a slicer is a narrower problem. Use the standalone
  example or working modeler, resolve just the needed dependency and record
  versions. Avoid changing global library paths, profiles or host settings
  for a temporary check.
