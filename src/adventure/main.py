import argparse
import random

import pygame

from adventure.generation import generate_rooms
from adventure.room import START_ROOM_ID
from adventure.settings import BACKGROUND, LOGICAL_H, LOGICAL_W, SCALE
from adventure.world import World


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=random.randrange(1_000_000))
    seed = parser.parse_args().seed
    print(f"Seed: {seed}")

    pygame.init()
    window = pygame.display.set_mode((LOGICAL_W * SCALE, LOGICAL_H * SCALE))
    logical = pygame.Surface((LOGICAL_W, LOGICAL_H))
    clock = pygame.time.Clock()
    dt = 0.0

    pygame.display.set_caption("Adventure")
    world = World(generate_rooms(seed), START_ROOM_ID, seed)
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and (world.game_won or world.player.hp <= 0):
                if event.key == pygame.K_r:
                    print(f"Restarting Seed: {seed}")
                    world = World(generate_rooms(seed), START_ROOM_ID, seed)
                elif event.key == pygame.K_n:
                    seed = random.randrange(1_000_000)
                    print(f"New Seed: {seed}")
                    world = World(generate_rooms(seed), START_ROOM_ID, seed)
                    
        logical.fill(BACKGROUND)

        world.update(dt)
        world.draw(logical)

        pygame.transform.scale(logical, window.get_size(), window)
        pygame.display.flip()
        dt = clock.tick(60) / 1000  # limits FPS to 60


if __name__ == "__main__":
    main()
