import pygame
from config import *
from player import Player
from world import World
from scores import top_scores, save_score
from background import Background
from sounds import SoundManager
from level import get_level
from hud import draw_player_selection, draw_hud, draw_pause, draw_end_screen

# Initialize Pygame
pygame.mixer.pre_init(buffer=512)  # Small audio buffer so the effects play without delay
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(WINDOW_TITLE)
clock = pygame.time.Clock()
sounds = SoundManager()

def start_level(number, players):
    """Create a new game of the given level, with its own backdrop"""
    new_level = get_level(number)
    new_background = Background(new_level.background, new_level.scroll_speed)  # Each level has its own backdrop
    return new_level, new_background, World(players, new_level, sounds)


# Create the two player objects
player = Player(*PLAYER_START)
player2 = Player(*PLAYER2_START, PLAYER_COLOR2, PLAYER2_SPEED, PLAYER2_IMAGE,
                 PLAYER2_SHOOT_KEYS, PLAYER2_LASER_IMAGE)

selecting_players = True  # The game starts on the player count selection screen
level = get_level(1)  # Level that will be played
background = Background(level.background, level.scroll_speed)  # Each level has its own backdrop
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
        # Player count selection screen: 1 or 2 start the game, L changes the level
        elif selecting_players:
            if event.type == pygame.KEYDOWN and event.unicode in ("1", "2"):
                players = [player, player2] if event.unicode == "2" else [player]
                level, background, world = start_level(level.number, players)
                selecting_players = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_l:
                level = get_level(level.number % len(LEVELS) + 1)  # After the last level comes the first
                background = Background(level.background, level.scroll_speed)
        # Name entry after a game ends: letters build the name, BACKSPACE deletes, ENTER saves
        elif entering_name:
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    save_score(player_name.strip() or DEFAULT_PLAYER_NAME, world.score)
                    best_scores = top_scores()  # Reload so the new score appears in the ranking
                    entering_name = False
                elif event.key == pygame.K_BACKSPACE:
                    player_name = player_name[:-1]
                elif event.unicode.isprintable() and event.unicode not in ("", ";") and len(player_name) < MAX_NAME_LENGTH:
                    player_name += event.unicode  # ";" is not allowed because it separates name and score in the file
        # Toggle pause with ESC (only while the game is still running)
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE and not finished:
            paused = not paused
        # Change player 1 speed with + and - (KEYDOWN fires once per press)
        elif event.type == pygame.KEYDOWN and not finished and not paused:
            if event.key in (pygame.K_PLUS, pygame.K_KP_PLUS) or event.unicode == "+":
                player.change_speed(PLAYER_SPEED_STEP)
            elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS) or event.unicode == "-":
                player.change_speed(-PLAYER_SPEED_STEP)
        # Next level with N, only after completing a level that is not the last one
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_n and completed and level.number < len(LEVELS):
            level, background, world = start_level(level.number + 1, world.players)
            finished = completed = False
        # Restart with R after the game ends: go back to the player count selection screen
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_r and finished:
            finished = completed = False
            selecting_players = True  # A new World is created when the player count is chosen

    # Advance the game only while playing
    if not selecting_players and not finished and not paused:
        world.update(dt)
        high_score = max(high_score, world.score)  # Update the record if it was beaten
        if world.is_lost() or world.is_completed():
            finished = True
            completed = world.is_completed()
            entering_name = True  # Ask for the player's name before showing the options
            player_name = ""

    if not paused:
        background.update()  # The backdrop keeps moving on every screen, but freezes on pause

    # Draw the frame
    background.draw(screen)  # Space backdrop, drawn first so everything else goes on top
    if selecting_players:
        draw_player_selection(screen, best_scores, level)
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
