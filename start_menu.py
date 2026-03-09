import pygame
#from button import Buttons
from setting import *
from music import *

class Start_menu:
    def __init__(self):
        self.win = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
        #self.start_btn = pygame.Rect(300, 370, 160, 60)  #x, y, width, height
        #self.sound_btn = pygame.Rect(675, 540, 70, 70)  #x, y, width, height
        #self.mute_btn = pygame.Rect(745, 540, 70, 70)  #x, y, width, height
        #self.buttons = [self.start_btn, self.sound_btn, self.mute_btn]
        self.buttons = {'sound':pygame.Rect(620, 510, 85, 85), \
                        'mute':pygame.Rect(716, 510, 85, 85), \
                        'start':pygame.Rect(300, 370, 160, 60)}
        
        self.music = Music("Music/music_game_y1778.mp3", volume)
        self.music.play(-1)

    def draw_menu(self):
        is_running = True
        while is_running == True:
            pygame.time.Clock().tick(FPS)
            self.win.blit(MENU_IMAGE, (0, 0))
            
            mx, my = pygame.mouse.get_pos()
            
            for btn in self.buttons.keys():
                if self.buttons[btn].collidepoint(mx, my):
                    x, y, w, h = self.buttons[btn]
                    frame = pygame.Rect(x - 5, y - 5, w + 10, h + 10)
                    pygame.draw.rect(self.win, WHITE, frame, 5)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                elif event.type == pygame.MOUSEBUTTONDOWN:    
                    if self.buttons['start'].collidepoint(mx, my):
                        return False, self.music.volume
                    elif self.buttons['sound'].collidepoint(mx, my):
                        self.music.volume = volume
                        pygame.mixer.music.set_volume(self.music.volume)
                        #pygame.mixer.music.unpause()
                    elif self.buttons['mute'].collidepoint(mx, my):
                        self.music.volume = 0
                        pygame.mixer.music.set_volume(self.music.volume)
                        #pygame.mixer.music.pause()
                        
            pygame.display.update()