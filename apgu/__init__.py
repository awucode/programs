import pygame
import typing
pygame.init()
pygame.font.init()
from . import surface,baseui,display

Coordinate = typing.Union[typing.Tuple[float, float], typing.Sequence[float], pygame.Vector2]
ColorValue = typing.Tuple[int, int, int] | typing.Tuple[int, int, int, int] | int | str | typing.Sequence[int] | pygame.Color

