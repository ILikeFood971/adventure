import pygame, cpsc111.player as player

pygame.init()
window = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
dt = 0

player.init(window)
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

  
    window.fill("black")

    player.update(dt, pygame.time.get_ticks())

    player.draw(window)
    pygame.display.flip()
    
    dt = clock.tick(60) / 1000 # limits FPS to 60
    