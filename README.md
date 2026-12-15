[![CI](https://img.shields.io/github/actions/workflow/status/javidahmed64592/valheim-nosliponroof/ci.yml?branch=main&style=flat-square&label=CI&logo=github)](https://github.com/javidahmed64592/valheim-nosliponroof/actions/workflows/ci.yml)
[![Package](https://img.shields.io/github/actions/workflow/status/javidahmed64592/valheim-nosliponroof/package.yml?branch=main&style=flat-square&label=Package&logo=github)](https://github.com/javidahmed64592/valheim-nosliponroof/actions/workflows/package.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

# NoSlipOnRoof

Stop sliding off steep roofs.

![Standing on Roof](https://github.com/javidahmed64592/Valheim-NoSlipOnRoof/raw/main/images/game_screenshot_1.png)

In vanilla you slide down anything steeper than 38 degrees, so you can stand on a 26 degree roof but slip off 45 and 67 degree ones while building.
With this mod you keep your footing on every roof piece, whatever its angle, and can walk up and down it.
This includes roofs that are already in the world, like the steep roofs of fuling huts and towers.

When you stop on a roof you stay where you are, even on the steepest 67 degree pieces, the same way the game holds you in place on a ship.

## Configuration

The settings are in `BepInEx/config/javidahmed64592.nosliponroof.cfg`.
The only one, `DisabledFeatures` under `[Debug]`, is for testing: it turns parts of the mod off by name. Leave it empty to play normally. It takes effect when the game restarts.

## Compatibility

- Other mods that change sliding or how the player moves on slopes may conflict with this mod.
- If a game update breaks part of the mod, that part turns off on its own and the log says which one; the rest keeps working.
- This mod has not been tested with a gamepad, only with keyboard and mouse.

## Uninstalling

Nothing is saved to your world or character, so the mod can be removed at any time.

## License

This project is licensed under the MIT License - see the [LICENSE](https://github.com/javidahmed64592/Valheim-NoSlipOnRoof/blob/main/LICENSE) file for details.
