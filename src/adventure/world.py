import pygame

from adventure.player import Player
from adventure.room import Direction, Room
from adventure.settings import LOGICAL_H, LOGICAL_W


class World:
    def __init__(self, rooms: dict[str, Room], start_room_id: str) -> None:
        self.rooms = rooms
        self.current_room = rooms[start_room_id]
        self.player = Player(LOGICAL_W // 2, LOGICAL_H // 2)

    def update(self, dt: float) -> None:
        self.player.update(dt, self.current_room.walls)
        self._handle_screen_edges()

    def draw(self, surface: pygame.Surface) -> None:
        for wall in self.current_room.walls:
            wall.draw(surface)

        self.player.draw(surface)

    def _handle_screen_edges(self) -> None:
        # sides without a neighbor are solid, so there is always a neighbor when player reaches screen edge
        rect = self.player.rect
        x, y = rect.x, rect.y

        if rect.right <= 0:
            direction = Direction.LEFT
            x = LOGICAL_W - rect.width
        elif rect.left >= LOGICAL_W:
            direction = Direction.RIGHT
            x = 0
        elif rect.bottom <= 0:
            direction = Direction.UP
            y = LOGICAL_H - rect.height
        elif rect.top >= LOGICAL_H:
            direction = Direction.DOWN
            y = 0
        else:
            return

        next_room_id = self.current_room.neighbors[direction]
        self.current_room = self.rooms[next_room_id]
        self.player.move_to(x, y)
