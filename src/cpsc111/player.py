import pygame

from cpsc111.entity import Entity
from cpsc111.settings import PLAYER_SIZE, PLAYER_SPEED


class Player(Entity):
    def __init__(self, room_id: str, x: int, y: int):
        rect = pygame.Rect(x, y, PLAYER_SIZE, PLAYER_SIZE)
        sprite = pygame.Surface((PLAYER_SIZE, PLAYER_SIZE))
        super().__init__(room_id, rect, sprite)
        self.pos = pygame.Vector2(x, y)
        self.set_color((255, 255, 255))

    def set_color(self, color):
        self.sprite.fill(color)

    def update(self, dt):
        keys = pygame.key.get_pressed()
        dx = keys[pygame.K_d] - keys[pygame.K_a]
        dy = keys[pygame.K_s] - keys[pygame.K_w]

        self.pos.x += dx * PLAYER_SPEED * dt
        self.pos.y += dy * PLAYER_SPEED * dt
        self.rect.x = round(self.pos.x)
        self.rect.y = round(self.pos.y)
