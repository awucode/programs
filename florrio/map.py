import pygame

class Map:
    def __init__(self, game):
        self.game = game
        self.map_image = pygame.transform.scale(pygame.image.load("images/bg.png"),(80,80))
        self.map_rect = self.map_image.get_rect()
        self.map_rect.center = (game.WIDTH-40,40)
        self.ks = [pygame.transform.scale(k,(k.get_size()[0] / 4400 * 80,k.get_size()[1] / 3092 * 80)) for k in self.game.ks]
        self.k_rects = [k.get_rect() for k in self.ks]
        for i in range(len(self.k_rects)):
            self.k_rects[i].center = (self.game.kposs[i][0] / 4400 * 80 + self.game.WIDTH - 90, self.game.kposs[i][1] / 3092 * 80 - 10)

    def draw(self):
        self.game.screen.blit(self.map_image, self.map_rect)
        for i in range(len(self.ks)):
            self.game.screen.blit(self.ks[i], self.k_rects[i])
