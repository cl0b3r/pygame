from dataclasses import dataclass

from config import LEVELS


@dataclass(frozen=True)
class Level:
    """The settings that make one level different from the others"""

    number: int  # 1 for the first level
    name: str
    background: str  # Image tiled behind the game
    scroll_speed: float  # Pixels per frame the background moves
    meteor_delay: int  # Milliseconds between meteors at the start of the level
    min_meteor_delay: int  # The delay never goes below this, however high the score is
    meteor_speed: tuple  # (slowest, fastest) fall speed in pixels per frame
    enemy_image: str
    enemy_delay: int  # Milliseconds between enemy ships
    max_enemies: int  # Enemy ships on screen at the same time
    enemy_health: int  # Laser hits needed to destroy a ship
    enemy_shot_delay: int  # Milliseconds between the shots of a ship
    enemy_shot_speed: int  # Pixels per frame of the enemy bolts
    aimed_shots: bool  # True: ships aim at the nearest player. False: they shoot straight down


def get_level(number):
    """Return the Level with the given number (1 to the number of levels)"""
    return Level(number=number, **LEVELS[number - 1])
