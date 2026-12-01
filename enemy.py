import pygame
import random

from config import *
from assets import load_image
from laser import Laser


class Enemy:
    """An enemy ship that comes down from the top, patrols from side to side and shoots"""

    def __init__(self, level, now):
        """Create a ship just above the screen with the level's settings. now is the game time in ms"""
        self.level = level
        self.image = load_image(level.enemy_image, ENEMY_WIDTH)
        self.mask = pygame.mask.from_surface(self.image)
        x = random.randint(0, WIDTH - self.image.get_width())
        self.rect = self.image.get_rect(bottomleft=(x, 0))
        self.patrol_y = random.randint(ENEMY_MIN_Y, ENEMY_MAX_Y)  # Height where it stops going down
        self.direction = random.choice((-1, 1))  # -1 moves left, 1 moves right
        self.health = level.enemy_health  # Laser hits it can take
        self.next_shot_time = now + level.enemy_shot_delay

    def move(self):
        """Go down to the patrol height while moving from one side of the screen to the other"""
        if self.rect.top < self.patrol_y:
            self.rect.y += ENEMY_SPEED
        self.rect.x += self.direction * ENEMY_SPEED
        if self.rect.left <= 0:
            self.direction = 1
        elif self.rect.right >= WIDTH:
            self.direction = -1

    def try_shoot(self, now, target=None):
        """Return a new Laser if the weapon is ready, otherwise None.

        In levels with aimed shots the bolt flies towards target (a rect); otherwise straight down.
        """
        # The ship does not shoot while it is still outside the screen
        if now < self.next_shot_time or self.rect.top < 0:
            return None
        self.next_shot_time = now + self.level.enemy_shot_delay
        velocity = pygame.math.Vector2(0, self.level.enemy_shot_speed)
        if self.level.aimed_shots and target and target.centery > self.rect.bottom:
            direction = pygame.math.Vector2(target.centerx - self.rect.centerx, target.centery - self.rect.bottom)
            velocity = direction.normalize() * self.level.enemy_shot_speed  # Same speed, new direction
        return Laser(ENEMY_LASER_IMAGE, self.rect.centerx, self.rect.bottom, velocity.y, velocity.x)

    def take_hit(self):
        """Receive a laser hit. Returns True if the ship has been destroyed"""
        self.health -= 1
        return self.health <= 0

    def draw(self, surface):
        """Draw the ship on the given surface"""
        surface.blit(self.image, self.rect)
