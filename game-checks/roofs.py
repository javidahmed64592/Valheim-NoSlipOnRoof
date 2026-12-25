"""Standing and walking on steep roofs.

    devharness --profile Dev check game-checks/roofs.py --use bin/Release/NoSlipOnRoof.dll
"""

import math
import time

MODS = ["NoSlipOnRoof"]

# Flat, open ground in the test world.
SITE = (-283, 283)
ROOFS = ("wood_roof_45", "darkwood_roof_45", "darkwood_roof_67", "piece_grausten_roof_45")
# Without the mod the character slides off a roof within a second. With it, it stays within a few centimetres.
STAYS = 0.1


def before_each(game):
    """Start at noon on open ground, unnoticed, without the roofs of an earlier check."""
    game.console("tod 0.5")
    game.console("env Clear")
    game.cheat("god", True)
    game.cheat("ghost", True)
    if math.dist(game.state()["position"][::2], SITE) > 50:
        game.console(f"goto {SITE[0]} {SITE[1]}")
        game.wait_until(lambda: arrived(game), "the character to arrive", timeout=60)
    for roof in ROOFS:
        for left in game.find(roof, radius=30):
            game.remove(left)
    game.move([SITE[0], 600, SITE[1]])


def arrived(game):
    """Whether the character is standing still at the site, after the teleport."""
    before = game.state()["position"]
    time.sleep(0.5)
    after = game.state()["position"]
    return math.dist(after[::2], SITE) < 5 and math.dist(before, after) < 0.01 and after[1] > 31


def stand_on(game, roof):
    """Put a roof on the ground and the character on the middle of it. Returns how high the ground is there."""
    x, z = SITE[0] + 4, SITE[1]
    game.move([x, 600, z])
    time.sleep(0.5)
    ground = game.state()["position"][1]
    # Its middle above the grass, its lower edge in the ground, which holds it up.
    game.spawn(roof, position=[x, ground + 0.5, z])
    time.sleep(0.5)
    game.move([x, ground + 6, z])
    time.sleep(1)
    return ground


def check_standing_still(game):
    """The character stays where it stands on 45 and 67 degree roofs."""
    for roof in ROOFS:
        ground = stand_on(game, roof)
        before = game.state()["position"]
        game.expect(before[1] > ground + 0.3, f"the character to be on {roof}, not beside it")
        time.sleep(4)
        moved = math.dist(before, game.state()["position"])
        game.expect(moved < STAYS, f"the character to stay on {roof}; it moved {moved:.2f} m")
        for built in game.find(roof):
            game.remove(built)
