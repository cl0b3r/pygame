import random

import pygame

from config import *
from assets import load_image


class Background:
    """The moving space backdrop: a tiled picture plus layers of stars scrolling downwards"""

    def __init__(self, image_name=BACKGROUND_IMAGE, scroll_speed=BACKGROUND_SCROLL_SPEED):
        tile = load_image(image_name)
        self.tile_height = tile.get_height()
        self.scroll_speed = scroll_speed  # Pixels per frame of the tiled picture
        self.offset = 0.0  # How far the picture has moved down, from 0 to tile_height

        # The tiles are pasted once on a surface one tile taller than the window.
        # Moving that surface down never leaves an empty gap at the top.
        self.surface = pygame.Surface((WIDTH, HEIGHT + self.tile_height))
        for x in range(0, WIDTH, tile.get_width()):
            for y in range(0, HEIGHT + self.tile_height, self.tile_height):
                self.surface.blit(tile, (x, y))

        # Parallax: several layers of stars. Nearer layers are bigger and faster, which gives depth.
        # Each star is [x, y, speed, image]
        self.stars = []
        for count, speed_factor, width, image_name in STAR_LAYERS:
            image = load_image(image_name, width)
            for _ in range(count):
                self.stars.append([random.uniform(0, WIDTH), random.uniform(0, HEIGHT),
                                   scroll_speed * speed_factor, image])

    def update(self):
        """Scroll the picture and the stars one frame"""
        # The modulo (%) jumps back to 0 after a whole tile, where the picture looks exactly the same
        self.offset = (self.offset + self.scroll_speed) % self.tile_height
        for star in self.stars:
            star[1] += star[2]
            if star[1] > HEIGHT:  # A star that leaves at the bottom appears again at the top
                star[0] = random.uniform(0, WIDTH)
                star[1] -= HEIGHT + star[3].get_height()  # Just above the screen

    def draw(self, surface):
        """Draw the backdrop, covering everything drawn in the previous frame"""
        surface.blit(self.surface, (0, int(self.offset) - self.tile_height))
        for x, y, _speed, image in self.stars:
            surface.blit(image, (int(x), int(y)))
