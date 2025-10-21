from pygame import *
class ShouDu:
    def __init__(self, zhenying, shuangfang):
        self.zhenying = zhenying
        self.shengming = 20
        self.image = image.load("shoudu.png")
        self.rect = self.image.get_rect()
        self.rect.centerx = shuangfang.rect[0]
        self.rect.centery = shuangfang.rect[1]
        self.shuangfang = shuangfang
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def kill(self, gongji_num):
        self.shengming -= gongji_num
        if self.shengming <= 0:
            self.shuangfang.game.game_over()