import pygame

player_x = 0
player_y = 0
speed = 200

PLAYER_Y_OFFSET = 75
PLAYER_SIZE = 50

def init (window):
    global player_x, player_y
    player_x = window.width / 2
    player_y = window.height - PLAYER_Y_OFFSET

def update(dt, time):
    global player_x, player_y
    keys = pygame.key.get_pressed()

    if keys[pygame.K_d]:
        player_x += speed * dt
    if keys[pygame.K_a]:
        player_x -= speed * dt
    if keys[pygame.K_w]:
        player_y -= speed * dt
    if keys[pygame.K_s]:
        player_y += speed * dt


def draw(window):
    pygame.draw.rect(window, ("white"), (player_x, player_y, PLAYER_SIZE, PLAYER_SIZE))
