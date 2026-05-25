from settings import *
class Camera:
    def __init__(self, world_width, world_height):
        self.world_width = world_width
        self.world_height = world_height
        # Creates rect at the top left which means the camera will cover the window
        self.camera = pygame.Rect(0, 0, WINDOW_WIDTH, WINDOW_HEIGHT)

    # This method updates the camera's position based on the target's position (usually the player's position).
    # It calculates the new camera position in such a way that the target is always centered on the screen.
    # The camera is then constrained within the world boundaries
    def update(self, target):
        x = int(target.rect.centerx - WINDOW_WIDTH / 2)
        y = int(target.rect.centery - WINDOW_HEIGHT / 2)

        x = max(0, min(x, self.world_width - self.camera.width))
        y = max(0, min(y, self.world_height - self.camera.height))

        self.camera = pygame.Rect(x, y, WINDOW_WIDTH, WINDOW_HEIGHT)

    # Shift the enemies position basesd on camera offset and calculation.
    def apply(self, entity):
        return entity.rect.move(-self.camera.x, -self.camera.y)

    # This method adjusts a world position (pos) to account for the current camera offset.
    def apply_offset(self, pos):
        return pos[0] - self.camera.x, pos[1] - self.camera.y
