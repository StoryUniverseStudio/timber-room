# Timber room: notes for AI agents

An adjustable timber room for Blender, with limewashed board walls, a worn floor, oak beams, a door, two windows and a stone fireplace. It's put together from other repositories. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Timber room.json` | The recipe: every setting, part and position. **This is the master** |
| `Timber room.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Collection:** `Timber room`. Its empty has the same name, and every piece is its child.
- **Origin:** the middle of the floor. X is the width and Z is up.
- **The street wall is at +Y,** and the fireplace is on the left wall, at -X.
- **Collections:** `Timber room, front wall`, `back wall`, `left wall`, `right wall`, `floor` and `ceiling`, each starting with `Timber room, `. The door and windows are inside the front wall, and the fireplace is inside the left wall.
- **To open things in a ready-made version,** turn `Timber room, door, leaf` round Z, or move `Timber room, window 1, lower sash` along Z. The `motion` property on each says how far it can go.
- **Objects:** `Timber room, <piece>`. For example, `Timber room, wall board 12`, `Timber room, beam 3` and `Timber room, door, latch bar`.
- **Identical pieces share a mesh** in ready-made versions. Make one single-user before editing it.
- **UVs:** `UVMap`, where 1 unit is 1 metre.

## Known traps

- **The adjustable file holds spare boards,** hidden until the room is big enough to need them. Their visibility is driven, so don't unhide them by hand.
- **`Timber room, workings`** is a hidden empty with sizes worked out from the controls. Drivers read it, so don't delete it.
- **Very tall windows** in a low room can reach the beams. Lower the number of rows or the pane height.
- **The fireplace's size and the thickness of the sashes** are plain numbers in the recipe. If those assets change, the numbers have to change too.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.

## Change it

Edit `Timber room.json`, then follow the shared guide. Check the smallest and largest rooms, and the door and windows from shut to open. Look for gaps and collisions.
