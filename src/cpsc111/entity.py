import pygame


class Entity:
    def __init__(self, rect: pygame.Rect, sprite: pygame.Surface):
        self.rect = rect
        self.sprite = sprite

    def draw(self, surface: pygame.Surface) -> None:
        if self.sprite:
            surface.blit(self.sprite, self.rect)

    def set_color(self, color):
        self.sprite.fill(color)



