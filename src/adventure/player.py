import pygame
import random

from adventure.entity import Entity
from adventure.settings import PLAYER_SIZE, PLAYER_SPEED, LOGICAL_H, LOGICAL_W


class Player(Entity):
    def __init__(self, x: int, y: int):
        rect = pygame.Rect(x, y, PLAYER_SIZE, PLAYER_SIZE)
        sprite = pygame.Surface((PLAYER_SIZE, PLAYER_SIZE))
        super().__init__(rect, sprite)
        self.pos = pygame.Vector2(x, y)
        self.set_color((255, 255, 255))

        self.hp = 6
        self.max_hp = 6
        self.hit_cooldown = 1.5
        self.regen_timer = 0.0

    def move_to(self, x, y):
        self.pos.update(x, y)
        self.rect.topleft = (x, y)

    def update(self, dt, walls):
        if self.hit_cooldown  > 0:
            self.hit_cooldown -= dt

        if 0 < self.hp < self.max_hp:
            self.regen_timer += dt
            if self.regen_timer >= 5.0:
                self.hp += 1
                self.regen_timer = 0.0
        else:
            self.regen_timer = 0.0
            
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

            

    def take_damage(self, amount: int = 1, hit_chance: float = 1.0) -> None:
        if self.hit_cooldown > 0 or self.hp <= 0:
            return

        self.hit_cooldown = random.uniform(1.0, 2.0)
        if random.random() > 0.5:
            print(f"Miss {int(hit_chance * 100)}%)")
            return
        
        self.hp -= amount
        self.regen_timer = 0.0

       #test if boss hits player
        print(f"BOSS HIT PLAYER", self.hp)