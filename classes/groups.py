from settings import *
from classes.camera import Camera

class AllSprites(pygame.sprite.Group):
    def __init__(self, world_width, world_height):
        super().__init__()
        self.camera = Camera(world_width, world_height)
    # handles groups update
    def update(self, dt, target):
        for sprite in self:
            sprite.update(dt)
        self.camera.update(target)
    # handles groups placement according to camera
    def draw(self, surface):
        for sprite in self:
            surface.blit(sprite.image, self.camera.apply(sprite))
