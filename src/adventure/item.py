import pygame
import random

from adventure.entity import Entity
from adventure.player import Player
from adventure.settings import *

OFFSET = pygame.Vector2((-10, -10))



class Item(Entity):
    with_player: None | Player = None

    def __init__(self, room_id: str, x: int, y: int, sprite: pygame.Surface):
        rect = pygame.Rect(x, y, sprite.width, sprite.height)
        super().__init__(rect, sprite)
        self.room_id = room_id
        self.pos = pygame.Vector2(x, y)
        # self.set_color((255, 255, 0))

    def set_color(self, color):
        self.sprite.fill(color)

    def pickup(self, player: Player):
        self.with_player = player

    def drop(self):
        self.with_player = None

    def update(self):
        if self.with_player is not None:
            self.pos = self.with_player.pos + OFFSET
            self.rect.x = round(self.pos.x)
            self.rect.y = round(self.pos.y)

def create_sword(rooms: dict, start_room_id: str, seed: int) -> Item:
    rng = random.Random(seed + 1)

    sword_img = pygame.image.load("assets/sword.png").convert_alpha()
    sword_sprite = pygame.transform.scale_by(sword_img, SWORD_SIZE)

    other_rooms = [r for r in rooms.keys() if r !=start_room_id]
    sword_room = rng.choice(other_rooms) if other_rooms else start_room_id

    walls = rooms[sword_room].walls
    start_x = LOGICAL_W // 2
    start_y = LOGICAL_H // 2

    w = sword_sprite.get_width()
    h = sword_sprite.get_height()

    for _ in range(100):
        test_x = rng.randint(20, LOGICAL_W - w - 20)
        test_y = rng.randint(20, LOGICAL_H - h - 20)
        test_rect = pygame.Rect(test_x, test_y, w, h)

        if not any(test_rect.colliderect(wall.rect) for wall in walls):
            start_x = test_x
            start_y = test_y
            break

    return Item(sword_room, start_x, start_y, sword_sprite)
        
