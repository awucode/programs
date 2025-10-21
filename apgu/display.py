import pygame
from . import surface

def set_mode(width, height):
    return surface.Surface.surface(pygame.display.set_mode((width, height)))

def update():
    pygame.display.update()