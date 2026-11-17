import pygame

from cpsc111.entity import Entity
from cpsc111.settings import TILE_H, TILE_W


class Wall(Entity):
    def __init__(self, room_id: str, grid_x: int, grid_y: int):
        rect = pygame.Rect(TILE_W * grid_x, TILE_H * grid_y, TILE_W, TILE_H)
        sprite = pygame.Surface((TILE_W, TILE_H))
        super().__init__(room_id, rect, sprite)
        self.set_color((255, 0, 0))


def from_json(room_id: str, json: dict) -> list[Wall]:
    walls = []
    for y, row in enumerate(json):
        for x, char in enumerate(row):
            if char == "1":
                walls.append(Wall(room_id, x, y))

    return walls
