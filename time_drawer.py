
def draw_time(self, surf):
    # draw time
    pygame.draw.rect(surf, BLACK, [0, WIN_HEIGH T -40, 80, 40])
    minute = self.game_time // 60
    second = self.game_time % 60
    if second < 10:
        time_text = self.font.render(f"{minute}:0{second}", True, (255, 255, 255))
    else:
        time_text = self.font.render(f"{minute}:{second}", True, (255, 255, 255))
    time_rect = time_text.get_rect()
    time_rect.center = (40, WIN_HEIGHT - 20)
    surf.blit(time_text, time_rect)