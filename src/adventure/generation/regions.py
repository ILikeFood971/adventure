import random

from adventure.room import START_ROOM_ID, Direction

# REGION_STYLES[0] is always the start room's region
REGION_STYLES = ["open", "maze", "open", "maze", "open"]
REGION_COUNT = len(REGION_STYLES)

COLORS = [
    (190, 150, 20),
    (70, 140, 50),
    (50, 70, 190),
    (130, 50, 160),
    (200, 100, 30),
    (180, 40, 40),
    (30, 130, 130),
]


def assign_regions(
    neighbors: dict[str, dict[Direction, str]], rng: random.Random
) -> dict[str, int]:
    other_rooms = []
    for room_id in neighbors:
        if room_id != START_ROOM_ID:
            other_rooms.append(room_id)
    first_rooms = [START_ROOM_ID] + rng.sample(other_rooms, REGION_COUNT - 1)

    region_of_room = {}
    queue = []  # FIFO list
    for region in range(REGION_COUNT):
        room_id = first_rooms[region]
        region_of_room[room_id] = region
        queue.append(room_id)

    # breadth-first search out from each region's first room
    while len(queue) > 0:
        room_id = queue.pop(0)
        for neighbor_id in neighbors[room_id].values():
            if neighbor_id not in region_of_room:
                region_of_room[neighbor_id] = region_of_room[room_id]
                queue.append(neighbor_id)

    return region_of_room
