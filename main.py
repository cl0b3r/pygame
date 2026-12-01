import pygame
from config import *
from player import Player
from world import World
from scores import top_scores, save_score
from background import Background
from sounds import SoundManager
from level import get_level
from menu import LevelMenu
from progress import load_unlocked_level, unlock_level
from hud import draw_player_selection, draw_hud, draw_pause, draw_end_screen

# Screens of the game
MENU = "menu"  # Level selection
PLAYER_SELECTION = "players"  # Number of players
GAME = "game"  # Playing, paused or finished

# Initialize Pygame
pygame.mixer.pre_init(buffer=512)  # Small audio buffer so the effects play without delay
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(WINDOW_TITLE)
clock = pygame.time.Clock()
sounds = SoundManager()
menu = LevelMenu(load_unlocked_level())  # Starts on the newest unlocked level


def menu_background():
    """Backdrop of the menu screen"""
    return Background(MENU_BACKGROUND, MENU_SCROLL_SPEED)


def level_background(level):
    """Backdrop of a level: each one has its own picture and speed"""
    return Background(level.background, level.scroll_speed)


# Create the two player objects
player = Player(*PLAYER_START)
player2 = Player(*PLAYER2_START, PLAYER_COLOR2, PLAYER2_SPEED, PLAYER2_IMAGE,
                 PLAYER2_SHOOT_KEYS, PLAYER2_LASER_IMAGE)

current_screen = MENU  # The game starts on the level menu
level = get_level(menu.selected)  # Level chosen in the menu
background = menu_background()
world = None  # The game being played, created once the number of players is chosen

best_scores = top_scores()  # Top scores read from scores.txt when the game starts
high_score = best_scores[0][1] if best_scores else 0  # Best score ever saved (kept across restarts)
finished = False  # True once the game is over or the level has been completed
completed = False  # True if it finished because the players survived the whole level
paused = False  # Initialize the pause state
entering_name = False  # True while the player types their name after a game ends
player_name = ""  # Name being typed

# GAME LOOP
running = True
while running:
    dt = clock.tick(FPS)  # Milliseconds since the previous frame

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type != pygame.KEYDOWN:
            continue  # Apart from closing the window, only key presses matter

        # Level menu
        elif current_screen == MENU:
            chosen_level = menu.handle_key(event)
            if chosen_level:
                level = get_level(chosen_level)
                background = level_background(level)
                current_screen = PLAYER_SELECTION

        # Player count selection: 1 or 2 start the game, ESC goes back to the menu
        elif current_screen == PLAYER_SELECTION:
            if event.unicode in ("1", "2"):
                players = [player, player2] if event.unicode == "2" else [player]
                world = World(players, level, sounds)
                finished = completed = paused = False
                current_screen = GAME
            elif event.key == pygame.K_ESCAPE:
                background = menu_background()
                current_screen = MENU

        # Name entry after a game ends: letters build the name, BACKSPACE deletes, ENTER saves
        elif entering_name:
            if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                save_score(player_name.strip() or DEFAULT_PLAYER_NAME, world.score)
                best_scores = top_scores()  # Reload so the new score appears in the ranking
                entering_name = False
            elif event.key == pygame.K_BACKSPACE:
                player_name = player_name[:-1]
            elif event.unicode.isprintable() and event.unicode not in ("", ";") and len(player_name) < MAX_NAME_LENGTH:
                player_name += event.unicode  # ";" is not allowed because it separates name and score in the file

        # M returns to the menu from the pause or the end screen
        elif event.key == pygame.K_m and (paused or finished):
            if completed:
                menu.selected = min(level.number + 1, len(LEVELS))  # Highlight the level just unlocked
            menu.warning = ""
            background = menu_background()
            current_screen = MENU

        # End screen options
        elif finished:
            # Next level with N, only after completing a level that is not the last one
            if event.key == pygame.K_n and completed and level.number < len(LEVELS):
                level = get_level(level.number + 1)
                menu.selected = level.number
                background = level_background(level)
                world = World(world.players, level, sounds)
                finished = completed = False
            # Restart with R: choose the number of players again and replay the level
            elif event.key == pygame.K_r:
                current_screen = PLAYER_SELECTION

        # Toggle pause with ESC
        elif event.key == pygame.K_ESCAPE:
            paused = not paused

        # Change player 1 speed with + and - (KEYDOWN fires once per press)
        elif not paused:
            if event.key in (pygame.K_PLUS, pygame.K_KP_PLUS) or event.unicode == "+":
                player.change_speed(PLAYER_SPEED_STEP)
            elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS) or event.unicode == "-":
                player.change_speed(-PLAYER_SPEED_STEP)

    # Advance the game only while playing
    if current_screen == GAME and not finished and not paused:
        world.update(dt)
        high_score = max(high_score, world.score)  # Update the record if it was beaten
        if world.is_lost() or world.is_completed():
            finished = True
            completed = world.is_completed()
            if completed:
                menu.unlocked = unlock_level(level.number + 1)  # Saved at once, before asking for the name
            entering_name = True  # Ask for the player's name before showing the options
            player_name = ""

    # The backdrop keeps moving on every screen, but freezes on pause
    if current_screen != GAME or not paused:
        background.update()

    # Draw the frame
    background.draw(screen)  # Space backdrop, drawn first so everything else goes on top
    if current_screen == MENU:
        menu.draw(screen, best_scores)
    elif current_screen == PLAYER_SELECTION:
        draw_player_selection(screen, level)
    else:
        world.draw(screen)
        draw_hud(screen, world, high_score)
        if finished:
            draw_end_screen(screen, completed, level, world.score, entering_name, player_name)
        if paused:
            draw_pause(screen)
    pygame.display.flip()

# Quit Pygame
pygame.quit()
