"""Texts drawn on top of the game: player selection, score board, pause and end screen."""
import pygame

from config import *
from assets import load_image

_font_cache = {}


def get_font(size):
    """Return the default font in the given size, creating it only once"""
    if size not in _font_cache:
        _font_cache[size] = pygame.font.Font(None, size)
    return _font_cache[size]


def draw_text(surface, text, position, size=FONT_SIZE, color=TEXT_COLOR):
    """Draw a text with its top left corner at position. Returns the text width"""
    image = get_font(size).render(text, True, color)
    surface.blit(image, position)
    return image.get_width()


def draw_centered_text(surface, text, y, size=FONT_SIZE, color=TEXT_COLOR):
    """Draw a text horizontally centered, with its top at height y"""
    image = get_font(size).render(text, True, color)
    surface.blit(image, (WIDTH // 2 - image.get_width() // 2, y))


def draw_right_text(surface, text, y, size=FONT_SIZE, color=TEXT_COLOR):
    """Draw a text aligned to the right edge of the window"""
    image = get_font(size).render(text, True, color)
    surface.blit(image, (WIDTH - image.get_width() - 10, y))


def format_time(milliseconds):
    """Turn milliseconds into minutes:seconds, for example 90000 -> 1:30"""
    minutes, seconds = divmod(milliseconds // 1000, 60)
    return f"{minutes}:{seconds:02d}"


def draw_ranking(surface, best_scores, y):
    """Draw the best saved scores, from highest to lowest"""
    draw_centered_text(surface, f"TOP {TOP_SCORES_COUNT}", y, color=TITLE_COLOR)
    if not best_scores:
        draw_centered_text(surface, "No scores yet", y + 36, SMALL_FONT_SIZE, HINT_COLOR)
    for position, (name, score) in enumerate(best_scores, start=1):
        draw_centered_text(surface, f"{position}. {name}  {score}", y + 8 + position * 26, SMALL_FONT_SIZE)


def draw_player_selection(surface, level):
    """Screen where the number of players is chosen, after picking a level in the menu"""
    draw_centered_text(surface, f"Level {level.number}: {level.name}", 170, color=TITLE_COLOR)
    draw_centered_text(surface, "Number of players?", 240)
    draw_centered_text(surface, "Press 1 or 2", 280)
    draw_centered_text(surface, f"Survive {format_time(LEVEL_DURATION)} to complete the level", 350, SMALL_FONT_SIZE)
    draw_centered_text(surface, "P1: arrows to move, SPACE to shoot", 440, SMALL_FONT_SIZE, HINT_COLOR)
    draw_centered_text(surface, "P2: WASD to move, LEFT SHIFT to shoot", 470, SMALL_FONT_SIZE, HINT_COLOR)
    draw_centered_text(surface, "ESC: back to the menu", 530, SMALL_FONT_SIZE, HINT_COLOR)


def draw_progress_bar(surface, progress):
    """Bar under the level name that fills up as the end of the level gets closer"""
    laser = pygame.transform.rotate(load_image(PROGRESS_BAR_IMAGE), 90)  # Lying on its side
    full_bar = pygame.transform.smoothscale(laser, PROGRESS_BAR_SIZE)
    empty_bar = full_bar.copy()
    empty_bar.set_alpha(PROGRESS_BAR_EMPTY_ALPHA)  # Faded version shown as the background of the bar
    width, height = PROGRESS_BAR_SIZE
    position = (WIDTH - width - 10, 42)
    surface.blit(empty_bar, position)
    # The third argument draws only the left part of the full bar
    surface.blit(full_bar, position, (0, 0, round(width * progress), height))


def draw_hud(surface, world, high_score):
    """Score, time, speed and lives shown while playing"""
    draw_text(surface, f"Score: {world.score}    High Score: {high_score}", (10, 10))
    time_played = format_time(min(world.time, LEVEL_DURATION))
    draw_text(surface, f"Time: {time_played} / {format_time(LEVEL_DURATION)}", (10, 40))
    draw_text(surface, f"Speed: {world.players[0].current_speed()}", (10, 70))
    draw_right_text(surface, f"Level {world.level.number}: {world.level.name}", 10)

    draw_progress_bar(surface, world.progress())

    # Lives of each player in the player's color, followed by the seconds left of each active effect
    y = 100
    for index, player in enumerate(world.players, start=1):
        lives_width = draw_text(surface, f"P{index} Lives: {player.lives}", (10, y), color=player.color)
        effects = []
        if player.speed_boost:
            effects.append(f"SPEED {(player.speed_boost_until - world.time) // 1000 + 1}s")
        if player.has_shield(world.time):
            effects.append(f"SHIELD {(player.shield_until - world.time) // 1000 + 1}s")
        if effects:
            draw_text(surface, "  ".join(effects), (lives_width + 25, y + 4), SMALL_FONT_SIZE, player.color)
        y += 30


def draw_pause(surface):
    """Message shown while the game is paused"""
    draw_overlay(surface)
    draw_centered_text(surface, "PAUSE", HEIGHT // 2 - 50, BIG_FONT_SIZE)
    draw_centered_text(surface, "Press ESC to continue", HEIGHT // 2 + 20)
    draw_centered_text(surface, "Press M to return to the menu", HEIGHT // 2 + 60)


def draw_overlay(surface):
    """Darken the whole screen so the text on top is easy to read"""
    tile = load_image(OVERLAY_IMAGE).copy()  # A copy, so the cached picture stays opaque
    tile.set_alpha(OVERLAY_ALPHA)
    for x in range(0, WIDTH, tile.get_width()):
        for y in range(0, HEIGHT, tile.get_height()):
            surface.blit(tile, (x, y))


def draw_end_screen(surface, completed, level, score, entering_name, player_name):
    """Game over or level completed message, with the name input box or the options"""
    draw_overlay(surface)
    if completed:
        draw_centered_text(surface, f"Level {level.number} completed!", 200, BIG_FONT_SIZE, VICTORY_COLOR)
    else:
        draw_centered_text(surface, "Game Over", 200, BIG_FONT_SIZE, GAME_OVER_COLOR)
    draw_centered_text(surface, f"Score: {score}", 260)

    if entering_name:
        # Name input box with a blinking cursor
        cursor = "_" if (pygame.time.get_ticks() // 500) % 2 == 0 else " "
        draw_centered_text(surface, f"Enter your name: {player_name}{cursor}", 320)
        draw_centered_text(surface, "Press ENTER to save", 360, SMALL_FONT_SIZE, HINT_COLOR)
        return

    options = []
    if completed and level.number < len(LEVELS):
        options.append("Press N for the next level")
    elif completed:
        options.append("You have beaten the whole game!")
    options.append("Press R to restart")
    options.append("Press M to return to the menu")
    for index, option in enumerate(options):
        draw_centered_text(surface, option, 320 + index * 40)
