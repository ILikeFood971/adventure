import pygame

from cpsc111.player import Player
from cpsc111.room import RoomManager
from cpsc111.settings import BACKGROUND, LOGICAL_H, LOGICAL_W, SCALE


def main() -> None:
    pygame.init()
    window = pygame.display.set_mode((LOGICAL_W * SCALE, LOGICAL_H * SCALE))
    logical = pygame.Surface((LOGICAL_W, LOGICAL_H))
    clock = pygame.time.Clock()
    dt = 0

    pygame.display.set_caption("Json test area")
    room_manager = RoomManager()
    starting_area = room_manager.get_room("starting_area")

    player = Player("", LOGICAL_W // 2, LOGICAL_H // 2)
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        logical.fill(BACKGROUND)

        player.update(dt, starting_area.walls)
        player.draw(logical)

        for wall in starting_area.walls:
            wall.draw(logical)

        pygame.transform.scale(logical, window.get_size(), window)
        pygame.display.flip()
        dt = clock.tick(60) / 1000  # limits FPS to 60


if __name__ == "__main__":
    main()
