import pygame
import os

pygame.init()

# game window
WIN_WIDTH = 815
WIN_HEIGHT = 610

# Frame Per Second
FPS = 60
time_lag = 3

# color
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
LIGHT_BLUE = (173, 216, 230)
BLUE = (48, 129, 238)
RED_1 = '#FFCCCC'
RED_2 = '#FF0000'

# Music
volume = 0.3

# Font
Font_arial = pygame.font.SysFont("arial", 38)
#Font_ch = pygame.font.SysFont("gensen-font-master/ttc/GenSenRounded-L.ttc", 60)
Font_ch = pygame.freetype.Font("gensen-font-master/ttc/GenSenRounded-L.ttc", 26)
Font_chbig = pygame.freetype.Font("gensen-font-master/ttc/GenSenRounded-L.ttc", 34)
Font_mario_s = pygame.font.Font("New-Super-Mario-Font-U-1.ttf", 30)
Font_mario_big = pygame.font.Font("New-Super-Mario-Font-U-1.ttf", 70)

# Backgrounds
MENU_IMAGE = pygame.transform.scale(pygame.image.load("image/Backgrounds/start_menu.jpg"), (WIN_WIDTH, WIN_HEIGHT))
BACKGROUND_IMAGE1 = pygame.transform.scale(pygame.image.load("image/Backgrounds/background1.JPG"), (WIN_WIDTH, WIN_HEIGHT))
QA_BACKGROUND = pygame.transform.scale(pygame.image.load("image/Backgrounds/background_QAblue-edit.png"), (WIN_WIDTH-100, WIN_HEIGHT-100))
BACKGROUND_IMAGE = pygame.transform.scale(pygame.image.load("image/Backgrounds/background.png"), (WIN_WIDTH, WIN_HEIGHT))
GRAY_IMAGE = pygame.transform.scale(pygame.image.load("image/Menu/gray.png"), (WIN_WIDTH, WIN_HEIGHT))

# 主角
DOG_WIDTH = 130
DOG_HEIGHT = 200
PLAYER_IMAGE1 = pygame.transform.scale(pygame.image.load("image/Player/dog_g1.png"), (DOG_WIDTH, DOG_HEIGHT))
dog_1_x = (WIN_WIDTH - DOG_WIDTH)//2
dog_1_y = (WIN_HEIGHT - DOG_HEIGHT)//2
PLAYER_IMAGE = pygame.transform.scale(pygame.image.load("image/Player/player.png"), (161, 188))
PLAYER_M_IMAGE = pygame.transform.scale(pygame.image.load("image/Player/Player_m.PNG"), (161, 188))
PLAYER_S_IMAGE = pygame.transform.scale(pygame.image.load("image/Player/player_s.PNG"), (161, 188))

##### Game 1 settings
BOX_WIDTH = 120
BOX_HEIGHT = 100
box_img = pygame.transform.scale(pygame.image.load("image/box_closed.png"), (BOX_WIDTH, BOX_HEIGHT))
no_of_boxes = 5
box_positions = [(50,40),\
                 (390,30),\
                 (40,370),\
                 (500,480),\
                 (525, 180)]

but_pos = {'mute':(250, 700), 'sound':(250, 755)}
BUT_WIDTH = 30
BUT_HEIGHT = 30
speed = 5  #how fast the dog move

supply_pos = {'can_food':(10, 535), 'coat':(10, 590), 'hotpot':(10, 645),\
              'sPotato':(10, 700), 'water':(10, 755)}

# QA
QA_WIDTH = 50+40
QA_HEIGHT = 100+0
posA = (50+40, 100+150)
posB = (50+40, 100+200)
posC = (50+40, 100+250)
posResult = (360, 100+330)
QAtxtWIDTH = 500
QAtxtHEIGHT = 50
posQAX = (50+WIN_WIDTH-100-71, 69)
QAXwidth = 50
QAXheight = 50
#posReward = (360, 100+380)
posQAcount = (635, 15)

