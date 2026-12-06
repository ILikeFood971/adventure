import random

from adventure.generation.maze import make_maze_room
from adventure.room import Direction
from adventure.settings import GRID_COLS, GRID_ROWS

# doors are always centered so they line up with the next room's door
DOOR_SIZE = 4
DOOR_COLUMNS = range(GRID_COLS // 2 - DOOR_SIZE // 2, GRID_COLS // 2 + DOOR_SIZE // 2)
DOOR_ROWS = range(GRID_ROWS // 2 - DOOR_SIZE // 2, GRID_ROWS // 2 + DOOR_SIZE // 2)

OBSTACLE_TRIES = 30
MAX_OBSTACLE_SIZE = 3

SPAWN_TILE = (GRID_COLS // 2, GRID_ROWS // 2)


def generate_interior(
    style: str, room_neighbors: dict[Direction, str], rng: random.Random
) -> list[list[bool]]:
    if style == "maze":
        grid = make_maze_room(rng)
    else:
        grid = make_empty_room()
        add_obstacles(grid, rng)

    for direction in room_neighbors:
        cut_door(grid, direction)
    return grid


def make_empty_room() -> list[list[bool]]:
    """Returns a room with a simple one tile thick box surrounding an empty inside"""
    grid = []
    for y in range(GRID_ROWS):
        row = []
        for x in range(GRID_COLS):
            is_edge = x == 0 or y == 0 or x == GRID_COLS - 1 or y == GRID_ROWS - 1
            row.append(is_edge)
        grid.append(row)
    return grid


def add_obstacles(grid: list[list[bool]], rng: random.Random) -> None:
    for _ in range(OBSTACLE_TRIES):
        width = rng.randint(1, MAX_OBSTACLE_SIZE)
        height = rng.randint(1, MAX_OBSTACLE_SIZE)
        left = rng.randint(1, GRID_COLS - 1 - width)
        top = rng.randint(1, GRID_ROWS - 1 - height)
        if can_place_obstacle(grid, left, top, width, height):
            for y in range(top, top + height):
                for x in range(left, left + width):
                    grid[y][x] = True


def can_place_obstacle(
    grid: list[list[bool]], left: int, top: int, width: int, height: int
) -> bool:
    for y in range(top, top + height):
        for x in range(left, left + width):
            if (x, y) == SPAWN_TILE:
                return False

    # obstacles can't touch any wall or other obstacle, so they can never fully block off part of the room
    for y in range(top - 1, top + height + 1):
        for x in range(left - 1, left + width + 1):
            if grid[y][x]:
                return False

    return True


def cut_door(grid: list[list[bool]], direction: Direction) -> None:
    if direction == Direction.LEFT:
        for y in DOOR_ROWS:
            grid[y][0] = False
    elif direction == Direction.RIGHT:
        for y in DOOR_ROWS:
            grid[y][GRID_COLS - 1] = False
    elif direction == Direction.UP:
        for x in DOOR_COLUMNS:
            grid[0][x] = False
    elif direction == Direction.DOWN:
        for x in DOOR_COLUMNS:
            grid[GRID_ROWS - 1][x] = False
