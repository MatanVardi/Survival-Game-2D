from settings import *

class BottleHealth(pygame.sprite.Sprite):
    def __init__(self, pos, groups):
        super().__init__(groups)
        self.image = pygame.image.load('Assets/Sprites/more_decorates/health.jpg').convert_alpha()
        self.image = pygame.transform.scale(self.image, (85, 85))
        self.rect = self.image.get_rect(center=pos)
