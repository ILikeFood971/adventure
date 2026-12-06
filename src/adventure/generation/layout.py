import random

from adventure.room import START_ROOM_ID, Direction

MAP_WIDTH = 6
MAP_HEIGHT = 5
ROOM_COUNT = 20
LOOP_CHANCE = 0.25


def build_layout(rng: random.Random) -> dict[str, dict[Direction, str]]:
    start_cell = (rng.randrange(MAP_WIDTH), rng.randrange(MAP_HEIGHT))
    room_at_cell = {start_cell: START_ROOM_ID}

    neighbors: dict[str, dict[Direction, str]] = {START_ROOM_ID: {}}

    while len(room_at_cell) < ROOM_COUNT:
        choices = []
        for cell in room_at_cell:
            for direction in Direction:
                next_cell = step(cell, direction)
                if is_on_map(next_cell) and next_cell not in room_at_cell:
                    choices.append((cell, direction, next_cell))

        old_cell, direction, new_cell = rng.choice(choices)
        new_room_id = "room_" + str(len(room_at_cell))
        room_at_cell[new_cell] = new_room_id
        neighbors[new_room_id] = {}
        connect(neighbors, room_at_cell[old_cell], direction, new_room_id)

    # Add some loops to randomly open neighbors.
    # Only checking RIGHT and DOWN so each pair is checked once
    for cell in room_at_cell:
        for direction in [Direction.RIGHT, Direction.DOWN]:
            next_cell = step(cell, direction)
            if next_cell not in room_at_cell:
                continue

            room_id = room_at_cell[cell]
            already_connected = direction in neighbors[room_id]
            if not already_connected and rng.random() < LOOP_CHANCE:
                connect(neighbors, room_id, direction, room_at_cell[next_cell])

    return neighbors


def connect(
    neighbors: dict[str, dict[Direction, str]],
    room_id: str,
    direction: Direction,
    other_room_id: str,
) -> None:
    neighbors[room_id][direction] = other_room_id
    neighbors[other_room_id][direction.opposite] = room_id


def step(cell: tuple[int, int], direction: Direction) -> tuple[int, int]:
    x, y = cell
    dx, dy = direction.value
    return (x + dx, y + dy)


def is_on_map(cell: tuple[int, int]) -> bool:
    x, y = cell
    return 0 <= x < MAP_WIDTH and 0 <= y < MAP_HEIGHT
