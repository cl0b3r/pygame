import pygame
import random

from config import *
from assets import load_image
from laser import Laser


class Enemy:
    """An enemy ship that comes down from the top, patrols from side to side and shoots"""

    def __init__(self, now):
        """Create a ship just above the screen. now is the current game time in milliseconds"""
        self.image = load_image(ENEMY_IMAGE, ENEMY_WIDTH)
        self.mask = pygame.mask.from_surface(self.image)
        x = random.randint(0, WIDTH - self.image.get_width())
        self.rect = self.image.get_rect(bottomleft=(x, 0))
        self.patrol_y = random.randint(ENEMY_MIN_Y, ENEMY_MAX_Y)  # Height where it stops going down
        self.direction = random.choice((-1, 1))  # -1 moves left, 1 moves right
        self.health = ENEMY_HEALTH  # Laser hits it can take
        self.next_shot_time = now + ENEMY_SHOT_DELAY

    def move(self):
        """Go down to the patrol height while moving from one side of the screen to the other"""
        if self.rect.top < self.patrol_y:
            self.rect.y += ENEMY_SPEED
        self.rect.x += self.direction * ENEMY_SPEED
        if self.rect.left <= 0:
            self.direction = 1
        elif self.rect.right >= WIDTH:
            self.direction = -1

    def try_shoot(self, now):
        """Return a new Laser going down if the weapon is ready, otherwise None"""
        # The ship does not shoot while it is still outside the screen
        if now < self.next_shot_time or self.rect.top < 0:
            return None
        self.next_shot_time = now + ENEMY_SHOT_DELAY
        return Laser(ENEMY_LASER_IMAGE, self.rect.centerx, self.rect.bottom, ENEMY_LASER_SPEED)

    def take_hit(self):
        """Receive a laser hit. Returns True if the ship has been destroyed"""
        self.health -= 1
        return self.health <= 0

    def draw(self, surface):
        """Draw the ship on the given surface"""
        surface.blit(self.image, self.rect)
