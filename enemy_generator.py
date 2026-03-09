'''
掉落物(敵人)生成
(生成間隔時間和生成機率控制)
'''
import pygame
import time
from enemy import *
import random

class EnemyGenerator:
    def __init__(self):
        # self.enemy_nums = [3, 15, 25, 30, 40]
        # self.enemy_max_hp = [8, 15, 12, 14, 16]
        self.gen_enemy_time = time.time()
        # 未來可加快生成速度
        # self.gen_period = [2, 3, 3, 3, 3]

    def generate(self, enemy, level, trees, snows):
        """
        generate the enemy to the enemy list according to the given wave
        :param enemies: list
        :param wave: int
        :return: None
        """
        now = time.time()
        a = 1.5
        b = 2.5
        gen_period = random.uniform(a - (level-1)*0.5, b - (level-1)*0.5)
        # if now - self.gen_enemy_time >= gen_period and self.enemy_nums[level] > 0:  # wave interval
        if now - self.gen_enemy_time >= gen_period :  # wave interval
            self.gen_enemy_time = now
            probability = random.random()
            # 機率產生樹、雪、人
            if probability <= 0.1:
                trees.append(Tree())
            elif probability <= 0.3:
                snows.append(Snow())
            else:
                enemy.append(Victim())