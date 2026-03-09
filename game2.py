import pygame
import os
from setting import *
import time
from player import Player
from color_setting import *
from enemy import Victim
from enemy_generator import EnemyGenerator
from shoot import *
from button import Buttons
from music import *

# load image
# BACKGROUND_IMAGE = pygame.image.load(os.path.join("image", "background.png"))

# 索引 搜尋用
# 提示圖片 (射擊時左下角提示小圖)
# 分數變化 (補品對分數影響)
# 通關標準
# 判斷子彈射中目標

class Game2:
    def __init__(self, correct_count, last_level, difficulty, vol):
        self.win = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
        # self.bg_image = pygame.transform.scale(BACKGROUND_IMAGE, (WIN_WIDTH, WIN_HEIGHT))
        # '射擊準備','射擊','通關成功','通關失敗'
        self.state = '射擊準備'
        # start menu
        #self.start_btn = Buttons(280, 365, 225, 80)
        # victory
        #self.next_btn = Buttons(324, 315, 190, 79)
        #self.replay_btn = Buttons(325, 405, 190, 79)
        # game over
        #self.replay2_btn = Buttons(290, 281, 225, 70)
        
        self.buttons = {'next':pygame.Rect(324, 315, 200, 70), \
                        'replay':pygame.Rect(324, 405, 200, 70), \
                        'replay2':pygame.Rect(290, 281, 225, 70)}
        self.start_button = {'start':Buttons(280, 365, 225, 80, "image/Button/Start.png")}
        self.game_button = {'sound':Buttons(635, 520, 85, 85, "image/Button/sound_but1.png"), \
                            'mute':Buttons(725, 520, 85, 85, "image/Button/mute_but1.png")}
        self.score = 0
        # 第幾關
        self.level = difficulty
        # 特殊補品
        # self.supply_level = supply_level
        # self.supply_level = 2
        if correct_count >= 4:
            self.supply_level = last_level + 2
        elif correct_count >= 2:
            self.supply_level = last_level + 1
        else:
            self.supply_level = last_level
        self.last_level = last_level
        self.supply_btn_image = WATER_BTN_IMAGE
        self.player = Player(self.supply_level)
        
        # Music
        self.music = Music("Music/dingding-6297.mp3", vol)
        self.music.play(0)
        
        # 計時器
        self.game_time = time.time()
        self.start_time = time.time()
        self.font_size = 30
        self.font = Font_mario_s
        self.font2 = Font_mario_big

        # 落下的敵人
        self.enemy_generator = EnemyGenerator()
        self.victims = []
        self.trees = []
        self.snows = []
        self.is_next_wave = False # 是否產生敵人

        self.end_shoot = False


    # 計時器
    def draw_time(self, surf):
        # draw time
        # pygame.draw.rect(surf, BLACK, [0, WIN_HEIGHT-40, 80, 40])
        minute = self.game_time // 60
        second = self.game_time % 60
        if second < 10:
            time_text = self.font.render(f"Time: {minute}:0{second}", True, (255, 255, 255))
        else:
            time_text = self.font.render(f"Time: {minute}:{second}", True, (255, 255, 255))
        time_rect = time_text.get_rect()
        time_rect.center = (40, WIN_HEIGHT - 20)
        # surf.blit(time_text, time_rect)
        surf.blit(time_text, (10, 10))

    # 計分器
    def draw_score(self, score: int):
        score_text = self.font.render(f"Score: {score}", True, WHITE)
        self.win.blit(score_text, (10, 45)) # 加入遊戲畫面
        # level_text = self.font.render(f"Level: {self.level}", True, WHITE)
        # self.win.blit(level_text, (680, 10))  # 加入遊戲畫面
        target_text = self.font.render(f"Target Score: {700 + 100*(self.level-1)}", True, WHITE)
        self.win.blit(target_text, (530, 10))  # 加入遊戲畫面

    def draw_frame(self):
        x, y = pygame.mouse.get_pos()
        if self.state == '射擊準備':
            # 等待玩家開始遊戲
            #if self.start_btn.rect.x - self.start_btn.rect.width < x < self.start_btn.rect.x + self.start_btn.rect.width and self.start_btn.rect.y - self.start_btn.rect.height < y < self.start_btn.rect.y + self.start_btn.rect.height:
            if self.start_button['start'].overlap(x, y):
                self.start_button['start'].create_frame(self.win, WHITE)
        elif self.state == '通關成功':
            #if self.next_btn.rect.x - self.next_btn.rect.width < x < self.next_btn.rect.x + self.next_btn.rect.width and self.next_btn.rect.y - self.next_btn.rect.height < y < self.next_btn.rect.y + self.next_btn.rect.height:
            if self.buttons['next'].collidepoint(x, y):
                #self.next_btn.create_frame(x, y)
                #self.next_btn.draw_frame(self.win)
                x, y, w, h = self.buttons['next']
                frame = pygame.Rect(x - 5, y - 5, w + 10, h + 10)
                pygame.draw.rect(self.win, WHITE, frame, 5)
            #if self.replay_btn.rect.x - self.replay_btn.rect.width < x < self.replay_btn.rect.x + self.replay_btn.rect.width and self.replay_btn.rect.y - self.replay_btn.rect.height < y < self.replay_btn.rect.y + self.replay_btn.rect.height:
            if self.buttons['replay'].collidepoint(x, y):
                #self.buttons['replay'].create_frame(x, y)
                #self.replay_btn.draw_frame(self.win)
                x, y, w, h = self.buttons['replay']
                frame = pygame.Rect(x - 5, y - 5, w + 10, h + 10)
                pygame.draw.rect(self.win, WHITE, frame, 5)
        elif self.state == '通關失敗':
            #if self.replay2_btn.rect.x - self.replay2_btn.rect.width < x < self.replay2_btn.rect.x + self.replay2_btn.rect.width and self.replay2_btn.rect.y - self.replay2_btn.rect.height < y < self.replay2_btn.rect.y + self.replay2_btn.rect.height:
            if self.buttons['replay2'].collidepoint(x, y):
                #self.replay2_btn.create_frame(x, y)
                #self.replay2_btn.draw_frame(self.win)
                x, y, w, h = self.buttons['replay2']
                frame = pygame.Rect(x - 5, y - 5, w + 10, h + 10)
                pygame.draw.rect(self.win, WHITE, frame, 5)

    def display_supply(self):
        self.win.blit(BACKGROUND_IMAGE, (0, 0))
        # 得到特殊補品
        # 如果升了兩級
        if self.supply_level - self.last_level == 2:
            if self.last_level == 0:  # 顯示等級1 2
                if self.game_time < 3:
                    self.win.blit(GET_CLOTH_IMAGE, (0, 0))
                if 3 <= self.game_time < 6:
                    self.win.blit(GET_CAN_IMAGE, (0, 0))
            elif self.last_level == 1:  # 顯示等級2 3
                if self.game_time < 3:
                    self.win.blit(GET_CAN_IMAGE, (0, 0))
                if 3 <= self.game_time < 6:
                    self.win.blit(GET_DUMBBELL_IMAGE, (0, 0))
            elif self.last_level == 2:  # 顯示等級3 4
                if self.game_time < 3:
                    self.win.blit(GET_DUMBBELL_IMAGE, (0, 0))
                if 3 <= self.game_time < 6:
                    self.win.blit(GET_sPOTATO_IMAGE, (0, 0))
            elif self.last_level == 3:  # 顯示等級4 5
                if self.game_time < 3:
                    self.win.blit(GET_sPOTATO_IMAGE, (0, 0))
                if 3 <= self.game_time < 6:
                    self.win.blit(GET_SCARF_IMAGE, (0, 0))
            elif self.last_level == 4:  # 顯示等級5 6
                if self.game_time < 3:
                    self.win.blit(GET_SCARF_IMAGE, (0, 0))
                if 3 <= self.game_time < 6:
                    self.win.blit(GET_HOTPOT_IMAGE, (0, 0))
            if self.game_time == 6:
                # 展示結束
                self.last_level = self.supply_level
        # else:
            # self.last_level += 1
            # self.game_time += 3
        elif self.supply_level - self.last_level == 1:
            if self.last_level == 0:  # 顯示等級1
                if self.game_time < 3:
                    self.win.blit(GET_CLOTH_IMAGE, (0, 0))
            elif self.last_level == 1:  # 顯示等級2
                if self.game_time < 3:
                    self.win.blit(GET_CAN_IMAGE, (0, 0))
            elif self.last_level == 2:  # 顯示等級3
                if self.game_time < 3:
                    self.win.blit(GET_DUMBBELL_IMAGE, (0, 0))
            elif self.last_level == 3:  # 顯示等級4
                if self.game_time < 3:
                    self.win.blit(GET_sPOTATO_IMAGE, (0, 0))
            elif self.last_level == 4:  # 顯示等級5
                if self.game_time < 3:
                    self.win.blit(GET_SCARF_IMAGE, (0, 0))
            elif self.last_level == 5:  # 顯示等級6
                if self.game_time < 3:
                    self.win.blit(GET_HOTPOT_IMAGE, (0, 0))
            if self.game_time == 3:
                # 展示結束
                self.last_level = self.supply_level
        else:
            #print('last_level未增加 請在main.py將last_level變數傳入 再由game2回傳更新last_level以確保值的更新')
            self.last_level = self.supply_level
            
    def draw(self):
        """
        Draw everything in this method.
        :return: None
        """
        # 修改左下提示圖片
        if self.supply_level < 2:
            self.supply_btn_image = WATER_BTN_IMAGE
        elif self.supply_level < 4:
            self.supply_btn_image = CAN_FOOD_BTN_IMAGE
        elif self.supply_level < 6:
            self.supply_btn_image = SPOTATO_BTN_IMAGE
        elif self.supply_level == 6:
            self.supply_btn_image = HOTPOT_BTN_IMAGE

        if self.state == '射擊準備':
            # self.win.blit(MENU_IMAGE, (0, 0))
            self.display_supply()
            # 提示圖片
            if self.supply_level == self.last_level:
                self.win.blit(SHOOT_BTN_IMAGE, (5, WIN_HEIGHT - 85))
                self.win.blit(BACKPACK_BTN_IMAGE, (90, WIN_HEIGHT - 85))
                self.win.blit(GRAY_IMAGE, (0, 0))
                # self.start_button['start'].draw(self.win)
                self.draw_frame()
        elif self.state == '通關失敗':
            self.win.blit(GAME_OVER_IMAGE, (0, 0))
            self.draw_frame()
        elif self.state == '結束遊戲':
            self.win.blit(ENDING_IMAGE, (0, 0))
        elif self.state == '通關成功':
            self.win.blit(VICTORY_IMAGE, (0, 0))
            score_text = self.font2.render(f"Score: {self.score}", True, WHITE)
            self.win.blit(score_text, (230, 160))  # 加入遊戲畫面
            self.draw_frame()
        elif self.state == '射擊':
            # draw background
            self.win.blit(BACKGROUND_IMAGE, (0, 0))
            # 暫時 敵人
            # self.victim.draw(self.win)
            for vi in self.victims:
                vi.draw(self.win)
                # 被打中 (手稍微擦到也算)
                # pygame.draw.rect(self.win, RED, self.player.box) # 碰撞箱測試
                if self.player.rect.colliderect(vi.rect):
                    self.victims.remove(vi)
                    self.score -= 50
            for tr in self.trees:
                tr.draw(self.win)
                if self.player.rect.colliderect(tr.rect):
                    self.trees.remove(tr)
                    self.score -= 100
            for sn in self.snows:
                sn.draw(self.win)
                if self.player.rect.colliderect(sn.rect):
                    self.snows.remove(sn)
                    self.score -= 50
            for bu in self.player.bullets:
                self.win.blit(bu.image, bu.rect)
            for gr in self.player.grabs:
                self.win.blit(gr.image, gr.rect)
            # 主角
            self.player.draw(self.win)
            # 計時器
            self.draw_time(self.win)
            # 計分器
            self.draw_score(self.score)
            # 提示圖片
            self.win.blit(SHOOT_BTN_IMAGE, (5, WIN_HEIGHT - 85))
            # self.win.blit(GRAB_BTN_IMAGE, (90, WIN_HEIGHT - 85))
            self.win.blit(self.supply_btn_image, (90, WIN_HEIGHT - 85))
            pygame.draw.circle(self.win, BLUE, (75, WIN_HEIGHT - 75), 20)
            pygame.draw.circle(self.win, LIGHT_BLUE, (75, WIN_HEIGHT - 75), 15)
            pygame.draw.circle(self.win, BLUE, (165, WIN_HEIGHT - 75), 20)
            pygame.draw.circle(self.win, LIGHT_BLUE, (165, WIN_HEIGHT - 75), 15)
            # pygame.draw.circle(self.win, RED_2, (245, WIN_HEIGHT - 75), 20)
            # pygame.draw.circle(self.win, RED_1, (245, WIN_HEIGHT - 75), 15)
            text_j = self.font.render("J", True, BLACK)
            text_k = self.font.render("K", True, BLACK)
            self.win.blit(text_j, (64, WIN_HEIGHT - 90))
            self.win.blit(text_k, (156, WIN_HEIGHT - 90))
            # Sound and mute button
            for btn in self.game_button.keys():
                self.game_button[btn].draw(self.win)

    def update(self):
        is_running = True
        while is_running == True:
            pygame.time.Clock().tick(FPS)
            self.game_time = int(time.time() - self.start_time)
            x, y = pygame.mouse.get_pos()
            # self.next_wave()
            # self.next_shoot()
            self.draw()
                    
            if self.state == '射擊':
                # mouse pos overlap with buttons --> draw frame
                for btn in self.game_button.keys():
                    if self.game_button[btn].overlap(x, y):
                        self.game_button[btn].create_frame(self.win, LIGHT_BLUE)
                        #print('button overlapped')
                    
                if self.game_time > 2:
                    self.enemy_generator.generate(self.victims, self.level, self.trees, self.snows)
                # print(self.game_time) # 確認時間用
                if self.game_time > 30: # 暫定30秒
                    # 清空敵人
                    self.trees.clear()
                    self.victims.clear()
                    self.snows.clear()
                    # 判定成功或失敗
                    if self.score >= 700 + (self.level-1)*100 : # 通關標準
                        if self.level == 3:
                            # 結束遊戲 大結局
                            self.state = '結束遊戲'
                            self.music = Music("Music/music_victory_18784627.mp3", self.music.volume)
                            self.music.play(-1)
                        else:
                            self.state = '通關成功'
                            self.music = Music("Music/success-fanfare-trumpets-6185.mp3", self.music.volume)
                            self.music.play(0)
                            self.player.reset_pos()
                    else:
                        self.state = '通關失敗'
                        
                        self.music = Music("Music/game-over-man-136233.mp3", self.music.volume)
                        self.music.play(0)
                        self.player.reset_pos()
                        
            # Generate snow and trees
            for tr in self.trees:
                tr.update()
            for vi in self.victims:
                vi.update()
            for sn in self.snows:
                sn.update()
                
            # 判斷子彈射中目標
            for bu in self.player.bullets:
                for vi in self.victims:
                    if not vi.is_hit and bu.rect.colliderect(vi.rect):
                        # 先判斷是否為二階
                        if vi.save == True:
                            # 打中二階(人)
                            self.score -= 100
                            vi.is_hit = True
                        vi.save = True # 成功解救
                        bu.is_hit = True
                for sn in self.snows:
                    if not sn.is_hit and bu.rect.colliderect(sn.rect):
                        bu.is_hit = True
                        sn.is_hit = True
                for tr in self.trees:
                    # 被樹撞到子彈會消失
                    if bu.rect.colliderect(tr.rect):
                        bu.is_hit = True
            for gr in self.player.grabs:
                for vi in self.victims:
                    if not vi.is_hit and gr.rect.colliderect(vi.rect):
                        # 先判斷是否為二階
                        if vi.save == True:
                            # 打中二階(人)
                            # 特殊補品判斷
                            # 分數變化
                            if self.supply_level < 2:
                                self.score += 100
                            elif self.supply_level < 4:
                                self.score += 110
                            elif self.supply_level < 6:
                                self.score += 120
                            elif self.supply_level == 6:
                                self.score += 130
                            vi.is_hit = True
                        gr.is_hit = True
                for sn in self.snows:
                    if not sn.is_hit and gr.rect.colliderect(sn.rect):
                        gr.is_hit = True
                for tr in self.trees:
                    # 被樹撞到子彈會消失
                    if gr.rect.colliderect(tr.rect):
                        gr.is_hit = True
                # hits = pygame.sprite.spritecollide(bu, self.victims, True)
            #     bu.update()
            self.player.bullets.update()
            self.player.grabs.update()
            
            # event loop
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                # player press action
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_j:
                        self.player.shoot()
                    if event.key == pygame.K_k:
                        self.player.grab()
                    # if event.key == pygame.K_a:
                    #     self.player.direct = "left"
                    pass
                # player click action
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if self.state == '射擊準備':
                        if self.start_button['start'].overlap(x, y):
                            self.start_time = time.time() # 更改開始時間
                            self.player.reset_pos()
                            self.state = '射擊'
                            # Change music
                            self.music = Music("Music/music_game_y1778.mp3", self.music.volume)
                            self.music.play(-1)
                    elif self.state == '通關成功':
                        # 下一關(進入game1)
                        if self.buttons['next'].collidepoint(x, y):
                            self.start_time = time.time()  # 更改開始時間
                            self.level += 1 # 增加難度
                            self.score = 0  # 清空分數
                            self.state = '射擊準備'
                            return self.level, False, False, self.last_level, self.music.volume
                        # 從頭開始
                        if self.buttons['replay'].collidepoint(x, y):
                            self.start_time = time.time()  # 更改開始時間
                            self.level = 1 # 重置等級
                            self.last_level = 0
                            self.score = 0  # 清空分數
                            # self.state = '射擊準備' # 改這裡進入game1
                            return self.level, True, True, self.last_level, self.music.volume
                    elif self.state == '通關失敗':
                        if self.buttons['replay2'].collidepoint(x, y):
                            self.start_time = time.time()  # 更改開始時間
                            self.level = 1 # 重置等級
                            self.last_level = 0
                            self.score = 0  # 清空分數
                            # self.state = '射擊準備' # 改這裡進入game1
                            return self.level, True, True, self.last_level, self.music.volume
                    elif self.state == '射擊':
                        if self.game_button['sound'].overlap(x, y):
                            self.music.volume = volume
                            pygame.mixer.music.set_volume(self.music.volume)
                            #pygame.mixer.music.unpause()
                        elif self.game_button['mute'].overlap(x, y):
                            self.music.volume = 0
                            pygame.mixer.music.set_volume(self.music.volume)
                            #pygame.mixer.music.pause()
                    elif self.state == '結束遊戲':
                        return self.level, True, True, self.last_level, self.music.volume
                            
            key_p = pygame.key.get_pressed() # 偵測是否"按住"按鍵
            if (key_p[pygame.K_a] or key_p[pygame.K_LEFT]):
                self.player.direct = "left" # 按A左移
            else:
                self.player.direct = None # 這行只能放一個在key press，否則error。停止主角移動用
            if (key_p[pygame.K_d] or key_p[pygame.K_RIGHT]):
                self.player.direct = "right" # 按D右移
                
            # 更新主角位置
            self.player.update()
            pygame.display.update()
        # self.enemy.update()
        return is_running