import pygame
from adventure.settings import LOGICAL_H,LOGICAL_W
from adventure.boss import *

#// checks to see if the bosses are dead //#
def check_all_bosses_defeated(bosses:list) -> bool:
    return all(not boss.is_alive for boss in bosses)

def draw_end(surface: pygame.Surface, title: str, color: tuple[int, int, int]) -> None:
    overlay = pygame.Surface((LOGICAL_W, LOGICAL_H), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 150))
    surface.blit(overlay, (0, 0))

#// YOU WIN / GAME OVER //#
    title_font = pygame.font.SysFont(None, 32)
    title_surf = title_font.render(title, True, color)
    title_rect = title_surf.get_rect(center=(LOGICAL_W // 2, LOGICAL_H // 2 - 10))
    surface.blit(title_surf, title_rect)

#// redo or new seed //#
    sub_font = pygame.font.SysFont(None, 16)
    same_seed = sub_font.render("R: Retry Same Seed", True, (220, 220, 220))
    same_rect = same_seed.get_rect(center=(LOGICAL_W // 2, LOGICAL_H // 2 + 8))
    surface.blit(same_seed, same_rect)

    new_seed = sub_font.render("N: New Seed", True, (180, 220, 255))
    new_rect = new_seed.get_rect(center=(LOGICAL_W // 2, LOGICAL_H // 2 + 24))
    surface.blit(new_seed, new_rect)   