#### Game 2 settings
# base
BASE = pygame.Rect(740, 30, 270, 100)
# 射擊遊戲成功或失敗
VICTORY_IMAGE = pygame.transform.scale(pygame.image.load("image/Menu/victory.png"), (815, 610))
GAME_OVER_IMAGE = pygame.transform.scale(pygame.image.load("image/Menu/game_over.png"), (815, 610))
# 敵人
TARGET_IMAGE = pygame.transform.scale(pygame.image.load("image/Enemy/target.png"), (150, 150))
VICTIM_GIRL_IMAGE = pygame.transform.scale(pygame.image.load("image/Enemy/victim_girl.PNG"), (120, 120))
VICTIM_BOY_IMAGE = pygame.transform.scale(pygame.image.load("image/Enemy/victim_boy.PNG"), (120, 120))
SAVE_GIRL_IMAGE = pygame.transform.scale(pygame.image.load("image/Enemy/save_girl.png"), (64, 120))
SAVE_BOY_IMAGE = pygame.transform.scale(pygame.image.load("image/Enemy/save_boy.PNG"), (64, 120))
TREE_IMAGE = pygame.transform.scale(pygame.image.load("image/Enemy/tree.png"), (112, 130))
SNOW_IMAGE = pygame.transform.scale(pygame.image.load("image/Enemy/snowball.PNG"), (120, 120))
# 子彈
BULLET_IMAGE = pygame.transform.scale(pygame.image.load("image/Bullet/bullet.PNG"), (20, 68))
GRAB_IMAGE = pygame.transform.scale(pygame.image.load("image/Bullet/grab.PNG"), (20, 68))
# 按鈕
SHOOT_BTN_IMAGE = pygame.transform.scale(pygame.image.load("image/supply_btns/shoot_btn.png"), (80, 80))
GRAB_BTN_IMAGE = pygame.transform.scale(pygame.image.load("image/supply_btns/grab_btn.png"), (80, 80))
BACKPACK_BTN_IMAGE = pygame.transform.scale(pygame.image.load("image/supply_btns/backpack_btn.png"), (80, 80))
WATER_BTN_IMAGE = pygame.transform.scale(pygame.image.load("image/supply_btns/water_btn.png"), (80, 80))
CAN_FOOD_BTN_IMAGE = pygame.transform.scale(pygame.image.load("image/supply_btns/can_food_btn.png"), (80, 80))
SPOTATO_BTN_IMAGE = pygame.transform.scale(pygame.image.load("image/supply_btns/sPotato_btn.png"), (80, 80))
HOTPOT_BTN_IMAGE = pygame.transform.scale(pygame.image.load("image/supply_btns/hotpot_btn.png"), (80, 80))
# 射擊遊戲成功或失敗
VICTORY_IMAGE = pygame.transform.scale(pygame.image.load("image/Menu/victory.png"), (815, 610))
GAME_OVER_IMAGE = pygame.transform.scale(pygame.image.load("image/Menu/game_over.png"), (815, 610))
ENDING_IMAGE = pygame.transform.scale(pygame.image.load("image/Menu/ending.png"), (815, 610))
GET_CLOTH_IMAGE = pygame.transform.scale(pygame.image.load("image/Menu/get_cloth.png"), (815, 610))
GET_CAN_IMAGE = pygame.transform.scale(pygame.image.load("image/Menu/get_can.png"), (815, 610))
GET_DUMBBELL_IMAGE = pygame.transform.scale(pygame.image.load("image/Menu/get_dumbbell.png"), (815, 610))
GET_sPOTATO_IMAGE = pygame.transform.scale(pygame.image.load("image/Menu/get_spotato.png"), (815, 610))
GET_SCARF_IMAGE = pygame.transform.scale(pygame.image.load("image/Menu/get_scarf.png"), (815, 610))
GET_HOTPOT_IMAGE = pygame.transform.scale(pygame.image.load("image/Menu/get_hotpot.png"), (815, 610))
# 補品
WATER_IMAGE = pygame.transform.scale(pygame.image.load("image/Item/water.png"), (19, 44))
CAN_IMAGE = pygame.transform.scale(pygame.image.load("image/Item/can.png"), (50, 46))
POTATO_IMAGE = pygame.transform.scale(pygame.image.load("image/Item/potato.png"), (66, 81))
HOTPOT_IMAGE = pygame.transform.scale(pygame.image.load("image/Item/hotpot.PNG"), (136, 115))