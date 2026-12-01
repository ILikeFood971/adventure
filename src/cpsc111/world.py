import pygame

from cpsc111.player import Player
from cpsc111.room import Direction, RoomManager
from cpsc111.settings import LOGICAL_H, LOGICAL_W


class World:
    def __init__(self, start_room_id: str) -> None:
        self.room_manager = RoomManager()
        self.current_room = self.room_manager.get_room(start_room_id)
        self.player = Player(start_room_id, LOGICAL_W // 2, LOGICAL_H // 2)

    def update(self, dt: float) -> None:
        self.player.update(dt, self.current_room.walls)
        self._handle_screen_edges()

    def draw(self, surface: pygame.Surface) -> None:
        for wall in self.current_room.walls:
            wall.draw(surface)

        self.player.draw(surface)

    def _handle_screen_edges(self) -> None:
        rect = self.player.rect
        neighbors = self.current_room.neighbors

        if rect.left < 0 and Direction.LEFT not in neighbors:
            self.player.move_to(0, rect.y)
        if rect.right > LOGICAL_W and Direction.RIGHT not in neighbors:
            self.player.move_to(LOGICAL_W - rect.width, rect.y)
        if rect.top < 0 and Direction.UP not in neighbors:
            self.player.move_to(rect.x, 0)
        if rect.bottom > LOGICAL_H and Direction.DOWN not in neighbors:
            self.player.move_to(rect.x, LOGICAL_H - rect.height)

        if rect.right <= 0:
            direction, x, y = Direction.LEFT, LOGICAL_W - rect.width, rect.y
        elif rect.left >= LOGICAL_W:
            direction, x, y = Direction.RIGHT, 0, rect.y
        elif rect.bottom <= 0:
            direction, x, y = Direction.UP, rect.x, LOGICAL_H - rect.height
        elif rect.top >= LOGICAL_H:
            direction, x, y = Direction.DOWN, rect.x, 0
        else:
            return

        self.current_room = self.room_manager.get_room(neighbors[direction])
        self.player.move_to(x, y)
        self.player.room_id = self.current_room.room_id
