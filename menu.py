import pygame

from config import *
from level import get_level
from assets import load_image
from hud import draw_centered_text, draw_ranking


class LevelMenu:
    """The first screen of the game, where the level to play is chosen"""

    def __init__(self, unlocked):
        self.unlocked = unlocked  # Highest level that can be played
        self.selected = unlocked  # Number of the highlighted level
        self.warning = ""  # Message shown after trying to play a locked level

    def is_unlocked(self, number):
        """Return True if the level can be played"""
        return number <= self.unlocked

    def handle_key(self, event):
        """React to a key press. Returns the chosen level number when ENTER is pressed on an
        unlocked level, otherwise None"""
        if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
            if self.is_unlocked(self.selected):
                return self.selected
            self.warning = f"Complete level {self.selected - 1} to unlock level {self.selected}"
            return None

        if event.key in (pygame.K_UP, pygame.K_w):
            self.selected = (self.selected - 2) % len(LEVELS) + 1  # From the first it jumps to the last
        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self.selected = self.selected % len(LEVELS) + 1  # From the last it jumps to the first
        elif event.unicode.isdecimal() and 1 <= int(event.unicode) <= len(LEVELS):
            self.selected = int(event.unicode)
        self.warning = ""
        return None

    def draw(self, surface, best_scores):
        """Draw the title, one box per level and the ranking"""
        draw_centered_text(surface, WINDOW_TITLE.upper(), 35, BIG_FONT_SIZE, TITLE_COLOR)
        draw_centered_text(surface, "Select a level", 95)
        for number in range(1, len(LEVELS) + 1):
            self.draw_level_box(surface, number)
        draw_centered_text(surface, self.warning, 358, SMALL_FONT_SIZE, MENU_WARNING_COLOR)
        draw_ranking(surface, best_scores, 385)
        draw_centered_text(surface, "UP / DOWN or 1-4 to choose, ENTER to play", 560, SMALL_FONT_SIZE, HINT_COLOR)

    def draw_level_box(self, surface, number):
        """Draw the button of one level. A ship points at the selected one"""
        width, height = MENU_BOX_SIZE
        box = pygame.Rect((WIDTH - width) // 2, MENU_BOX_TOP + (number - 1) * (height + 10), width, height)
        selected = number == self.selected
        unlocked = self.is_unlocked(number)
        if not unlocked:
            image_name = MENU_LOCKED_IMAGE
        elif selected:
            image_name = MENU_SELECTED_IMAGE
        else:
            image_name = MENU_BOX_IMAGE
        surface.blit(pygame.transform.smoothscale(load_image(image_name), box.size), box)

        label = f"Level {number}: {get_level(number).name}"
        if not unlocked:
            label += "  (LOCKED)"
            icon = load_image(MENU_LOCKED_ICON)
            surface.blit(icon, icon.get_rect(center=(box.left + 28, box.centery)))
        draw_centered_text(surface, label, box.y + 12, color=MENU_BOX_TEXT_COLOR if unlocked else MENU_LOCKED_COLOR)
        if selected:
            pointer = pygame.transform.rotate(load_image(MENU_POINTER_IMAGE), -90)  # Nose to the right
            surface.blit(pointer, pointer.get_rect(midright=(box.left - 12, box.centery)))
