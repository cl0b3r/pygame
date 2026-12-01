"""Texts drawn on top of the game: start screen, score board, pause and game over."""
import pygame

from config import *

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


def draw_ranking(surface, best_scores, y):
    """Draw the best saved scores, from highest to lowest"""
    draw_centered_text(surface, f"TOP {TOP_SCORES_COUNT}", y, color=TITLE_COLOR)
    if not best_scores:
        draw_centered_text(surface, "No scores yet", y + 36, SMALL_FONT_SIZE, HINT_COLOR)
    for position, (name, score) in enumerate(best_scores, start=1):
        draw_centered_text(surface, f"{position}. {name}  {score}", y + 8 + position * 26, SMALL_FONT_SIZE)


def draw_player_selection(surface, best_scores, level):
    """Screen where the number of players is chosen"""
    draw_centered_text(surface, f"Level {level.number}: {level.name}", 90, color=TITLE_COLOR)
    draw_centered_text(surface, "Press L to change level", 122, SMALL_FONT_SIZE, HINT_COLOR)
    draw_centered_text(surface, "Number of players?", 170)
    draw_centered_text(surface, "Press 1 or 2", 210)
    draw_ranking(surface, best_scores, 280)
    draw_centered_text(surface, "P1: arrows to move, SPACE to shoot", 490, SMALL_FONT_SIZE, HINT_COLOR)
    draw_centered_text(surface, "P2: WASD to move, LEFT SHIFT to shoot", 520, SMALL_FONT_SIZE, HINT_COLOR)


def draw_hud(surface, world, high_score):
    """Score, time, speed and lives shown while playing"""
    draw_text(surface, f"Score: {world.score}    High Score: {high_score}", (10, 10))
    draw_text(surface, f"Time: {world.survival_seconds()}s", (10, 40))
    draw_text(surface, f"Speed: {world.players[0].current_speed()}", (10, 70))
    draw_right_text(surface, f"Level {world.level.number}: {world.level.name}", 10)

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
    draw_centered_text(surface, "PAUSE", HEIGHT // 2 - 12)


def draw_game_over(surface, entering_name, player_name):
    """Game over message, with the name input box or the restart hint"""
    draw_centered_text(surface, "Game Over", HEIGHT // 2 - 12, color=GAME_OVER_COLOR)
    if entering_name:
        # Name input box with a blinking cursor
        cursor = "_" if (pygame.time.get_ticks() // 500) % 2 == 0 else " "
        draw_centered_text(surface, f"Enter your name: {player_name}{cursor}", HEIGHT // 2 + 25)
        draw_centered_text(surface, "Press ENTER to save", HEIGHT // 2 + 65, SMALL_FONT_SIZE, HINT_COLOR)
    else:
        draw_centered_text(surface, "Press R to restart", HEIGHT // 2 + 25)
