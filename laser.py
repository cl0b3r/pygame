import pygame

from config import *
from assets import load_image


class Laser:
    """A laser bolt that flies in a straight vertical line"""

    def __init__(self, image_name, x, y, speed):
        """Create the bolt centered at (x, y). A negative speed goes up, a positive one goes down"""
        self.image = load_image(image_name, LASER_WIDTH)
        if speed > 0:
            self.image = pygame.transform.flip(self.image, False, True)  # Point it downwards
        self.rect = self.image.get_rect(center=(x, y))
        self.mask = pygame.mask.from_surface(self.image)
        self.speed = speed

    def move(self):
        """Advance the bolt one frame"""
        self.rect.y += self.speed

    def is_off_screen(self):
        """Check if the bolt has left the screen through the top or the bottom"""
        return self.rect.bottom < 0 or self.rect.top > HEIGHT

    def draw(self, surface):
        """Draw the bolt on the given surface"""
        surface.blit(self.image, self.rect)
