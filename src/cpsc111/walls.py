import pygame

walls = []

def draw(window, test_area, tile_size):
    for y, row in enumerate(test_area):
        for x, char in enumerate(row):
            if char == "1":
                wall = pygame.Rect(x * tile_size, y * tile_size, tile_size, tile_size)
                walls.append(wall)
                pygame.draw.rect(window, "blue", wall)