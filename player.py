'''
射擊主角
含射擊動作
'''
import pygame
import math
import time
from setting import WIN_WIDTH, WIN_HEIGHT, PLAYER_IMAGE
from color_setting import *
from shoot import *

class Player:
    def __init__(self, supply_level):
        self.supply_level = supply_level
        if self.supply_level >= 5:
            self.image = PLAYER_S_IMAGE
        elif self.supply_level >= 3:
            self.image = PLAYER_M_IMAGE
        else:
            self.image = PLAYER_IMAGE
        self.rect = self.image.get_rect()
        self.x = WIN_WIDTH/2 - self.rect.width/2
        self.y = WIN_HEIGHT - self.rect.height - 90 # 畫面正中下方
        self.direct = None
        self.box = self.rect
        self.box.width = self.rect.width - 80
        self.bullets = pygame.sprite.Group()
        self.grabs = pygame.sprite.Group()
        self.last_shoot_time = time.time()

    # 射擊
    def shoot(self):
        # 子彈出現位置
        bullet_x = self.x + self.rect.width / 2 + 50
        bullet_y = self.y
        new_bullet = Bullet(bullet_x, bullet_y)
        now = time.time()
        if self.supply_level >= 5:
            cd = 0.2
        elif self.supply_level >= 1:
            cd = 0.3
        else:
            cd = 0.4
        if now - self.last_shoot_time >= cd:  # wave interval
            self.last_shoot_time = now
            # 加入清單j
            self.bullets.add(new_bullet)

    def grab(self):
        # 子彈出現位置
        grab_x = self.x + self.rect.width / 2 + 50
        grab_y = self.y
        supply_level = self.supply_level
        new_grab = Grab(grab_x, grab_y, supply_level)
        now = time.time()
        if self.supply_level >= 5:
            cd = 0.2
        elif self.supply_level >= 1:
            cd = 0.3
        else:
            cd = 0.4
        if now - self.last_shoot_time >= cd:  # wave interval
            self.last_shoot_time = now
            # 加入清單j
            self.grabs.add(new_grab)

    def update(self):
        if self.direct == "left" and self.x > 0: # 改方向
            if self.supply_level >= 3:
                self.x -= 17
            else:
                self.x -= 13 # 移動速度改這
        elif self.direct == "right" and self.x + self.image.get_rect().width < WIN_WIDTH:
            if self.supply_level >= 3:
                self.x += 17
            else:
                self.x += 13 # 移動速度改這
        self.rect.x = self.x
        self.rect.y = self.y
        self.box.x = self.x + 60


    def draw(self,surf):
        surf.blit(self.image, (self.x, self.y))

    def reset_pos(self):
        self.x = WIN_WIDTH / 2 - self.rect.width / 2
        self.y = WIN_HEIGHT - self.rect.height - 90  # 畫面正中下方

