import pygame

from config import *
from assets import find_asset


class SoundManager:
    """Load the sound effects once and play them by name"""

    def __init__(self):
        self.sounds = {}
        if not pygame.mixer.get_init():
            return  # No audio device: the game keeps working in silence
        pygame.mixer.set_num_channels(SOUND_CHANNELS)  # How many sounds can play at the same time
        for name, (file_name, volume) in SOUND_FILES.items():
            sound = pygame.mixer.Sound(find_asset(file_name))
            sound.set_volume(volume)
            self.sounds[name] = sound

    def play(self, name):
        """Play a sound effect. It does nothing if there is no audio"""
        sound = self.sounds.get(name)
        if sound:
            sound.play()
