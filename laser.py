import math

import pygame

from config import *
from assets import load_image


class Laser:
    """A laser bolt that flies in a straight line"""

    def __init__(self, image_name, x, y, speed_y, speed_x=0):
        """Create the bolt centered at (x, y). A negative speed_y goes up, a positive one goes down"""
        self.image = load_image(image_name, LASER_WIDTH)
        if speed_y > 0:
            self.image = pygame.transform.flip(self.image, False, True)  # Point it downwards
            if speed_x:
                # Tilt the picture to match the direction of an aimed shot
                self.image = pygame.transform.rotate(self.image, math.degrees(math.atan2(speed_x, speed_y)))
        self.position = pygame.math.Vector2(x, y)  # Center with decimals, so slanted shots are exact
        self.velocity = pygame.math.Vector2(speed_x, speed_y)
        self.rect = self.image.get_rect(center=(x, y))
        self.mask = pygame.mask.from_surface(self.image)

    def move(self):
        """Advance the bolt one frame"""
        self.position += self.velocity
        self.rect.center = (round(self.position.x), round(self.position.y))

    def is_off_screen(self):
        """Check if the bolt has left the screen through any side"""
        return not self.rect.colliderect((0, 0, WIDTH, HEIGHT))

    def draw(self, surface):
        """Draw the bolt on the given surface"""
        surface.blit(self.image, self.rect)
