import pygame
from setting import *

class Box:
    def __init__(self, x, y, width, height, index, img_path, available):
        self.rect = pygame.Rect(x, y, width, height)
        self.available = available
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.index = index
        self.image = pygame.transform.scale(pygame.image.load(img_path), (BOX_WIDTH, BOX_HEIGHT))

    def unlocked(self, dgx: int, dgy: int) -> bool:
        if dgx+DOG_WIDTH*0.8 > self.x and dgx < self.x+self.width*0.8 and\
        dgy+DOG_HEIGHT*0.8 > self.y and dgy < self.y+self.height*0.8 and self.available == True:
            return True
        return False