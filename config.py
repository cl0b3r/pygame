import pygame

# Game constants
WIDTH = 800
HEIGHT = 600
FPS = 60
WINDOW_TITLE = "Space Invaders"
# Star layers drawn on top of the backdrop: (number of stars, speed factor, width in pixels, image)
STAR_LAYERS = [
    (30, 1.8, 7, "star1.png"),  # Far stars: small and slow
    (10, 3.5, 11, "star2.png"),  # Near stars: bigger and fast
]
PLAYER_COLOR = (60, 140, 255)  # Blue player
PLAYER_COLOR2 = (255, 140, 60)  # Orange player
PLAYER_SPEED = 6  # Speed of the player movement
PLAYER2_SPEED = 2  # Speed of the second player
PLAYER_START = (375, 530)  # Spawn point of player 1
PLAYER2_START = (100, 530)  # Spawn point of player 2
PLAYER_MIN_SPEED = 2  # Minimum speed reachable with the - key
PLAYER_MAX_SPEED = 12  # Maximum speed reachable with the + key
PLAYER_SPEED_STEP = 1  # Speed change per key press
PLAYER_LIVES = 3  # Lives each player starts with
INVULNERABILITY_TIME = 2000  # Milliseconds of invulnerability after being hit
BLINK_INTERVAL = 100  # Milliseconds between blinks while invulnerable
PLAYER_MAX_LIVES = 5  # Lives can never go above this value with power-ups

# Player sprites (Kenney Space Shooter Remastered, inside the assets folder)
PLAYER_IMAGE = "playerShip1_blue.png"  # Player 1 ship
PLAYER2_IMAGE = "playerShip1_orange.png"  # Player 2 ship
PLAYER_WIDTH = 60  # Width in pixels; the height keeps the image proportions

# Shooting
PLAYER_SHOOT_KEYS = (pygame.K_SPACE, pygame.K_RCTRL)  # Keys that fire player 1's laser
PLAYER2_SHOOT_KEYS = (pygame.K_LSHIFT, pygame.K_f)  # Keys that fire player 2's laser
SHOOT_DELAY = 300  # Milliseconds between two shots while the key is held
LASER_SPEED = 10  # Pixels per frame of the players' bolts
LASER_WIDTH = 6  # Width in pixels; the height keeps the image proportions
PLAYER_LASER_IMAGE = "laserBlue01.png"
PLAYER2_LASER_IMAGE = "laserGreen03.png"

# Enemy ships (settings shared by every level; the rest are in LEVELS)
ENEMY_WIDTH = 60
ENEMY_SPEED = 2  # Pixels per frame
ENEMY_MIN_Y = 60  # Highest patrol height
ENEMY_MAX_Y = 200  # Lowest patrol height
ENEMY_LASER_IMAGE = "laserRed01.png"
ENEMY_POINTS = 25  # Points for destroying an enemy ship

# Explosions
EXPLOSION_DURATION = 450  # Milliseconds
EXPLOSION_SPARKS = 8  # Sparks flying away from the center
EXPLOSION_MIN_SIZE = 14  # Smallest width in pixels of the flash
EXPLOSION_FLASH_IMAGES = ["laserRed08.png", "laserRed09.png"]  # Impact sprites
EXPLOSION_SPARK_IMAGES = ["laserRed10.png", "star1.png", "star2.png", "star3.png"]

# Sounds: name -> (file inside assets/, volume from 0 to 1)
SOUND_FILES = {
    "shot": ("sfx_laser1.ogg", 0.25),
    "explosion": ("sfx_zap.ogg", 0.4),
    "damage": ("sfx_shieldDown.ogg", 0.8),
    "enemy_shot": ("sfx_laser2.ogg", 0.15),
}
SOUND_CHANNELS = 32  # Sounds that can play at the same time

# Points
METEOR_DODGE_POINTS = 1  # A meteor leaves the screen without being shot
# Points for destroying a meteor depend on its size: see METEOR_TIERS

# Texts
FONT_SIZE = 36
SMALL_FONT_SIZE = 26
BIG_FONT_SIZE = 64
TEXT_COLOR = (255, 255, 255)
TITLE_COLOR = (255, 215, 0)  # Gold
HINT_COLOR = (200, 200, 200)
GAME_OVER_COLOR = (255, 0, 0)
VICTORY_COLOR = (80, 220, 120)
OVERLAY_IMAGE = "black.png"  # Tiled half transparent behind the pause and end screens
OVERLAY_ALPHA = 180  # Opacity of that veil (0 to 255)

# Power-ups
POWERUP_SPAWN_DELAY = 8000  # Milliseconds of game time between power-ups
POWERUP_SIZE = 30  # Width of the power-up in pixels
POWERUP_FALL_SPEED = 3  # Pixels per frame
POWERUP_DURATION = 5000  # Milliseconds that temporary effects (speed, shield) last
SPEED_BOOST_AMOUNT = 4  # Extra speed given by the speed power-up
SPEED_POWERUP_IMAGE = "powerupYellow_bolt.png"  # Image of the speed power-up
LIFE_POWERUP_IMAGE = "pill_green.png"  # Image of the extra life power-up
SHIELD_POWERUP_IMAGE = "powerupBlue_shield.png"  # Image of the shield power-up
SHIELD_IMAGE = "shield3.png"  # Bubble drawn around a protected ship
SHIELD_WIDTH = 86  # Width in pixels of the bubble

OBSTACLE_MIN_SIZE = 20  # Minimum obstacle size in pixels
OBSTACLE_MAX_SIZE = 70  # Maximum obstacle size in pixels

