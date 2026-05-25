from settings import *
# this class is specified for things shown on the screen in main_game
class TextOnScreen:
    def __init__(self):
        self.font = pygame.font.Font("Assets/fonts/font.ttf", 35)

    def get_font(self, size):
        return pygame.font.Font("Assets/fonts/font.ttf", size)

    def time_survived(self, start_time):
        time_text = self.get_font(35).render(self.calc_time(start_time), True, (255, 255, 255))
        matan_rect = time_text.get_rect(topleft=(10, 10))
        return time_text, matan_rect

    def calc_time(self, start_time):
        time_since_enter = pygame.time.get_ticks() - start_time
        message = 'You survived: ' + str(time_since_enter // 1000) + ' seconds'
        return message

    def new_wave(self, wave_num):
        wave_text = self.get_font(35).render(f"Wave num: {wave_num}", True, "white")
        matan_rect = wave_text.get_rect(topright=(1900, 10))
        return wave_text, matan_rect

    # draws the health bar and changes it based on player health
    def draw_health_bar(self, display_surface, player_health, max_health=900):
        bar_width = 200
        bar_height = 25
        bar_x = 400
        bar_y = 1030

        health_width = (player_health / max_health) * bar_width

        if player_health > 75:
            health_color = (0, 255, 0)
        elif player_health > 50:
            health_color = (255, 255, 0)
        elif player_health > 25:
            health_color = (255, 165, 0)
        else:
            health_color = (255, 0, 0)

        font = pygame.font.Font("Assets/fonts/font.ttf", 25)
        health_text = font.render(f"Health: {player_health}/{max_health}", True, (255, 255, 255))  # White text

        text_x = bar_x - health_text.get_width() - 10
        text_y = bar_y

        pygame.draw.rect(display_surface, (255, 0, 0), (bar_x, bar_y, bar_width, bar_height))

        pygame.draw.rect(display_surface, health_color, (bar_x, bar_y, health_width, bar_height))

        display_surface.blit(health_text, (text_x, text_y))
