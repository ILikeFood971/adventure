import pygame

from cpsc111.entity import Entity
from cpsc111.player import Player


class Item(Entity):
    def __init__(self, room_id: str, x: int, y: int, sprite: pygame.Surface):
        rect = pygame.Rect(x, y, sprite.width, sprite.height)
        super().__init__(room_id, rect, sprite)
        self.pos = pygame.Vector2(x, y)
        self.set_color((255, 255, 0))

        self.with_player = None

    def set_color(self, color):
        self.sprite.fill(color)

    def pickup(self, player: Player):
        self.with_player = player

    def drop(self):
        self.with_player = None

    def update(self, dt):
        pass  # TODO
