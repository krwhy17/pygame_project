import pygame
import os
from enemy import Enemy
from setting import WIN_WIDTH, WIN_HEIGHT, VICTIM_IMAGE, TREE_IMAGE

# water_anim = []
# for i in range(6):
#     water_anim.append(pygame.transform.scale(pygame.image.load(os.path.join('image/Enemy', f'fireA-{i}.png')), (60, 70)))


class PEOPLE_BALL(Enemy):
    def __init__(self):
        super().__init__()   # 繼承Enemy的屬性
        self.image = VICTIM_IMAGE
        # self.money = 20
        # self.animation = water_anim[:]

class TREE(Enemy):
    def __init__(self):
        super().__init__()   # 繼承Enemy的屬性
        self.image = TREE_IMAGE
