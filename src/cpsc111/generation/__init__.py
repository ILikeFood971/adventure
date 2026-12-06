import random

from cpsc111.generation.interior import generate_interior
from cpsc111.generation.layout import build_layout
from cpsc111.generation.regions import (
    COLORS,
    REGION_COUNT,
    REGION_STYLES,
    assign_regions,
)
from cpsc111.room import Room
from cpsc111.walls import Wall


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
