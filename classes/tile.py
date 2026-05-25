from settings import *

class Tile(pygame.sprite.Sprite):
    def __init__(self, pos, image, group):
        super().__init__(group)
        self.image = image
        self.rect = self.image.get_rect(topleft=pos)
        self.ground = True