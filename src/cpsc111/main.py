import pygame

from cpsc111.settings import BACKGROUND, LOGICAL_H, LOGICAL_W, SCALE
from cpsc111.world import World


def main() -> None:
    pygame.init()
    window = pygame.display.set_mode((LOGICAL_W * SCALE, LOGICAL_H * SCALE))
    logical = pygame.Surface((LOGICAL_W, LOGICAL_H))
    clock = pygame.time.Clock()
    dt = 0

    pygame.display.set_caption("Json test area")
    world = World("starting_area")
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        logical.fill(BACKGROUND)

        world.update(dt)
        world.draw(logical)

        pygame.transform.scale(logical, window.get_size(), window)
        pygame.display.flip()
        dt = clock.tick(60) / 1000  # limits FPS to 60


if __name__ == "__main__":
    main()
