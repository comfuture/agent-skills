# 3D Printing

Use **Design for FDM** to turn measurements or reference photos into adjustable
parts for filament printing. Review joint fits, compare test pieces, inspect
sliced layers and show how to print and assemble the model.

## Try it

> Make a case with a sliding lid. Leave 0.20 mm on each side and show me
> a section, a full-size test piece and the assembled case.

> Check the walls and roof on each plate. Keep the mating faces smooth
> and show where the slicer actually added texture.

[Design for FDM](skills/design-for-fdm/SKILL.md) checks OpenSCAD and Blender
MCP and can use Blender's background CLI. The [tool guide](skills/design-for-fdm/references/tools.md)
covers setup if a tool is missing. The [six sample models](skills/design-for-fdm/references/examples.md)
include a clearance gauge, a box with a lid, a dovetail, a snap clip and
M3/M4 coupons for tapping and brass inserts. The [BOSL2 guide](skills/design-for-fdm/references/bosl2.md)
covers part selection beyond these examples. The plugin
ships instructions and source examples. Modelers, add-ons, community
libraries and slicers are separate.

## Install

Register the marketplace once per host. For a local checkout use `.` in
place of `comfuture/agent-skills` in the marketplace registration command.

### Codex

```sh
codex plugin marketplace add comfuture/agent-skills
codex plugin add 3d-printing@comfuture
```

Start a new task with `$design-for-fdm`.

### Claude Code

```sh
claude plugin marketplace add comfuture/agent-skills
claude plugin install 3d-printing@comfuture --scope user
```

Reload plugins and use `/3d-printing:design-for-fdm`.

### Antigravity

```sh
agy plugin install https://github.com/comfuture/agent-skills/tree/main/plugins/3d-printing
```

### Standalone

```sh
npx skills add comfuture/agent-skills --skill design-for-fdm
```

## Privacy

The host processes prompts and shared models under its own settings. A
connected Blender bridge can access the current scene. Check what a selected
tool shares before using private files. Local slicing does not require
sending a job to a printer.

## Terms and licenses

The plugin and original example callers use the [MIT License](LICENSE).
See [sources and licenses](skills/design-for-fdm/references/examples.md#sources-and-licenses)
for external dependencies. Check fit and strength with physical samples before
relying on a printed assembly.

## Support

Use [GitHub Issues](https://github.com/comfuture/agent-skills/issues) with
host and tool versions and a minimal, shareable example.
