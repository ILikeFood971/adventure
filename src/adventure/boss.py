import random
import pygame
from adventure.settings import *

class Boss:
    #//boss setup
    def __init__(self,x,y,room_id, behavior, speed, hp, image_path,hit_chance = 0.7):
        #// loads the boss image with transparency, and crops it //#
        bossimage = pygame.image.load(image_path).convert_alpha()
        bossimage = bossimage.subsurface(bossimage.get_bounding_rect())
        self.base_sprite = pygame.transform.scale_by(bossimage, 1)
        self.sprite = self.base_sprite

        self.pos = pygame.Vector2(x,y)
        

        #// Boss hitbox //#
        self.rect = self.sprite.get_rect()
        self.rect.topleft = (x,y)
        self.hitbox = self.rect.inflate(-4, -4)

        #// boss stats //#
        self.room_id = room_id
        self.behavior = behavior
        self.speed = speed
        self.hp = hp
        self.max_hp = hp
        self.hit_cooldown = 0.0
        self.is_alive = True

        #// boss cooldown timers etc //#
        self.hit_cooldown = 0.0
        self.attack_pause = 0.0
        self.hit_chance = hit_chance
        self.move_timer = 0
        self.move_x = 1
        self.move_y = 1


    def update(self, dt, world):
        # print(f"Boss test Behavior:", self.behavior, "Pos:", self.rect.topleft)
        #// skips all the updates if the boss is dead :) //#
        if not self.is_alive:
            return

        if self.hit_cooldown > 0:
            self.hit_cooldown -= dt

        if self.attack_pause > 0:
            self.attack_pause -= dt
            return 
        #// only moves if the player is in the same room as the boss //#
        if not self.is_alive or world.rooms[self.room_id] != world.current_room:
            return

        dx = 0
        dy = 0

        dist_x = world.player.rect.centerx - self.rect.centerx
        dist_y = world.player.rect.centery - self.rect.centery
        distance = (dist_x ** 2 + dist_y ** 2) ** 0.5

        #// behavior CHASE - follows the player around, no matter the distance. //#
        if self.behavior == "chase" or distance < 45:
            if self.rect.x < world.player.rect.centerx - 4:
                dx = self.speed
            elif self.rect.x > world.player.rect.centerx + 4:
                dx = -self.speed

            if self.rect.y < world.player.rect.centery - 4:
                dy = self.speed
            elif self.rect.y > world.player.rect.centery + 4:
                dy = -self.speed
                
        #// behavior WANDER -  wanders around the room till the player gets close enough to attack. //#
        elif self.behavior == "wander":
            self.move_timer += dt
            if self.move_timer >= 1.5:
                self.move_timer = 0
                self.move_x = random.choice([-1,1])
                self.move_y = random.choice([-1,1])
            dx = self.move_x * self.speed
            dy = self.move_y * self.speed
     
        self.pos.x += dx * dt
        self.pos.y += dy * dt
        self.rect.topleft = (round(self.pos.x), round(self.pos.y))
        self.hitbox.center = self.rect.center

        if self.rect.left < 0:
            self.rect.left = 0
            self.pos.x = 0
            self.move_x *= -1
        elif self.rect.right > LOGICAL_W:
            self.rect.right = LOGICAL_W
            self.pos.x = self.rect.x
            self.move_x *= -1

        if self.rect.top < 0:
            self.rect.top = 0
            self.pos.y = 0
            self.move_y *= -1
        elif self.rect.bottom > LOGICAL_H:
            self.rect.bottom = LOGICAL_H
            self.pos.x = self.rect.x
            self.move_y *= -1        

            self.hitbox.center = self.rect.center           

        if dx < 0:
            self.sprite = pygame.transform.flip(self.base_sprite, True, False)
        elif dx > 0:
            self.sprite = self.base_sprite

    def take_damage(self,amount = 1):
        if self.hit_cooldown <= 0 and self.is_alive:
            self.hp -= amount
            self.hit_cooldown = 0.8

            if self.hp <= 0:
                self.is_alive = False

    def draw(self, surface, world):
        if self.is_alive and world.rooms[self.room_id] == world.current_room:
            surface.blit(self.sprite, self.rect)

            bar_width = self.rect.width
            bar_height = 4
            bar_x = self.rect.x
            bar_y = self.rect.y - 6
            
            #red
            pygame.draw.rect(surface,(180, 40, 40), (bar_x, bar_y, bar_width, bar_height))

            #green
            current_width = round(bar_width * (self.hp / self.max_hp))
            pygame.draw.rect(surface, (50, 220, 80), (bar_x, bar_y, current_width, bar_height))


def create_bosses(rooms, start_room_id, seed, count = 3):
    rng = random.Random(seed)

    boss_sprites = [
        "assets/boss_1.png",
        "assets/boss_2.png",
        "assets/boss_3.png",
    ]
    random_sprites = rng.sample(boss_sprites, count)

    other_rooms = [r for r in rooms.keys() if r != start_room_id]
    if not other_rooms:
        other_rooms = sorted(list(rooms.keys()))

    bosses = [] 

    for i in range(count):
        boss_room = rng.choice(other_rooms) if other_rooms else start_room_id
        behavior = rng.choice(["chase", "wander"])
        hp = rng.randint(2, 4)
        hit_chance = round(rng.uniform(0.30, 0.60), 2)
        bpath = random_sprites[i]
        
        walls = rooms[boss_room].walls
        start_x = LOGICAL_W // 2 - BOSS_SIZE // 2
        start_y = LOGICAL_H // 2 - BOSS_SIZE // 2

        #//a loop to make sure boss doesn't spawn in a wall//#
        for _ in range(100):
                test_x = rng.randint(20, LOGICAL_W - BOSS_SIZE - 20)
                test_y = rng.randint(20, LOGICAL_H - BOSS_SIZE - 20)
                test_rect = pygame.Rect(test_x, test_y, BOSS_SIZE, BOSS_SIZE)

                if not any(test_rect.colliderect(wall.rect) for wall in walls):
                    start_x = test_x
                    start_y = test_y
                    break
        bosses.append(Boss(start_x, start_y,boss_room, behavior, BOSS_SPEED, hp, bpath,hit_chance))
        
    return bosses
