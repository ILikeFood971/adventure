import pygame

from adventure.player import Player
from adventure.room import Direction, Room
from adventure.settings import LOGICAL_H, LOGICAL_W
from adventure.boss import *
from adventure.item import *
from adventure.winover import check_all_bosses_defeated, draw_end


class World:
    def __init__(self, rooms: dict[str, Room], start_room_id: str, seed: int) -> None:
        self.rooms = rooms
        self.current_room = rooms[start_room_id]
        self.player = Player(LOGICAL_W // 2, LOGICAL_H // 2)
        self.bosses = create_bosses(rooms,start_room_id, seed, count = 3)
        self.sword = create_sword(rooms, start_room_id, seed)
        self.drop_cooldown = 0.0
        self.game_won = False

    def update(self, dt: float) -> None:
        if self.player.hp <= 0 or self.game_won:
            return
        
        if self.drop_cooldown > 0:
            self.drop_cooldown -= dt

        self.player.update(dt, self.current_room.walls)
        self._handle_screen_edges()
        self._update_sword()

        for boss in self.bosses:
            boss.update(dt, self)

            if (
                boss.is_alive and self.rooms[boss.room_id] == self.current_room
                and self.player.rect.colliderect(boss.hitbox)
            ):
                self.player.take_damage(1,boss.hit_chance)

        if check_all_bosses_defeated(self.bosses):
            self.game_won = True

    def _update_sword(self)-> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_SPACE] and self.sword.with_player is not None and self.drop_cooldown <= 0:
            self.sword.drop()
            self.drop_cooldown = 0.3

        if (
            self.sword.with_player is None
            and self.rooms[self.sword.room_id] == self.current_room
            and self.drop_cooldown <= 0
            and self.player.rect.colliderect(self.sword.rect)
        ):
            self.sword.pickup(self.player)

        self.sword.update()
        if self.sword.with_player is not None:
            for boss in self.bosses:
                if boss.is_alive and self.rooms[boss.room_id] == self.current_room:
                    if self.sword.rect.colliderect(boss.rect):
                        boss.take_damage(0.3)

    def draw(self, surface: pygame.Surface) -> None:
        for wall in self.current_room.walls:
            wall.draw(surface)

        self.player.draw(surface)

        if self.rooms[self.sword.room_id] == self.current_room:
            self.sword.draw(surface)

        for boss in self.bosses:
            boss.draw(surface, self)
        
        for i in range(self.player.hp):
            player_health = pygame.Rect((3 + i * 8, 1, 6, 6))
            pygame.draw.rect(surface, (219, 219, 219), player_health)
            pygame.draw.rect(surface, (0, 0, 0), player_health, 1)            

        if self.game_won:
            draw_end(surface, "YOU WIN!", (255, 215, 0))
        elif self.player.hp <= 0:
            draw_end(surface, "GAME OVER", (255, 50, 50))

    def _handle_screen_edges(self) -> None:
        # sides without a neighbor are solid, so there is always a neighbor when player reaches screen edge
        rect = self.player.rect
        x, y = rect.x, rect.y

        if rect.right <= 0:
            direction = Direction.LEFT
            x = LOGICAL_W - rect.width
        elif rect.left >= LOGICAL_W:
            direction = Direction.RIGHT
            x = 0
        elif rect.bottom <= 0:
            direction = Direction.UP
            y = LOGICAL_H - rect.height
        elif rect.top >= LOGICAL_H:
            direction = Direction.DOWN
            y = 0
        else:
            return

        next_room_id = self.current_room.neighbors[direction]
        self.current_room = self.rooms[next_room_id]
        self.player.move_to(x, y)

        if self.sword.with_player is not None:
            self.sword.room_id = next_room_id