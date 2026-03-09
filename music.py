import pygame

pygame.mixer.init()

class Music:
    def __init__(self, path, volume):
        self.path = path
        pygame.mixer.music.load(self.path)
        self.volume = volume
        pygame.mixer.music.set_volume(self.volume)
        
    def play(self, loop):
        pygame.mixer.music.play(loop)
        