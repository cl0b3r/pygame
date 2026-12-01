import pygame

from config import *
from assets import load_image


class Background:
    """The space backdrop: one small picture repeated (tiled) over the whole window"""

    def __init__(self, image_name=BACKGROUND_IMAGE):
        tile = load_image(image_name)
        # The tiles are pasted once on a window-sized surface, so each frame needs a single blit
        self.surface = pygame.Surface((WIDTH, HEIGHT))
        for x in range(0, WIDTH, tile.get_width()):
            for y in range(0, HEIGHT, tile.get_height()):
                self.surface.blit(tile, (x, y))

    def draw(self, surface):
        """Draw the backdrop, covering everything drawn in the previous frame"""
        surface.blit(self.surface, (0, 0))
