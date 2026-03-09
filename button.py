import pygame
from setting import *

class Buttons:
    def __init__(self, x, y, width, height, image_path):
        #self.rect = pygame.Rect(x, y, width, height)
        #self.frame = None
        #print('button created')
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.image = pygame.transform.scale(pygame.image.load(image_path), (width, height))
        self.frame = pygame.Rect(self.x-5, self.y-5, self.width+10, self.height+10)
        
    
    def draw(self, surf):
        surf.blit(self.image, (self.x, self.y))
    
    def overlap(self, mx: int, my: int) -> bool:
        if self.x < mx and self.x+self.width > mx and self.y < my and self.y+self.height > my:
            #print('overlap')
            return True
        else:
            return False

    def create_frame(self, surf, color):
        """if cursor position is on the button, create button frame"""
        pygame.draw.rect(surf, color, self.frame, 5)

#     def draw_frame(self, win):  #should combine with draw_frame
#         if self.frame is not None:
#             pygame.draw.rect(win, WHITE, self.frame, 5)