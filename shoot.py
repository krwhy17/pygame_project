'''
子彈和爪子
'''
import pygame
import math
import time
from setting import *
from color_setting import *

# 子彈
class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = BULLET_IMAGE
        # self.player = Player()
        self.rect = self.image.get_rect(center = (x, y))
        # 射擊時的出發位置
        # self.x = self.player.x + self.player.rect.width / 2
        # self.y = self.player.y
        # 子彈是否射中
        self.is_hit = False
        # 補品等級改變
        # self.supply_level = supply_level
    # 射擊
    def update(self):
        self.rect.y -= 10 # 子彈飛行速度
        # 超出範圍或擊中則消失
        if self.rect.bottom < 0:
            self.kill()
        if self.is_hit:
            self.kill()

# 爪子
class Grab(pygame.sprite.Sprite):
    def __init__(self, x, y, supply_level):
        super().__init__()
        # 補品等級改變
        self.supply_level = supply_level
        # self.image = HOTPOT_IMAGE
        if self.supply_level <= 1:
            self.image = WATER_IMAGE
        elif 2 <= self.supply_level < 4:
            self.image = CAN_IMAGE
        elif 4 <= self.supply_level < 6:
            self.image = POTATO_IMAGE
        elif self.supply_level == 6:
            self.image = HOTPOT_IMAGE
        self.rect = self.image.get_rect(center = (x, y))
        # 射擊時的出發位置
        # self.x = self.player.x + self.player.rect.width / 2
        # self.y = self.player.y
        # 子彈是否射中
        self.is_hit = False

    # 射擊
    def update(self):
        self.rect.y -= 10 # 子彈飛行速度
        # 超出範圍或擊中則消失
        if self.rect.bottom < 0:
            self.kill()
        if self.is_hit:
            self.kill()