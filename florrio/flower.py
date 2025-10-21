import pygame
from typing import Dict, Any
from petal import Petal

class Flower:
    SIZE = 50
    def __init__(self, x, y, game):
        flowerpictures : Dict[str, Dict[str, Any]] = {"normal": {"image": pygame.image.load("images/flower_normal.png"),}, "attack": {"image": pygame.image.load("images/flower_attack.png")}, "dead": {"image": pygame.image.load("images/flower_dead.png")}}
        flowerpictures["normal"]["image"] = pygame.transform.scale(flowerpictures["normal"]["image"], (self.SIZE,self.SIZE))
        flowerpictures["attack"]["image"] = pygame.transform.scale(flowerpictures["attack"]["image"], (self.SIZE,self.SIZE))
        flowerpictures["dead"]["image"] = pygame.transform.scale(flowerpictures["dead"]["image"], (self.SIZE,self.SIZE))
        flowerpictures["normal"]["rect"] = flowerpictures["normal"]["image"].get_rect()
        flowerpictures["attack"]["rect"] = flowerpictures["attack"]["image"].get_rect()
        flowerpictures["dead"]["rect"] = flowerpictures["dead"]["image"].get_rect()
        self.x = x
        self.y = y
        self.nx = -2000
        self.ny = -1346
        self.flowerpictures = flowerpictures
        self.state = "normal"
        self.flowerpictures[self.state]["rect"].center = (x, y)
        self.game = game
        self.petalspeed = 1
        self.petals : list[Petal] = [Petal(self.x, self.y, "basic", i , 5 , (1.5*self.SIZE) if self.state == "normal" else (2*self.SIZE if self.state == "attack" else self.SIZE*1.2), self.game) for i in range(5)]
    def draw(self):
        self.game.screen.blit(self.flowerpictures[self.state]["image"], self.flowerpictures[self.state]["rect"])
        for petal in self.petals:
            petal.draw()

    def update(self, state):
        self.state = state
        self.flowerpictures[self.state]["rect"].center = (self.x, self.y)
        for petal in self.petals:
            petal.updatedist((1.5*self.SIZE) if self.state == "normal" else (2*self.SIZE if self.state == "attack" else self.SIZE*1.2))

    def petalrotate(self):
        for petal in self.petals:
            petal.rotate(self.petalspeed)

    def appendpetal(self, petaltype):
        petal = Petal(self.x, self.y, petaltype, len(self.petals), 5 , (1.5*self.SIZE) if self.state == "normal" else (2*self.SIZE if self.state == "attack" else self.SIZE), self.game)
        self.petals.append(petal)
        for petal in self.petals:
            petal.updatesum(len(self.petals))

    def test_print_degress(self):
        for petal in self.petals:
            petal.test_print_degress()