# Meteor tiers. A destroyed meteor splits into two of the "splits_into" tier
METEOR_TIERS = {
    "big": {
        "size": (52, OBSTACLE_MAX_SIZE),  # Range of widths in pixels
        "points": 5,
        "splits_into": "medium",
        "images": ["meteorBrown_big1.png", "meteorBrown_big2.png", "meteorBrown_big3.png",
                   "meteorGrey_big1.png", "meteorGrey_big2.png", "meteorGrey_big3.png"],
    },
    "medium": {
        "size": (34, 48),
        "points": 7,
        "splits_into": "small",
        "images": ["meteorBrown_med1.png", "meteorBrown_med3.png",
                   "meteorGrey_med1.png", "meteorGrey_med2.png"],
    },
    "small": {
        "size": (OBSTACLE_MIN_SIZE, 30),
        "points": 10,  # Small meteors are harder to hit
        "splits_into": None,  # The smallest ones simply explode
        "images": ["meteorBrown_small1.png", "meteorBrown_small2.png",
                   "meteorGrey_small1.png", "meteorGrey_small2.png"],
    },
}
# How often each tier appears from the top of the screen (higher number = more frequent)
METEOR_SPAWN_WEIGHTS = {"big": 5, "medium": 3, "small": 2}
FRAGMENT_SIDE_SPEED = (1.0, 2.5)  # Range of horizontal speed of the fragments (pixels per frame)
FRAGMENT_MIN_FALL_SPEED = 1.5  # Fragments always fall at least this fast

METEOR_MIN_SPIN = 0.5  # Minimum rotation in degrees per frame
METEOR_MAX_SPIN = 3  # Maximum rotation in degrees per frame

# Increasing difficulty
POINTS_PER_DIFFICULTY_LEVEL = 50  # Every this many points the spawn rate increases
SPAWN_DELAY_DECREASE = 50  # Milliseconds removed from the spawn delay per level

# Levels, from the easiest to the hardest. The meaning of each key is explained in level.py
LEVELS = [
    {
        "name": "Asteroid Belt", "background": "blue.png", "scroll_speed": 1.0,
        "meteor_delay": 950, "min_meteor_delay": 650, "meteor_speed": (2, 4),
        "enemy_image": "enemyGreen1.png", "enemy_delay": 15000, "max_enemies": 1,
        "enemy_health": 2, "enemy_shot_delay": 2400, "enemy_shot_speed": 5, "aimed_shots": False,
    },
    {
        "name": "Enemy Territory", "background": "darkPurple.png", "scroll_speed": 1.4,
        "meteor_delay": 800, "min_meteor_delay": 550, "meteor_speed": (2, 5),
        "enemy_image": "enemyBlue1.png", "enemy_delay": 10000, "max_enemies": 2,
        "enemy_health": 2, "enemy_shot_delay": 2000, "enemy_shot_speed": 6, "aimed_shots": False,
    },
    {
        "name": "Meteor Storm", "background": "purple.png", "scroll_speed": 1.8,
        "meteor_delay": 650, "min_meteor_delay": 450, "meteor_speed": (3, 6),
        "enemy_image": "enemyRed1.png", "enemy_delay": 9000, "max_enemies": 2,
        "enemy_health": 3, "enemy_shot_delay": 1800, "enemy_shot_speed": 6, "aimed_shots": True,
    },
    {
        "name": "Final Frontier", "background": "black.png", "scroll_speed": 2.4,
        "meteor_delay": 550, "min_meteor_delay": 380, "meteor_speed": (3, 7),
        "enemy_image": "enemyBlack1.png", "enemy_delay": 7000, "max_enemies": 3,
        "enemy_health": 3, "enemy_shot_delay": 1500, "enemy_shot_speed": 7, "aimed_shots": True,
    },
]

# Main menu
MENU_BACKGROUND = "darkPurple.png"
MENU_SCROLL_SPEED = 0.6
MENU_BOX_SIZE = (540, 46)  # Width and height of each level box
MENU_BOX_TOP = 135  # Height where the first box starts
MENU_BOX_IMAGE = "buttonBlue.png"
MENU_SELECTED_IMAGE = "buttonYellow.png"
MENU_POINTER_IMAGE = "playerLife1_blue.png"  # Small ship that points at the selected level
MENU_BOX_TEXT_COLOR = (30, 30, 50)  # Dark text, readable on the white buttons
MENU_LOCKED_IMAGE = "buttonRed.png"  # Button of a locked level
MENU_LOCKED_ICON = "numeralX.png"  # Mark shown on a locked level
MENU_LOCKED_COLOR = (130, 130, 140)  # Text of the locked levels
MENU_WARNING_COLOR = (255, 100, 100)

# Level progress: a level is unlocked by completing the previous one
PROGRESS_FILE = "progress.txt"  # Stores the highest unlocked level

# A level is completed by surviving this long
LEVEL_DURATION = 90_000  # Milliseconds of game time: 1 minute 30 seconds
PROGRESS_BAR_SIZE = (200, 12)  # Width and height of the level progress bar
PROGRESS_BAR_IMAGE = "laserGreen03.png"  # Laser sprite turned sideways and stretched
PROGRESS_BAR_EMPTY_ALPHA = 60  # Opacity of the part of the bar still to be filled (0 to 255)

# Saved high scores
SCORES_FILE = "scores.txt"  # File where the scores are stored
TOP_SCORES_COUNT = 5  # How many scores are shown on the start screen
MAX_NAME_LENGTH = 12  # Maximum characters of a player name
DEFAULT_PLAYER_NAME = "Player"  # Name saved when the player leaves it empty
