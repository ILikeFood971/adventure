import pygame

from adventure.entity import Entity
from adventure.settings import TILE_H, TILE_W


class Wall(Entity):
    def __init__(self, grid_x: int, grid_y: int, color: tuple[int, int, int]):
        rect = pygame.Rect(TILE_W * grid_x, TILE_H * grid_y, TILE_W, TILE_H)
        sprite = pygame.Surface((TILE_W, TILE_H))
        super().__init__(rect, sprite)
        self.set_color(color)
