import json
from enum import Enum
from pathlib import Path

from cpsc111.walls import Wall


class Room:
    def __init__(
        self, room_id: str, walls: list[Wall], neighbors: dict[Direction, str]
    ) -> None:
        self.room_id = room_id
        self.walls = walls
        self.neighbors = neighbors

    @classmethod
    def _from_json(cls, room_json: dict, manager: RoomManager) -> Room:
        walls = []
        for y, row in enumerate(room_json["layout"]):
            for x, char in enumerate(row):
                if char == "1":
                    walls.append(Wall(room_json["room_id"], x, y))

        neighbors: dict[Direction, str] = {}
        for neighbor_json in room_json["neighbors"]:
            direction = Direction(neighbor_json["direction"])

            neighbhor_id = neighbor_json["room_id"]
            neighbors[direction] = neighbhor_id

        return cls(room_json["room_id"], walls, neighbors)


class RoomManager:
    def __init__(self) -> None:
        self._rooms: dict[str, Room] = {}

    def get_room(self, room_id: str):
        if room_id in self._rooms:
            return self._rooms[room_id]
        else:
            with open(Path(__file__).parent / f"areas/{room_id}.json", "r") as f:
                room = Room._from_json(json.load(f), self)
                self._rooms[room_id] = room
                return room


class Direction(Enum):
    UP = "up"
    RIGHT = "right"
    DOWN = "down"
    LEFT = "left"
