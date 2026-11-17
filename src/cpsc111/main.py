import json
from pathlib import Path

import pygame

from cpsc111 import walls
from cpsc111.player import *
from cpsc111.settings import BACKGROUND, LOGICAL_H, LOGICAL_W, SCALE


def main() -> None:
    pygame.init()
    window = pygame.display.set_mode((LOGICAL_W * SCALE, LOGICAL_H * SCALE))
    logical = pygame.Surface((LOGICAL_W, LOGICAL_H))
    clock = pygame.time.Clock()
    dt = 0

    pygame.display.set_caption("Json test area")
    with open(Path(__file__).parent / "test_area.json", "r") as f:
        test_area = json.load(f)

    room = test_area["room_id"]
    test_area = walls.from_json(room, test_area["layout"])

    player = Player("", LOGICAL_W // 2, LOGICAL_H // 2)
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        logical.fill(BACKGROUND)

        player.update(dt, test_area)
        player.draw(logical)

        for wall in test_area:
            wall.draw(logical)

        pygame.transform.scale(logical, window.get_size(), window)
        pygame.display.flip()
        dt = clock.tick(60) / 1000  # limits FPS to 60


if __name__ == "__main__":
    main()
