import sys
import os
import pygame.display
from classes.main_game import MainGame
from classes.button import Button
from settings import *


class GameOver:
    def __init__(self):
        pygame.init()
        os.chdir(os.path.dirname(os.path.abspath(sys.argv[0])))
        pygame.display.set_caption("Menu")
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

        self.background = pygame.image.load("Assets/Sprites/menu/game_over_bg.png")
        self.background = pygame.transform.smoothscale(self.background, pygame.display.get_surface().get_size())

        self.click_sound = pygame.mixer.Sound("Assets/Sounds/menu_click.wav")
        self.click_sound.set_volume(0.3)

        self.width, self.height = pygame.display.get_surface().get_size()
    # font
    def get_font(self, size):
        return pygame.font.Font("Assets/fonts/font.ttf", size)

    # function to run the main game
    def play(self):
        game = MainGame()
        game.run()
    # the game over screen in while true which will run as long as the player haven't clicked on one of the buttons.
    def game_over(self):
        while True:
            self.screen.blit(self.background, (0, 0))

            menu_mouse_pos = pygame.mouse.get_pos()

            menu_text = self.get_font(TITLE_FONT_SIZE).render("GAME OVER", True, "white")
            menu_height = (self.height / 2) - 4 * TITLE_FONT_SIZE
            menu_rect = menu_text.get_rect(center=(self.width / 2, menu_height))

            play_button_image = pygame.image.load("Assets/Sprites/menu/Play Rect.png")
            play_button = Button(
                image=play_button_image,
                pos=(self.width / 2, menu_rect.bottom + TITLE_FONT_SIZE * 2),
                text_input="PLAY AGAIN", font=self.get_font(LINE_FONT_SIZE2), base_color="white", hovering_color="White"
            )

            quit_button_image = pygame.image.load("Assets/Sprites/menu/Quit Rect.png")
            quit_button = Button(
                image=quit_button_image,
                pos=(self.width / 2, play_button.y_pos + TITLE_FONT_SIZE * 2.5),
                text_input="QUIT", font=self.get_font(50), base_color="white", hovering_color="White"
            )

            matan_text = self.get_font(35).render("Made by Matan Vardi", True, "white")
            matan_rect = matan_text.get_rect(center=(self.width / 2, quit_button.y_pos + TITLE_FONT_SIZE * 3.5))

            self.screen.blit(menu_text, menu_rect)
            self.screen.blit(matan_text, matan_rect)

            for button in [play_button, quit_button]:
                button.change_color(menu_mouse_pos)
                button.update(self.screen)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if play_button.check_for_input(menu_mouse_pos):
                        self.click_sound.play()
                        self.play()
                    if quit_button.check_for_input(menu_mouse_pos):
                        self.click_sound.play()
                        pygame.quit()
                        sys.exit()

            pygame.display.update()
