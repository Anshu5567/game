# sound_manager.py

import pygame


class SoundManager:
    def __init__(self):
        pygame.mixer.init()

        self.sounds = {}
        self.music = None

    def load_sound(self, name, filepath):
        """Load a sound effect"""
        try:
            self.sounds[name] = pygame.mixer.Sound(filepath)
        except Exception:
            print(f"Could not load sound: {filepath}")

    def play_sound(self, name, volume=1.0):
        """Play a sound effect"""
        if name in self.sounds:
            self.sounds[name].set_volume(volume)
            self.sounds[name].play()

    def play_music(self, filepath, volume=0.5, loop=-1):
        """Play background music"""
        try:
            pygame.mixer.music.load(filepath)
            pygame.mixer.music.set_volume(volume)
            pygame.mixer.music.play(loop)
        except Exception:
            print(f"Could not load music: {filepath}")

    def stop_music(self):
        """Stop background music"""
        pygame.mixer.music.stop()


# Add to game_manager.py:
# self.sound_manager = SoundManager()
# self.sound_manager.load_sound("bell", "assets/sounds/bell.wav")
# self.sound_manager.play_sound("bell")
