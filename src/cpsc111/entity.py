import pygame


class Entity:
    def __init__(self, room_id: str, rect: pygame.Rect, sprite: pygame.Surface):
        self.room_id = room_id
        self.rect = rect
        self.sprite = sprite

    def draw(self, surface: pygame.Surface) -> None:
        if self.sprite:
            surface.blit(self.sprite, self.rect)

    def set_color(self, color):
        self.sprite.fill(color)



