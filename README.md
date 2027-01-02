# Timber room

An adjustable timber room for Blender, with limewashed board walls, a worn floor, oak beams, a door, two windows and a stone fireplace.

![The room from the back corner](images/preview.jpg)

- **Any size:** boards, beams and nails are added or taken away as the room grows or shrinks, not stretched
- **About 1,100 separate pieces:** move, hide or replace any of them
- **Made for filming:** hide any wall, the floor or the ceiling as one collection
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds, built when you need them
- **CC0:** free for anything, with no credit needed

## Quick start

The parts and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/timber-room
python3 asset-format/asset_tool.py fetch timber-room
```

Then link or append the **Timber room** collection from `Timber room.blend`. It has no scripts inside.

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

**What it doesn't have:** a roof. The outside is boarded, but the top is only the attic floor. The fireplace's size is fixed too.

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

## Rebuilding it

You only need this if you change the design. It's described in one file, `Timber room.json`, which lists the settings, the parts and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch timber-room --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "timber-room/Timber room.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Timber room:Standard"`, or leave out `--make` to build everything.

| Level | For | Faces |
|---|---|---|
| Hero | Close-ups | 56,420,681 |
| Standard | Normal shots | 9,278,376 |
| Background | Filling a scene | 58,095 |

The Hero room is about 1.8 GB, and building it took 17 GB of memory. The Standard one is about 345 MB. Every board is now made at its true width, where the old ones were stretched slightly to share shapes.

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.5.1/RECIPES.md).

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

- **What the AI did:** wrote the recipe, the parts and the program that builds it, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.1.3:** now lists Limewash 1.0.2, Plank door 2.1.3, Sash window 2.1.2 and Aged pine 1.0.3. It looks and works the same as before
- **2.1.2:** uses the newest Plank door. It looks and works the same as before
- **2.1.1:** its file list names the newest version of every part, and its recipe passes the new check on moving parts. It looks and works the same as before
- **2.1.0:** the recipe says where each part comes from. Ready-made versions built from it record how far each moving part can go. It looks and works the same as before
- **2.0.0:** now built from a recipe, `Timber room.json`, instead of its own scripts. The ready-made files are no longer stored here, because the recipe can build them. The old files and scripts are in version 1.0.1. It looks and works the same
- **1.0.1:** uses version 1.0.1 of [Aged pine](https://github.com/StoryUniverseStudio/wood-pine-aged), so cut ends are no longer too yellow. The models are the same
- **1.0.0:** first version
