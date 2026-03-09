import pygame
import time
from datetime import datetime, timedelta
from box import Box
from qa import *
from setting import *
from button import Buttons
import re
import random
from music import *

class Game1:
    def __init__(self, difficulty, bingo, vol):  #supplies:dict
        #pygame.init()
        #pygame.mixer.init()
        
        
        self.difficulty = difficulty
        self.font_ch = Font_ch
        self.font_chbig = Font_chbig
        
        self.win = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
        self.bg = BACKGROUND_IMAGE1
        
        self.music = Music("Music/music_game_y1778.mp3", vol)
        self.music.play(-1)
        
        self.buttons = {'sound':Buttons(635, 520, 85, 85, "image/Button/sound_but1.png"), \
                        'mute':Buttons(725, 520, 85, 85, "image/Button/mute_but1.png")}
        
        self.dog = PLAYER_IMAGE1
        self.dog_x = dog_1_x
        self.dog_y = dog_1_y
        
        self.status = 'explore'
        self.qa = QA(difficulty)
        self.qa_bg = QA_BACKGROUND
        self.bingo = bingo
        
        self.boxes = []
        for n in range(no_of_boxes):
            self.boxes.append(Box(box_positions[n][0], box_positions[n][1], BOX_WIDTH, BOX_HEIGHT, n, "image/box_closed.png", True))
        
        self.last_update = time.time()
        self.proceed_game = False
    
    def play_music(self):
        pygame.mixer.music.load("./sound/menu.wav")
        pygame.mixer.music.set_volume(self.volume)
        pygame.mixer.music.play(-1)
        
    def draw_objs(self, surf):
        Font_chbig.render_to(surf, posQAcount, f'答對了{self.bingo}題', BLACK)
        
        for btn in self.buttons.keys():
            self.buttons[btn].draw(self.win)
            
        for i in range(len(self.boxes)):
            if self.boxes[i].available:
                surf.blit(self.boxes[i].image, (self.boxes[i].x, self.boxes[i].y))        
            
        surf.blit(self.dog, (self.dog_x, self.dog_y))
               
    def drawQuestion(self, surf, question, choices, mx, my):
        # Draw background
        self.win.blit(self.qa_bg, (50, 50))
        #pygame.draw.circle(surf, (0, 0, 255), (800, 300), 60)
        fontA = self.font_ch
        fontB = self.font_ch
        fontC = self.font_ch
        self.font_ch.render_to(surf, (50+40, 100+50), question, BLACK)
        #surf.blit(self.font_ch.render(question, True, BLACK), (50+50, 100+50))
        if self.overlap(mx, my, posA, QAtxtWIDTH, QAtxtHEIGHT):
            fontA = self.font_chbig
        elif self.overlap(mx, my, posB, QAtxtWIDTH, QAtxtHEIGHT):
            fontB = self.font_chbig
        elif self.overlap(mx, my, posC, QAtxtWIDTH, QAtxtHEIGHT):
            fontC = self.font_chbig
        #surf.blit(fontA.render(str('A. '+choices[0]), True, BLACK), posA)
        #surf.blit(fontB.render(str('B. '+choices[1]), True, BLACK), posB)
        #surf.blit(fontC.render(str('C. '+choices[2]), True, BLACK), posC)
        fontA.render_to(surf, posA, 'A. '+choices[0], BLACK)
        fontB.render_to(surf, posB, 'B. '+choices[1], BLACK)
        fontC.render_to(surf, posC, 'C. '+choices[2], BLACK)
        
    def overlap(self, mx, my, pos, width, height):
        return mx>pos[0] and mx<pos[0]+width and my>pos[1] and my<pos[1]+height
    
    def reportAns(self, mx, my, choices): # return True or False
        if self.overlap(mx, my, posA, QAtxtWIDTH, QAtxtHEIGHT):
            return choices[0]
        elif self.overlap(mx, my, posB, QAtxtWIDTH, QAtxtHEIGHT):
            return choices[1]
        elif self.overlap(mx, my, posC, QAtxtWIDTH, QAtxtHEIGHT):
            return choices[2]
        else:
            return None
    
    def feedback(self, result, bingo, surf):  #supply_type
        if result == True:
            Font_chbig.render_to(surf, posResult, 'Yay 答對了！', RED)
        elif result == False:
            Font_chbig.render_to(surf, posResult, 'Sorry，答錯了！', RED)
        
    def run(self):
        usr_ans = None
        while not self.proceed_game:
            pygame.time.Clock().tick(FPS)
            now = time.time()
            
            # Draw background & shapes
            self.win.blit(self.bg, (0, 0))
            self.draw_objs(self.win)
            
            mx, my = pygame.mouse.get_pos()
            
            # mouse pos overlap with buttons
            for btn in self.buttons.keys():
                if self.buttons[btn].overlap(mx, my):
                    self.buttons[btn].create_frame(self.win, WHITE)
            
            # move the dog
            if self.status == 'explore' or self.status == 'cancelled':
                key_p = pygame.key.get_pressed()
                if (key_p[pygame.K_a] or key_p[pygame.K_LEFT]):
                    self.dog_x = max(0, self.dog_x-speed)
                elif (key_p[pygame.K_d] or key_p[pygame.K_RIGHT]):
                    self.dog_x = min(WIN_WIDTH-DOG_WIDTH, self.dog_x+speed)
                elif (key_p[pygame.K_w] or key_p[pygame.K_UP]):
                    self.dog_y = max(0, self.dog_y-speed)
                elif (key_p[pygame.K_s] or key_p[pygame.K_DOWN]):
                    self.dog_y = min(WIN_HEIGHT-DOG_HEIGHT, self.dog_y+speed)
                    
                
            # Enter QA or leave QA
            if self.status == 'explore':
                for i in range(len(self.boxes)):
                    if self.boxes[i].unlocked(self.dog_x, self.dog_y):
                        self.status = 'insideQA'
                        question = self.qa.questionList[i]
                        choices = self.qa.choices[i]
                        model_ans = self.qa.ansList[i]
                        self.QAindex = i
                        break
                    self.status = 'explore'
            elif self.status == 'cancelled':
                if all(not bx.unlocked(self.dog_x, self.dog_y) for bx in self.boxes):
                    self.status = 'explore'
            
            # show question
            if self.status == 'insideQA' or self.status == 'wait':
                self.drawQuestion(self.win, question, choices, mx, my)
                
                # mouse pos overlap with QAX --> create frame
                if self.overlap(mx, my, posQAX, QAXwidth, QAXheight):
                    frame = pygame.Rect(posQAX[0], posQAX[1], QAXwidth, QAXheight)
                    pygame.draw.rect(self.win, WHITE, frame, 4)
                
            # check answer & execute buttons
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    
                    if self.status == 'insideQA':
                        
                        usr_ans = self.reportAns(mx, my, choices)
                        ans_time, correct = self.qa.checkAns(self.QAindex, usr_ans, model_ans)
                        if usr_ans!=None:
                            self.boxes[i].available=False
                            self.status = 'wait'
                            if correct:
                                self.bingo += 1
                        elif self.overlap(mx, my, posQAX, QAXwidth, QAXheight):
                            self.status = 'cancelled'
                    elif self.status == 'wait':
                        if self.overlap(mx, my, posQAX, QAXwidth, QAXheight):
                            self.status = 'explore'

                    # Execute buttons
                    if self.buttons['sound'].overlap(mx, my):
                        self.music.volume = volume
                        pygame.mixer.music.set_volume(self.music.volume)
                        #pygame.mixer.music.unpause()
                    elif self.buttons['mute'].overlap(mx, my):
                        self.music.volume = 0
                        pygame.mixer.music.set_volume(self.music.volume)
                        #pygame.mixer.music.pause()
                        
            
            # Show whether answer is correct or not
            if self.status == 'wait':
                if now-ans_time < time_lag:
                    self.drawQuestion(self.win, question, choices, mx, my)
                    self.feedback(correct, self.bingo, self.win)  #supply_type
                else:
                    self.status = 'explore'
            
            # Dog reached the exit, proceeed to next game
            if self.dog_x+DOG_WIDTH == WIN_WIDTH and self.dog_y+DOG_HEIGHT>255 and self.dog_y<355:
                return self.bingo, False, self.music.volume
            
            pygame.display.update()
        pygame.quit()
        