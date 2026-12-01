import math
import random

import pygame

from config import *
from assets import load_image


class Explosion:
    """A short burst shown where something is destroyed: a central flash and sparks flying out"""

    def __init__(self, center, size, now):
        """Create the explosion at center. size is the width of the destroyed object"""
        self.created_at = now
        self.center = center
        flash_width = max(EXPLOSION_MIN_SIZE, size)
        self.flash_image = load_image(random.choice(EXPLOSION_FLASH_IMAGES), flash_width)
        self.sparks = []  # Each spark is [position, velocity, image]
        for _ in range(EXPLOSION_SPARKS):
            angle = random.uniform(0, 2 * math.pi)  # Random direction
            speed = random.uniform(1, 4)
            velocity = pygame.math.Vector2(math.cos(angle) * speed, math.sin(angle) * speed)
            width = random.randint(EXPLOSION_MIN_SIZE // 2, max(EXPLOSION_MIN_SIZE, size // 3))
            image = load_image(random.choice(EXPLOSION_SPARK_IMAGES), width)
            self.sparks.append([pygame.math.Vector2(center), velocity, image])

    def update(self):
        """Move every spark one frame away from the center"""
        for spark in self.sparks:
            spark[0] += spark[1]

    def is_finished(self, now):
        """Return True once the explosion has lasted its whole duration"""
        return now - self.created_at >= EXPLOSION_DURATION

    def draw(self, surface, now):
        """Draw the flash and the sparks, shrinking as the explosion gets older"""
        remaining = max(0, 1 - (now - self.created_at) / EXPLOSION_DURATION)  # From 1 down to 0
        self.draw_shrunk(surface, self.flash_image, self.center, remaining)
        for position, _velocity, image in self.sparks:
            self.draw_shrunk(surface, image, position, remaining)

    def draw_shrunk(self, surface, image, center, scale):
        """Draw an image centered at center, resized by scale (1 is its normal size)"""
        width = round(image.get_width() * scale)
        height = round(image.get_height() * scale)
        if width < 1 or height < 1:
            return  # Too small to be seen
        small = pygame.transform.smoothscale(image, (width, height))
        surface.blit(small, small.get_rect(center=(round(center[0]), round(center[1]))))
