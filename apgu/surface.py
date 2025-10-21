import pygame
from .__init__ import Coordinate, ColorValue
from .baseui import BaseUI
class Surface(pygame.Surface):
    def __init__(self, size:Coordinate, flags:int=0, depth:int=0, masks:ColorValue|None=None):
        super().__init__(size, flags, depth, masks)
        self.fill((255, 255, 255))

    def fill(self, color,rect=None,special_flags=0):
        return super().fill(color,rect,special_flags)
    
    def blit(self, source:BaseUI|pygame.Surface, dest, area=None, special_flags=0):
        return source.blit(self, dest, area, special_flags) if isinstance(source, BaseUI) else super().blit(source, dest, area, special_flags)  
    
    def surface(surface:pygame.Surface):
        return Surface(surface.get_size(), surface.get_flags(), surface.get_bitsize(), surface.get_masks())