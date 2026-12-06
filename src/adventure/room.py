from enum import Enum

from adventure.walls import Wall

START_ROOM_ID = "starting_area"


class Direction(Enum):
    # (dx, dy), y increases going down
    UP = (0, -1)
    RIGHT = (1, 0)
    DOWN = (0, 1)
    LEFT = (-1, 0)

    @property
    def opposite(self) -> Direction:
        dx, dy = self.value
        return Direction((-dx, -dy))


class Room:
    def __init__(
        self, room_id: str, walls: list[Wall], neighbors: dict[Direction, str]
    ) -> None:
        self.room_id = room_id
        self.walls = walls
        self.neighbors = neighbors
