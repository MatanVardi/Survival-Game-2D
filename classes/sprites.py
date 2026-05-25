from settings import *
from random import randint
class CollisionSprite(pygame.sprite.Sprite):
    def __init__(self, pos, groups):
        super().__init__(groups)
        self.random_num = randint(1, 4)

        self.image = pygame.image.load(join('Assets', 'Sprites', 'more_decorates', f'dead_body{self.random_num}.png')).convert_alpha()
        self.rect = self.image.get_rect(center=pos)
