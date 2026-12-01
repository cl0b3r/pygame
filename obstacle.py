import pygame
import random

from config import *
from assets import load_image

class Obstacle:
    """A spinning meteor that the player must avoid or destroy"""

    def __init__(self):
        size = random.randint(OBSTACLE_MIN_SIZE, OBSTACLE_MAX_SIZE)  # Random width in pixels
        image_name = random.choice(METEOR_IMAGES)  # Random meteor picture
        # The picture without rotation. Every frame is rotated from it, so quality is never lost
        self.original_image = load_image(image_name, size)
        self.angle = random.uniform(0, 360)  # Current rotation in degrees
        # Degrees added every frame; the sign decides the spinning direction
        self.rotation_speed = random.choice((-1, 1)) * random.uniform(METEOR_MIN_SPIN, METEOR_MAX_SPIN)
        self.speed = random.randint(2, 7)  # Random speed for the obstacle
        x = random.randint(0, WIDTH - size) + size / 2
        self.center = pygame.math.Vector2(x, -size)  # Start just above the screen
        self.rotate()

    def rotate(self):
        """Rebuild the image, rect and mask for the current angle, keeping the same center"""
        self.image = pygame.transform.rotozoom(self.original_image, self.angle, 1)
        # A rotated picture has a different size, so the rect is created again around the center
        self.rect = self.image.get_rect(center=(round(self.center.x), round(self.center.y)))
        self.mask = pygame.mask.from_surface(self.image)  # Opaque pixels, for precise collisions

    def move(self):
        """Move the obstacle down the screen while it spins"""
        self.center.y += self.speed
        self.angle = (self.angle + self.rotation_speed) % 360
        self.rotate()

    def is_off_screen(self):
        """Check if the obstacle has moved off the screen"""
        return self.rect.top > HEIGHT

    def draw(self, surface):
        """Draw the meteor image on the given surface"""
        surface.blit(self.image, self.rect)
