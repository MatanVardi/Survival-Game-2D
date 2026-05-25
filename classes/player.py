from settings import *


class Player(pygame.sprite.Sprite):
    def __init__(self, pos, groups, collision_sprites):
        super().__init__(groups)
        self.load_images()
        self.state, self.frame_index = 'right', 0
        self.image = pygame.image.load(join('Assets', 'Sprites', 'player', 'down', '1.png')).convert_alpha()
        self.rect = self.image.get_rect(center=pos)
        self.hitbox_rect = self.rect.inflate(-70, -30)


        self.position = pygame.Vector2(self.rect.center)
        self.direction = pygame.Vector2()
        self.speed = 700
        self.collision_sprites = collision_sprites
        self.steps_sound = pygame.mixer.Sound("Assets/Sounds/player_steps.wav")
        self.steps_sound.set_volume(0.4)
        self.last_frame_index = -1

        self.frame_delay = 2.7
        self.frames_since_last_sound = 0
        self.player_health = 900
        self.invincibility_time = 0
    # Player input
    def input(self):
        keys = pygame.key.get_pressed()
        self.direction.x = int(keys[pygame.K_d]) - int(keys[pygame.K_a])
        self.direction.y = int(keys[pygame.K_s]) - int(keys[pygame.K_w])
        self.direction = self.direction.normalize() if self.direction else self.direction
    # updates movement with delta time which will be consistent on computers
    def move(self, dt):
        self.hitbox_rect.x += self.direction.x * self.speed * dt
        self.collision('horizontal')
        self.hitbox_rect.y += self.direction.y * self.speed * dt
        self.collision('vertical')
        self.rect.center = self.hitbox_rect.center

    # player takes damage after specified time
    def take_damage(self, amount):
        if pygame.time.get_ticks() - self.invincibility_time > 1000:
            self.player_health -= amount
            self.invincibility_time = pygame.time.get_ticks()
            print(f"Player health after collision: {self.player_health}")

    # Loads player sprites for each direction (left, right, up, down) from files and stores them in a dictionary.
    def load_images(self):
        self.frames = {'left': [], 'right': [], 'up': [], 'down': []}

        for state in self.frames.keys():
            for folder_path, sub_folders, file_names in walk(join('Assets', 'Sprites', 'player', state)):
                if file_names:
                    for file_name in sorted(file_names, key=lambda name: int(name.split('.')[0])):
                        full_path = join(folder_path, file_name)
                        surf = pygame.image.load(full_path).convert_alpha()
                        self.frames[state].append(surf)

    # player animation which will be played in a specific fps time.
    def animate(self, dt):
        if self.direction.x != 0:
            self.state = 'right' if self.direction.x > 0 else 'left'
        if self.direction.y != 0:
            self.state = 'down' if self.direction.y > 0 else 'up'

        self.frame_index = self.frame_index + 5 * dt if self.direction else 0
        # print(f"State: {self.state}, Frames: {len(self.frames[self.state])}")
        self.image = self.frames[self.state][int(self.frame_index) % len(self.frames[self.state])]

        if int(self.frame_index) != self.last_frame_index:
            self.frames_since_last_sound += 1
            if self.frames_since_last_sound >= self.frame_delay:
                self.play_steps()
                self.frames_since_last_sound = 0
            self.last_frame_index = int(self.frame_index)


    def collision(self, direction):
        # Check if the player is moving to the right and collides with an obstacle. If the player's hitbox right edge
        # (self.hitbox_rect.right) touches the obstacle's left edge (sprite.rect.left), stop the player's movement by
        # aligning the edges. This prevents the player from moving through the obstacle.

        for sprite in self.collision_sprites:
            if sprite.rect.colliderect(self.hitbox_rect):
                if direction == 'horizontal':
                    if self.direction.x > 0:
                        self.hitbox_rect.right = sprite.rect.left
                    if self.direction.x < 0:
                        self.hitbox_rect.left = sprite.rect.right
                else:
                    if self.direction.y < 0:
                        self.hitbox_rect.top = sprite.rect.bottom
                    if self.direction.y > 0:
                        self.hitbox_rect.bottom = sprite.rect.top

    def play_steps(self):
        self.steps_sound.play()

    # updates
    def update(self, dt):
        self.input()
        self.move(dt)
        self.animate(dt)
