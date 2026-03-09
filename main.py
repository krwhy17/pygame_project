import pygame
from game2 import Game2
from game1 import Game1
from setting import *
from start_menu import Start_menu
from tutorial import *

if __name__ == '__main__':
    # initialization
    pygame.init()
    # set the window
    pygame.display.set_caption("極地守護犬")
    pygame.time.Clock().tick(FPS)
    
    start = True
    stop = False
    is_running = True
    #gameover = False
    
    #supply = initial_supply
    difficulty = 1
    correctCount = 0
    last_supply_level = 0
    
    tutorial = Tutorial()
    tutorial.run()
    
    while is_running:
        if start or stop:
            stop = False
            start_menu = Start_menu()
            start, music_vol = start_menu.draw_menu()
            difficulty = 1
            correctCount = 0
            last_supply_level = 0
        
        elif not stop:
            game1 = Game1(difficulty, correctCount, music_vol)
            correctCount, stop, music_vol = game1.run()
            game2 = Game2(correctCount, last_supply_level, difficulty, music_vol)
            difficulty, stop, start, last_supply_level, music_vol  = game2.update()  #gameover
            game2.draw()
            
        if difficulty >3:
#             final = FinalOutcome()
#             difficulty += 1
#         elif difficulty >3 or gameover:
#             final.show()
#             difficulty = 1
#             start = True
#             stop = False
            difficulty = 1
            last_supply_level = 0
            correctCount = 0
            start = True
            stop = False

    pygame.quit()
