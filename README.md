# Timber room

An adjustable timber room for Blender, with limewashed board walls, a worn floor, oak beams, a door, two windows and a stone fireplace.

![The room from the back corner](images/preview.jpg)

- **Any size:** boards, beams and nails are added or taken away as the room grows or shrinks, not stretched
- **About 1,100 separate pieces:** move, hide or replace any of them
- **Made for filming:** hide any wall, the floor or the ceiling as one collection
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

Some parts come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/timber-room
python3 asset-format/asset_tool.py fetch timber-room
```

Then append the collection **Timber room** from the file you need:

| File | For | Faces |
|---|---|---|
| `Timber room - Hero.blend` | Close-ups | 56,420,681 |
| `Timber room - Standard.blend` | Normal shots | 9,278,376 |
| `Timber room - Background.blend` | Filling a scene | 58,095 |
| `Timber room.blend` | Changing its size and shape | |

Move or turn it with the empty called **Timber room**. Made and tested in Blender 5.3. Older versions haven't been tested.

## Changing it

Open `Timber room.blend`, select the empty called **Timber room**, and find these under **Custom Properties** in the Object tab. Everything follows as you change them.

| Control | What it does |
|---|---|
| Width, Depth, Height | The size of the room, inside |
| Wall thickness, Board width, Beam spacing | How it's built |
| Door position, Door width, Door height | Along the street wall |
| Door open | Swings it into the room |
| Window 1 position, Window 2 position, Window height | Where the windows are |
| Panes across, Rows above, Rows below, Pane width, Pane height | The size of both windows |
| Raise window 1, Raise window 2 | Slides each one open |
| Fireplace position | Along the left wall |
| Mortar depth | How far the mortar sits behind the face of the stones |

**Things keep out of each other's way.** The windows stay clear of the door, the door and windows stay under the beams, and the fireplace stays clear of the door as it opens.

**To film inside,** hide a collection, such as **Timber room, back wall**.

**What it doesn't have:** a roof. The outside is boarded, but the top is only the attic floor. The fireplace's size is fixed too, unless you rebuild it.

The design is original, based on plain American buildings of about 1800. It isn't a copy of a real one, and the sizes are estimates.

![The fireplace and worn floor](images/fireplace.jpg)

![From the street](images/street.jpg)

![The same file at three sizes](images/sizes.jpg)

![A window from outside](images/window.jpg)

## What it's made from

| Part | Repository |
|---|---|
| Door | [Plank door](https://github.com/StoryUniverseStudio/plank-door) |
| Windows | [Sash window](https://github.com/StoryUniverseStudio/sash-window) |
| Fireplace | [Stone fireplace](https://github.com/StoryUniverseStudio/stone-fireplace) |
| Walls, floor, ceiling and beams | [Wooden board](https://github.com/StoryUniverseStudio/wooden-board) |
| Nails | [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener), [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) |
| Wood and paint | [Limewash](https://github.com/StoryUniverseStudio/limewash), [Aged pine](https://github.com/StoryUniverseStudio/wood-pine-aged), [Oak wood](https://github.com/StoryUniverseStudio/wood-oak) |

## Getting the big files

`Timber room - Hero.blend` (480 MB) and `Timber room - Standard.blend` (113 MB) are attached to the [release](https://github.com/StoryUniverseStudio/timber-room/releases), and don't come with a clone. Either:

- **Use the tool:** put [Asset format](https://github.com/StoryUniverseStudio/asset-format) beside this folder and run `python3 asset-format/asset_tool.py fetch timber-room`. It downloads them and checks them.
- **Or by hand:** download from the release, change the dots in the name back to spaces (`Timber room - Hero.blend`), and put them in this folder.

## Rebuilding it

`python3 asset-format/asset_tool.py fetch timber-room --build` gets everything needed, using [Asset format](https://github.com/StoryUniverseStudio/asset-format). Then, from this folder, run:

```
blender -b --factory-startup --python-exit-code 1 -P source/build.py
```

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The linked materials come from other repositories, and use the textures below.

They were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Pine boards | Wood 098 | [ambientCG](https://ambientcg.com/a/Wood098) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-098) | [8K JPG](https://ambientcg.com/get?file=Wood098_8K-JPG.zip) |
| Oak | Wood 049 | [ambientCG](https://ambientcg.com/a/Wood049) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-049) | [8K JPG](https://ambientcg.com/get?file=Wood049_8K-JPG.zip) |
| Board ends | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |
| Iron | Metal 021 | [ambientCG](https://ambientcg.com/a/Metal021) | [CC0 Textures](https://cc0-textures.com/t/cc0t-metal-021) | [8K JPG](https://ambientcg.com/get?file=Metal021_8K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.0.1:** uses version 1.0.1 of [Aged pine](https://github.com/StoryUniverseStudio/wood-pine-aged), so cut ends are no longer too yellow. The models are the same
- **1.0.0:** first version
