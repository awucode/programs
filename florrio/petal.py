import pygame
import math

class Petal:
    def __init__(self, x, y, type, i, sum, distance, game):
        self.type = type
        self.image = pygame.transform.scale(pygame.image.load("images/petals/" + type + ".png"), (20, 20))
        self.rect = self.image.get_rect()
        self.game = game
        self.degress = 360 / sum * i
        self.i = i
        atan = math.radians(self.degress)
        self.center_x = x
        self.center_y = y
        self.rect.x = x + math.cos(atan) * distance
        self.rect.y = y + math.sin(atan) * distance
        self.distance = distance
        self.sum = sum

    def draw(self):
        # print(self.rect.x, self.rect.y)
        surface = self.game.screen
        
        #self.image = pygame.transform.rotate(self.image, self.degress)
        surface.blit(self.image, self.rect)


    def rotate(self, speed):
        self.degress = (self.degress + speed) % 360  # 角度制取模，避免过大
        self._update_position()
        #print(self.degress)

    def updatesum(self, sum):
        if self.sum != sum:
            self.sum = sum
            self.degress = 360 * self.i / sum
            self._update_position()

    def updatedist(self, distance):
        if self.distance != distance:
            self.distance = distance
            self._update_position()

    def _update_position(self):
        atan = math.radians(self.degress)
        self.rect.x = self.center_x + math.cos(atan) * self.distance
        self.rect.y = self.center_y + math.sin(atan) * self.distance


    def test_print_degress(self):
        print(self.degress)