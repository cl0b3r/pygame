"""Remember which levels the player has unlocked, even after closing the game."""
import os

from config import *

# progress.txt lives next to this file, no matter where the game is launched from
PROGRESS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), PROGRESS_FILE)


def load_unlocked_level():
    """Return the highest level that can be played. Level 1 is always unlocked"""
    try:
        with open(PROGRESS_PATH, encoding="utf-8") as file:
            number = int(file.read().strip())
    except (FileNotFoundError, ValueError):
        return 1  # No progress saved yet, or the file does not contain a number
    return max(1, min(number, len(LEVELS)))  # Keep it between the first and the last level


def unlock_level(number):
    """Unlock the given level and save it. Returns the highest unlocked level"""
    unlocked = load_unlocked_level()
    new_unlocked = min(number, len(LEVELS))
    if new_unlocked > unlocked:  # Replaying an old level never locks the newer ones again
        with open(PROGRESS_PATH, "w", encoding="utf-8") as file:
            file.write(f"{new_unlocked}\n")
        return new_unlocked
    return unlocked
