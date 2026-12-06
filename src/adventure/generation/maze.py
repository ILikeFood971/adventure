import random

from adventure.room import Direction
from adventure.settings import GRID_COLS, GRID_ROWS

# tile positions of the maze's wall lines, the middle cell lines up with the doors
WALL_LINES_X = [0, 4, 7, 12, 15, 19]
WALL_LINES_Y = [0, 3, 6, 9, 14, 17, 20, 23]

CELLS_ACROSS = len(WALL_LINES_X) - 1
CELLS_DOWN = len(WALL_LINES_Y) - 1


def make_maze_room(rng: random.Random) -> list[list[bool]]:
    grid = []
    for y in range(GRID_ROWS):
        row = []
        for x in range(GRID_COLS):
            is_wall_line = x in WALL_LINES_X or y in WALL_LINES_Y
            row.append(is_wall_line)
        grid.append(row)

    visited: list[tuple[int, int]] = []
    carve(grid, 0, 0, visited, rng)
    return grid


def carve(
    grid: list[list[bool]],
    cell_x: int,
    cell_y: int,
    visited: list[tuple[int, int]],
    rng: random.Random,
) -> None:
    """Recursively backtrack the grid to generate a perfect maze"""
    visited.append((cell_x, cell_y))

    directions = list(Direction)
    rng.shuffle(directions)

    for direction in directions:
        dx, dy = direction.value
        next_x = cell_x + dx
        next_y = cell_y + dy

        inside = 0 <= next_x < CELLS_ACROSS and 0 <= next_y < CELLS_DOWN
        if inside and (next_x, next_y) not in visited:
            remove_wall_between(grid, cell_x, cell_y, next_x, next_y)
            carve(grid, next_x, next_y, visited, rng)


def remove_wall_between(
    grid: list[list[bool]], ax: int, ay: int, bx: int, by: int
) -> None:
    if ay == by:  # The cells are side by side
        x = WALL_LINES_X[max(ax, bx)]  # Convert cell coordinate to tile coordinate
        for y in range(WALL_LINES_Y[ay] + 1, WALL_LINES_Y[ay + 1]):
            grid[y][x] = False
    else:  # The cells are vertical
        y = WALL_LINES_Y[max(ay, by)]
        for x in range(WALL_LINES_X[ax] + 1, WALL_LINES_X[ax + 1]):
            grid[y][x] = False
