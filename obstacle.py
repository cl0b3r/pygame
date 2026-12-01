import pygame
import random

from config import *
from assets import load_image

class Obstacle:
    """A spinning meteor that the player must avoid or destroy"""

    def __init__(self, tier=None, center=None, velocity=None, speed_range=(2, 7)):
        """Create a meteor.

        Without tier, center and velocity it is a new meteor of a random tier that appears above the
        screen and falls at a random speed inside speed_range.
        The fragments of a broken meteor receive their tier, center and velocity (x, y).
        """
        if tier is None:
            tier = random.choices(list(METEOR_SPAWN_WEIGHTS), weights=list(METEOR_SPAWN_WEIGHTS.values()))[0]
        self.tier = tier  # "big", "medium" or "small"
        settings = METEOR_TIERS[tier]
        size = random.randint(*settings["size"])  # Random width in pixels inside the tier's range
        image_name = random.choice(settings["images"])  # Random meteor picture
        # The picture without rotation. Every frame is rotated from it, so quality is never lost
        self.original_image = load_image(image_name, size)
        self.angle = random.uniform(0, 360)  # Current rotation in degrees
        # Degrees added every frame; the sign decides the spinning direction
        self.rotation_speed = random.choice((-1, 1)) * random.uniform(METEOR_MIN_SPIN, METEOR_MAX_SPIN)

        if velocity is None:
            velocity = (0, random.randint(*speed_range))  # New meteors fall straight down at a random speed
        self.velocity = pygame.math.Vector2(velocity)
        if center is None:
            center = (random.randint(0, WIDTH - size) + size / 2, -size)  # Start just above the screen
        self.center = pygame.math.Vector2(center)
        self.rotate()

    def rotate(self):
        """Rebuild the image, rect and mask for the current angle, keeping the same center"""
        self.image = pygame.transform.rotozoom(self.original_image, self.angle, 1)
        # A rotated picture has a different size, so the rect is created again around the center
        self.rect = self.image.get_rect(center=(round(self.center.x), round(self.center.y)))
        self.mask = pygame.mask.from_surface(self.image)  # Opaque pixels, for precise collisions

    def move(self):
        """Move the meteor one frame while it spins"""
        self.center += self.velocity
        self.angle = (self.angle + self.rotation_speed) % 360
        self.rotate()
        # Fragments bounce off the side walls so they stay on screen
        if (self.rect.left < 0 and self.velocity.x < 0) or (self.rect.right > WIDTH and self.velocity.x > 0):
            self.velocity.x = -self.velocity.x

    def split(self):
        """Return the fragments left after being shot: two smaller meteors, or none for the smallest tier"""
        smaller_tier = METEOR_TIERS[self.tier]["splits_into"]
        if smaller_tier is None:
            return []
        fragments = []
        for direction in (-1, 1):  # One fragment flies to the left and the other to the right
            speed_x = direction * random.uniform(*FRAGMENT_SIDE_SPEED)
            speed_y = max(FRAGMENT_MIN_FALL_SPEED, self.velocity.y + random.uniform(-1, 1))
            center = (self.center.x + direction * self.rect.width / 4, self.center.y)
            fragments.append(Obstacle(smaller_tier, center, (speed_x, speed_y)))
        return fragments

    def points(self):
        """Points awarded for destroying this meteor"""
        return METEOR_TIERS[self.tier]["points"]

    def is_off_screen(self):
        """Check if the obstacle has moved off the screen"""
        return self.rect.top > HEIGHT

    def draw(self, surface):
        """Draw the meteor image on the given surface"""
        surface.blit(self.image, self.rect)
