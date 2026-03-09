import pygame
from button import *
from setting import *

class Tutorial:
    
    def __init__(self):
        self.win = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
        self.buttons = {'previous':Buttons(30, (WIN_HEIGHT-65)//2, 65, 65, "image/Button/Previous.png"), \
                        'next':Buttons(720, (WIN_HEIGHT-65)//2, 65, 65, "image/Button/Next.png")}
        self.close = (642, 47, 50, 50)
        self.index = 0
        self.contents = ['1遊戲簡介edit.png', '2故事背景edit.png', '3遊戲說明edit.png', '4遊戲說明edit.png', '5遊戲說明edit.png']
    
    def drawTutorial(self, surf):
        self.image = pygame.transform.scale(pygame.image.load("image/tutorial/"+self.contents[self.index]), (WIN_WIDTH-200, WIN_HEIGHT-50))
        surf.blit(self.image, (100, 25))
    
    def draw(self, surf):
        self.drawTutorial(surf)
        
        for btn in self.buttons:
            surf.blit(self.buttons[btn].image, (self.buttons[btn].x, self.buttons[btn].y))
    
    def overlap(self, mx, my, x, y, width, height):
        return mx>x and mx<x+width and my>y and my<y+height
        
    def run(self):
        is_running = True
        while is_running:
            pygame.time.Clock().tick(FPS)
            self.win.blit(BACKGROUND_IMAGE, (0, 0))
            self.draw(self.win)
            
            mx, my = pygame.mouse.get_pos()
            
            # if mouse approach close button -> draw frame
            if self.overlap(mx, my, self.close[0], self.close[1], self.close[2], self.close[3]):
                x, y, w, h = self.close[0], self.close[1], self.close[2], self.close[3]
                frame = pygame.Rect(x - 5, y - 5, w + 10, h + 10)
                pygame.draw.rect(self.win, LIGHT_BLUE, frame, 5)
            for btn in self.buttons:
                if self.buttons[btn].overlap(mx, my):
                    self.buttons[btn].create_frame(self.win, LIGHT_BLUE)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    # execute buttons
                    if self.buttons['previous'].overlap(mx, my):
                        self.index -= 1
                    elif self.buttons['next'].overlap(mx, my):
                        self.index += 1
                    elif self.overlap(mx, my, self.close[0], self.close[1], self.close[2], self.close[3]):
                        is_running = False
            
            if self.index >= len(self.contents):
                is_running = False
            
            pygame.display.update()
        