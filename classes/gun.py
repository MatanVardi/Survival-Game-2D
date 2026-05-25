from settings import *
from math import atan2, degrees

class Gun(pygame.sprite.Sprite):
    def __init__(self, player, groups):
        self.player = player
        # self.distance = 80
        self.distance = 15
        self.player_direction = pygame.Vector2(0, 1)

        super().__init__(groups)
        self.gun_surf = pygame.image.load(join('Assets', 'Sprites','gun', 'gun_player.png')).convert_alpha()
        self.image = self.gun_surf
        self.rect = self.image.get_rect(center=self.player.rect.center + self.player_direction * self.distance)

    # get direction of the mouse from player using 2 vectors and vector subtracting
    def get_direction(self):
        mouse_pos = pygame.Vector2(pygame.mouse.get_pos())
        player_pos = pygame.Vector2(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2)
        self.player_direction = (mouse_pos - player_pos).normalize()

    # uses atan2 which will calculate the angle in 90 degrees which will enable us to rotate the gun accordingly
    # converts it to degrees

    # if player_direction x is more than 0, then it's ok.
    # else it flips the sprite
    def rotate_gun(self):
        angle = degrees(atan2(self.player_direction.x, self.player_direction.y)) - 90
        if self.player_direction.x > 0:
            self.image = pygame.transform.rotozoom(self.gun_surf, angle, 1)
        else:
            self.image = pygame.transform.rotozoom(self.gun_surf, abs(angle), 1)
            self.image = pygame.transform.flip(self.image, False, True)

    # updates and changes the sprite place relative to the player
    def update(self, _):
        self.get_direction()
        self.rotate_gun()
        self.rect.center = self.player.rect.center + self.player_direction * self.distance
