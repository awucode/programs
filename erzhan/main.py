import pygame
from shuangfang import Shuangfang

class Game:
    CELL_SIZE = 200
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((self.CELL_SIZE*3, self.CELL_SIZE*3))
        self.clock = pygame.time.Clock()
        self.running = True
        self.wofang = Shuangfang(0,self)
        self.difang = Shuangfang(1,self)
        

    def run(self):
        while self.running:
            self.clock.tick(60)
            self.events()
            self.update()
            self.draw()

    def events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self):
        pass

    def draw(self):
        self.screen.fill((255, 255, 255))
        pygame.display.update()

    def game_over(self):
        self.running = False

    def huihe(self, zhenying):
        

if __name__ == '__main__':
    game = Game()
    game.run()