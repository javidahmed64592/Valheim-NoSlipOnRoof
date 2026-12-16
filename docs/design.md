# No Slip On Roof: Design

## Aim

Build on steep roofs without sliding off. Nothing else about moving changes: walking on a roof should feel the same as on any floor.

## How It Works

The game slides a player on anything steeper than 38 degrees. Three patches on `Character` deal with that, for players standing on a roof:

1. **No slide** (core). `ApplySlide` is skipped.
2. **More friction while standing still.** Without the slide, the player's own friction is all that holds them. The game's 0.8 holds up to about 38 degrees, and a 67 degree roof needs about 2.4. Walking keeps the game's friction.
3. **Held in place while standing still.** Even with high friction, the physics lets a player creep down over a few minutes. The game has the same problem on ships and pulls the player back to where they stopped, so this does the same on roofs.

The second and third are one feature, "Stand still on roofs". Without it the mod still works, and the player only creeps slowly.

`RoofCheck` decides what a roof is, by "roof" in the prefab name or the name token. That covers the game's pieces, most modded ones, and the roofs of fuling huts and Ashlands ruins, which aren't pieces.

## Decisions

- **Only players keep their footing.** Monsters and mounts slide as before.
- **Only roofs.** Other steep ground is unchanged.
- **The game's "roof" tag isn't used.** The game puts it on anything that keeps the rain off, such as stone floors and walls.
