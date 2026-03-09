'''
掉落物(雪球、人、樹)
'''
import pygame
import math
import os
import time
import random
from color_setting import *
from setting import *

# 普通雪球
class Snow:
    def __init__(self):
        self.image = SNOW_IMAGE
        self.rect = self.image.get_rect()
        self.x = random.uniform(0, WIN_WIDTH - self.rect.width)
        self.y = 0
        self.is_hit = False  # 是否被射中
    def update(self):
        if not self.is_hit:
            self.y += 3 # 速度
            self.rect.x = self.x
            self.rect.y = self.y
    def draw(self,surf):
        # 被射中則消失
        if not self.is_hit:
            surf.blit(self.image, (self.x, self.y))

# 災民
class Victim:
    def __init__(self):
        self.save = False  # 是否進入二階
        # self.image = VICTIM_IMAGE
        # 隨機圖片(男女)
        self.sex = random.choice(['B', 'G'])
        # 根據性別選擇圖片
        if self.sex == 'B':
            self.image = VICTIM_BOY_IMAGE
        else:
            self.image = VICTIM_GIRL_IMAGE
        # self.image_2
        self.rect = self.image.get_rect()
        self.rect_2 = self.image.get_rect()
        self.x = random.uniform(0, WIN_WIDTH - self.rect.width)
        self.y = 0
        # self.center = (self.x + self.rect.x/2, self.y + self.rect.y/2)
        self.is_hit = False # 是否被射中(二階)
    def update(self):
        if not self.is_hit:
            if not self.save: # 一階速度
                self.y += 3
            else:
                self.y += 1 # 二階速度
            self.rect.x = self.x
            self.rect.y = self.y
            # self.center = (self.x + self.rect.x/2, self.y + self.rect.y/2)
    def draw(self,surf):
        # 是否被救(進入二階)
        if not self.save:
            # 未進入二階 使用一階圖片
            surf.blit(self.image, (self.x, self.y))
        # 被射中則消失
        if self.save and not self.is_hit:
            # 根據性別選擇圖片
            if self.sex == 'B':
                surf.blit(SAVE_BOY_IMAGE, (self.x + 28, self.y))
            else:
                surf.blit(SAVE_GIRL_IMAGE, (self.x + 28, self.y))

# 樹
class Tree:
    def __init__(self):
        self.image = TREE_IMAGE
        self.rect = self.image.get_rect()
        self.x = random.uniform(0, WIN_WIDTH - self.rect.width)
        self.y = 0
    def update(self):
        self.y += 8 # 速度
        self.rect.x = self.x
        self.rect.y = self.y
    def draw(self,surf):
        surf.blit(self.image, (self.x, self.y))