from classes.bottle_health import BottleHealth
from classes.sprites import *
from settings import *
from classes.player import Player
from classes.groups import AllSprites
from classes.camera import Camera
from classes.enemy import Enemy
from random import choice
from classes.gun import Gun
from classes.bullet import Bullet
from classes.text_on_screen import TextOnScreen

class MainGame:
    def __init__(self):
        pygame.init()
        self.display_surface = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        pygame.display.set_caption('The Last Colony')
        self.clock = pygame.time.Clock()
        self.running = True
        self.world_width = 25000
        self.world_height = 25000
        self.load_images()
        self.delay = 5000

        self.music = pygame.mixer.music.load("Assets/Sounds/main_music.mp3")
        pygame.mixer.music.set_volume(0.7)

        self.shoot = pygame.mixer.Sound("Assets/Sounds/bullet.wav")
        self.shoot.set_volume(0.6)

        self.dead = pygame.mixer.Sound("Assets/Sounds/dead_sound.mp3")
        self.dead.set_volume(0.9)

        self.new_wave = pygame.mixer.Sound("Assets/Sounds/finished_wave.wav")

        # Groups
        self.all_sprites = AllSprites(self.world_width, self.world_height)
        self.collision_sprites = pygame.sprite.Group()
        self.enemy_sprites = pygame.sprite.Group()
        self.bullet_sprites = pygame.sprite.Group()
        self.bottle_sprites = pygame.sprite.Group()

        self.player = Player((self.world_width // 2, self.world_height // 2), self.all_sprites, self.collision_sprites)
        self.camera = Camera(self.world_width, self.world_height)
        self.gun = Gun(self.player, self.all_sprites)

        self.background_group = self.generate_background()

        screen_width, screen_height = self.display_surface.get_size()

        # Resize frames to fit the screen
        self.zoom_frames = [
            pygame.transform.scale(pygame.image.load('Assets/Sprites/cinematic/story_intro1.png'),
                                   (screen_width, screen_height)),
            pygame.transform.scale(pygame.image.load('Assets/Sprites/cinematic/story_intro2.png'),
                                   (screen_width, screen_height)),
            pygame.transform.scale(pygame.image.load('Assets/Sprites/cinematic/story_intro3.png'),
                                   (screen_width, screen_height)),
            pygame.transform.scale(pygame.image.load('Assets/Sprites/cinematic/story_intro4.png'),
                                   (screen_width, screen_height)),
            pygame.transform.scale(pygame.image.load('Assets/Sprites/cinematic/story_intro5.png'),
                                   (screen_width, screen_height)),
        ]

        for i in range(50):
            x, y = randint(0, self.world_width), randint(0, self.world_height)
            w, h = randint(60, 100), randint(50, 100)
            CollisionSprite((x, y), (self.all_sprites, self.collision_sprites))

        self.can_shoot = True
        self.shoot_time = 0
        self.gun_cooldown = 200
        self.enemy_speed = 100

        self.start_time = pygame.time.get_ticks()
        self.text_on_screen = TextOnScreen()  # Create an instance of TextOnScreen

        self.enemy_count = 10
        self.spawn_enemies(self.enemy_count, self.enemy_speed)

        self.wave_num = 1
        self.wave_delay_time = 2000
        self.last_wave_time = pygame.time.get_ticks()

        self.bottles_spawned = 0
    def load_images(self):
        self.bullet_surf = pygame.image.load(join('Assets', 'Sprites', 'gun', 'bullet_player.png')).convert_alpha()


    # if mouse is left click and can shoot, it determines the place which the bullet will be shoot from
    def input(self):
        if pygame.mouse.get_pressed()[0] and self.can_shoot:
            self.shoot.play()
            pos = self.gun.rect.center + self.gun.player_direction * 50
            Bullet(self.bullet_surf, pos, self.gun.player_direction, (self.all_sprites, self.bullet_sprites))
            self.can_shoot = False
            self.shoot_time = pygame.time.get_ticks()

    # check's if the player can shoot
    def gun_timer(self):
        if not self.can_shoot:
            current_time = pygame.time.get_ticks()
            if current_time - self.shoot_time >= self.gun_cooldown:
                self.can_shoot = True

    # Game over
    def show_game_over(self):
        print("Game Over triggered!")
        pygame.mixer.music.stop()
        from classes.game_over import GameOver
        game_over_screen = GameOver()
        game_over_screen.game_over()

    # checks collision with enemy
    def bullet_collision(self):
        if self.bullet_sprites:
            for bullet in self.bullet_sprites:
                collision_sprites = pygame.sprite.spritecollide(bullet, self.enemy_sprites, False,
                                                                pygame.sprite.collide_mask)
                if collision_sprites:
                    self.dead.play()
                    for sprite in collision_sprites:
                        sprite.destroy()
                    bullet.kill()

    # checks collision player with enemy
    def player_collision(self):
        # Get the colliding enemies
        collision_enemies = pygame.sprite.spritecollide(self.player, self.enemy_sprites, False,
                                                        pygame.sprite.collide_mask)
        if collision_enemies:
            for enemy in collision_enemies:
                self.player.take_damage(25)

                #print(f"Player health after collision: {self.player.player_health}")

                if self.player.player_health <= 0:
                    print("Player has died!")
                    self.show_game_over()

    # spawns enemies randomly (not on player. 180 distance)
    def spawn_enemies(self, count, speed):
        for _ in range(count):
            x, y = randint(0, self.world_width), randint(0, self.world_height)
            while pygame.Vector2(x, y).distance_to(
                    self.player.rect.center) < 180:
                x, y = randint(0, self.world_width), randint(0, self.world_height)

            enemy_type = choice([1, 2, 3])
            enemy = Enemy((x, y), self.all_sprites, self.player, self.enemy_sprites, enemy_type, self.collision_sprites,
                          speed)
            self.enemy_sprites.add(enemy)
    # creates tiles in an order which we determine how much tiles will be spread to the world with and height specified
    def generate_background(self):
        background_group = pygame.sprite.Group()

        try:
            background_tile = pygame.image.load('Assets/Sprites/background/new_mars.png').convert_alpha()
            print("Background tile loaded successfully.")
        except pygame.error as e:
            print(f"Error loading background tile: {e}")
            return background_group

        tile_width = background_tile.get_width()
        tile_height = background_tile.get_height()

        for x in range(-self.world_width // 2, self.world_width, tile_width):
            for y in range(-self.world_height // 2, self.world_height, tile_height):
                tile = pygame.sprite.Sprite()
                tile.image = background_tile
                tile.rect = tile.image.get_rect(topleft=(x, y))
                background_group.add(tile)
                # print(f"Generated tile at: {x}, {y}")

        return background_group
    # draws health bar
    def draw_health_bar(self):
        self.text_on_screen.draw_health_bar(self.display_surface, self.player.player_health)

    # cutscene
    # create bottles after wave completion
    def create_bottles(self):
        if self.player.player_health < 900:  # Only spawn bottles if player's health is less than 900
            for _ in range(24):
                x, y = randint(0, self.world_width), randint(0, self.world_height)
                bottle = BottleHealth((x, y), (self.bottle_sprites, self.all_sprites))
                self.bottle_sprites.add(bottle)

    # check collision with bottles and collect health
    def bottle_collision(self):
        # Check if any bottle sprite is in the bottle_sprites group
        if self.bottle_sprites:
            collision = pygame.sprite.spritecollide(self.player, self.bottle_sprites, False, pygame.sprite.collide_mask)

            if collision:
                for bottle in collision:
                        self.player.player_health += 50
                        if self.player.player_health > 900:
                            self.player.player_health = 900
                        bottle.kill()  

    def update_waves(self):
        if len(self.enemy_sprites) == 0:  # No enemies left
            current_time = pygame.time.get_ticks()
            if current_time - self.last_wave_time >= self.wave_delay_time:
                self.wave_num += 1
                pygame.mixer.Sound.play(self.new_wave)
                self.enemy_count += 20
                self.enemy_speed += 40
                self.spawn_enemies(self.enemy_count, self.enemy_speed)
                self.last_wave_time = current_time
                self.create_bottles()  # Spawn bottles after the wave is completed

    def run_intro(self):
        self.zooming_in = True
        self.current_frame = 1
        last_update = pygame.time.get_ticks()
        delay = 2000

        while self.zooming_in:
            self.display_surface.fill((0, 0, 0))
            self.display_surface.blit(self.zoom_frames[self.current_frame], (0, 0))

            pygame.display.update()

            if pygame.time.get_ticks() - last_update > delay:
                self.current_frame += 1
                if self.current_frame >= len(self.zoom_frames):
                    self.zooming_in = False
                    break

                last_update = pygame.time.get_ticks()

            pygame.time.delay(10)
    def wave_text(self):
        wave_text, wave_rect = self.text_on_screen.new_wave(self.wave_num)
        self.display_surface.blit(wave_text, wave_rect)
    # main function of the main game
    def run(self):
        self.run_intro()
        self.start_time = pygame.time.get_ticks()
        self.text_on_screen.new_wave(self.wave_num)
        pygame.mixer.music.play(-1)

        while self.running:
            dt = self.clock.tick(60) / 1000

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            self.gun_timer()
            self.input()

            self.all_sprites.update(dt, self.player)
            self.enemy_sprites.update(dt)
            self.bullet_collision()
            self.player_collision()
            self.bottle_collision()


            self.camera.update(self.player)

            for tile in self.background_group:
                self.display_surface.blit(tile.image, self.camera.apply_offset(tile.rect.topleft))

            for sprite in self.all_sprites:
                self.display_surface.blit(sprite.image, self.camera.apply(sprite))

            for enemy in self.enemy_sprites:  # Draw enemies
                self.display_surface.blit(enemy.image, self.camera.apply(enemy))

            for bottle in self.bottle_sprites:
                self.display_surface.blit(bottle.image, self.camera.apply(bottle))

            if self.start_time:
                time_text, matan_rect = self.text_on_screen.time_survived(self.start_time)
                self.display_surface.blit(time_text, matan_rect)  # Render the text on screen

            self.wave_text()
            self.update_waves()

            self.text_on_screen.draw_health_bar(self.display_surface, self.player.player_health)

            pygame.display.update()
            pygame.display.flip()

            # print(f"Player position: {self.player.rect.center}")

        pygame.quit()
