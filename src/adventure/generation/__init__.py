import random

from adventure.generation.interior import generate_interior
from adventure.generation.layout import build_layout
from adventure.generation.regions import (
    COLORS,
    REGION_COUNT,
    REGION_STYLES,
    assign_regions,
)
from adventure.room import Room
from adventure.walls import Wall


def generate_rooms(seed: int) -> dict[str, Room]:
    rng = random.Random(seed)

    neighbors = build_layout(rng)
    region_of_room = assign_regions(neighbors, rng)
    region_colors = rng.sample(COLORS, REGION_COUNT)

    rooms = {}
    for room_id in neighbors:
        region = region_of_room[room_id]
        style = REGION_STYLES[region]
        color = region_colors[region]

        grid = generate_interior(style, neighbors[room_id], rng)

        walls = []
        for y, row in enumerate(grid):
            for x, is_wall in enumerate(row):
                if is_wall:
                    walls.append(Wall(x, y, color))

        rooms[room_id] = Room(room_id, walls, neighbors[room_id])
    return rooms
