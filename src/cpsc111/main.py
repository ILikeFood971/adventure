import json

import pygame

from cpsc111 import walls
from cpsc111.player import Player
from cpsc111.settings import BACKGROUND, LOGICAL_H, LOGICAL_W, SCALE

pygame.init()
window = pygame.display.set_mode((LOGICAL_W * SCALE, LOGICAL_H * SCALE))
logical = pygame.Surface((LOGICAL_W, LOGICAL_H))
clock = pygame.time.Clock()
dt = 0

pygame.display.set_caption("Json test area")
with open("src/cpsc111/test_area.json", "r") as f:
    test_area = json.load(f)

tile_size = test_area["level_size"]
test_area = test_area["test_area"]

player = Player("", LOGICAL_W // 2, LOGICAL_H // 2)
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    player.update(dt)

    logical.fill(BACKGROUND)
    walls.draw(logical, test_area, tile_size)
    player.draw(logical)
    pygame.transform.scale(logical, window.get_size(), window)
    pygame.display.flip()

    dt = clock.tick(60) / 1000  # limits FPS to 60
