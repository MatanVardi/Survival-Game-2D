from settings import *

class Enemy(pygame.sprite.Sprite):
    def __init__(self, pos, groups, player, all_enemies, enemy_type, collision_sprites, speed):
        super().__init__(groups)
        self.enemy_type = enemy_type
        self.speed = speed

        if self.enemy_type == 1:
            self.animations = {
                "left": [
                    pygame.image.load("Assets/Sprites/enemies/enemy1/3.png").convert_alpha(),
                    pygame.image.load("Assets/Sprites/enemies/enemy1/4.png").convert_alpha(),
                    pygame.image.load("Assets/Sprites/enemies/enemy1/5.png").convert_alpha(),
                ],
                "right": [
                    pygame.image.load("Assets/Sprites/enemies/enemy1/0.png").convert_alpha(),
                    pygame.image.load("Assets/Sprites/enemies/enemy1/1.png").convert_alpha(),
                    pygame.image.load("Assets/Sprites/enemies/enemy1/2.png").convert_alpha(),
                ],
            }
            self.current_animation = "right"
            self.frames = self.animations[self.current_animation]

        elif self.enemy_type == 2:
            self.animations = [
                pygame.image.load("Assets/Sprites/enemies/enemy2/0.png").convert_alpha(),
                pygame.image.load("Assets/Sprites/enemies/enemy2/1.png").convert_alpha(),
                pygame.image.load("Assets/Sprites/enemies/enemy2/2.png").convert_alpha(),
                pygame.image.load("Assets/Sprites/enemies/enemy2/3.png").convert_alpha(),
            ]
            self.frames = self.animations

        elif self.enemy_type == 3:
            self.animations = [
                pygame.image.load("Assets/Sprites/enemies/enemy3/0.png").convert_alpha(),
                pygame.image.load("Assets/Sprites/enemies/enemy3/1.png").convert_alpha(),
                pygame.image.load("Assets/Sprites/enemies/enemy3/2.png").convert_alpha(),
                pygame.image.load("Assets/Sprites/enemies/enemy3/3.png").convert_alpha(),
            ]
            self.frames = self.animations

        self.current_frame = 0
        self.image = self.frames[self.current_frame]
        self.rect = self.image.get_rect(center=pos)
        self.position = pygame.Vector2(self.rect.center)
        self.player = player
        self.all_enemies = all_enemies

        self.animation_time = 200
        self.last_update_time = pygame.time.get_ticks()

        # rect
        self.rect = self.image.get_rect(center = pos)
        self.hitbox_rect = self.rect.inflate(-20,-40)
        self.collision_sprites = collision_sprites
        self.direction = pygame.Vector2()

        # timer
        self.death_time = 0
        self.death_duration = 400
        self.mask = pygame.mask.from_surface(self.image)
    # updates the enemy
    def update(self, dt):
        self.animate()
        self.move(dt)
    # Checks if the time passed since the last animation is bigger than the var we created.
    # we use modulo to ensure if this is the last frame, it will return to the first frame
    def animate(self):
        current_time = pygame.time.get_ticks()

        if len(self.frames) > 1 and current_time - self.last_update_time > self.animation_time:
            self.current_frame = (self.current_frame + 1) % len(self.frames)
            self.image = self.frames[self.current_frame]
            self.last_update_time = current_time

    # checks distance between enemies with vectors
    # has a variable that contains the pos from the enemy to player.
    def move(self, dt):
        player_position = pygame.Vector2(self.player.rect.center)
        enemy_position = pygame.Vector2(self.rect.center)
        direction_to_player = player_position - enemy_position

        if direction_to_player.length() != 0:
            direction_to_player = direction_to_player.normalize()

        if self.enemy_type == 1:
            if direction_to_player.x > 0:
                self.current_animation = "right"
            else:
                self.current_animation = "left"
            self.frames = self.animations[self.current_animation]

        for other_enemy in self.all_enemies:
            if other_enemy != self:
                distance_to_other = enemy_position.distance_to(pygame.Vector2(other_enemy.rect.center))
                if distance_to_other < 50:
                    avoid_direction = pygame.Vector2(self.rect.center) - pygame.Vector2(other_enemy.rect.center)

                    if avoid_direction.length() != 0:
                        avoid_direction = avoid_direction.normalize()
                    else:
                        continue

                    direction_to_player += avoid_direction

        if direction_to_player.length() != 0:
            direction_to_player = direction_to_player.normalize()

        self.position += direction_to_player * self.speed * dt
        self.rect.center = self.position
    # check's collision and makes the enemy turn to the other position
    def collision(self, direction):
        for sprite in self.collision_sprites:
            if sprite.rect.colliderect(self.hitbox_rect):
                if direction == 'horizontal':
                    if self.direction.x > 0: self.hitbox_rect.right = sprite.rect.left
                    if self.direction.x < 0: self.hitbox_rect.left = sprite.rect.right
                else:
                    if self.direction.y < 0: self.hitbox_rect.top = sprite.rect.bottom
                    if self.direction.y > 0: self.hitbox_rect.bottom = sprite.rect.top

    # makes the white color in the shape of enemy which will then be destroyed
    def destroy(self):
        self.death_time = pygame.time.get_ticks()
        surf = pygame.mask.from_surface(self.frames[0]).to_surface()
        surf.set_colorkey('black')
        self.image = surf
    # checks death time and duration and according to that decided if to kill the current enemy
    def death_timer(self):
        if pygame.time.get_ticks() - self.death_time >= self.death_duration:
            self.kill()

    # update
    def update(self, dt):
        if self.death_time == 0:
            self.move(dt)
            self.animate()
        else:
            self.death_timer()
