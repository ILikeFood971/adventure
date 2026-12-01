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

    def move_to(self, x, y):
        self.pos.update(x, y)
        self.rect.topleft = (x, y)

    def update(self, dt, walls):
      keys = pygame.key.get_pressed()
      dx = keys[pygame.K_d] - keys[pygame.K_a]
      dy = keys[pygame.K_s] - keys[pygame.K_w]
      # X axis collision detection
      self.pos.x += dx * PLAYER_SPEED * dt
      self.rect.x = round(self.pos.x)
      for wall in walls:
          if self.rect.colliderect(wall.rect):
              if dx > 0:
                  self.rect.right = wall.rect.left
              elif dx < 0:
                  self.rect.left = wall.rect.right
              self.pos.x = self.rect.x
      # Y axis collision detection
      self.pos.y += dy * PLAYER_SPEED * dt
      self.rect.y = round(self.pos.y)
      for wall in walls:
          if self.rect.colliderect(wall.rect):
              if dy > 0:
                  self.rect.bottom = wall.rect.top
              elif dy < 0:
                  self.rect.top = wall.rect.bottom
              self.pos.y = self.rect.y