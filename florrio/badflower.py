import pygame
import random

types : dict = {"bug":{"image":pygame.transform.scale(pygame.image.load("images/badflowers/bug.png"), (60, 60)), "speed":10, "health":(lambda: 100), "probability":1/600}}

class BadFlower:
    def __init__(self, type_t, range_x, range_y, game):
        self.type = type_t
        self.image = types[type_t]["image"]
        self.speed = types[type_t]["speed"]
        self.health = types[type_t]["health"]
        self.x = random.randint(range_x[0], range_x[1]) + game.flower.nx + 2000
        self.y = random.randint(range_y[0], range_y[1]) + game.flower.ny + 1346
        self.rect = self.image.get_rect()
        self.rect.center = (self.x, self.y)
        self.game = game

    def draw(self):
        self.rect.center = (self.x, self.y)
        self.game.screen.blit(self.image, self.rect)

    def update_position(self, x,y):
        self.x += x
        self.y += y
        self.rect.center = (self.x, self.y)

def badflower_update(type_t, range_x, range_y, game):
    return BadFlower(type_t, range_x, range_y, game) if random.random() < types[type_t]["probability"] else None