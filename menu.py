import pygame

class Menu:
    def __init__(self, screen_width, screen_height):
        self.font = pygame.Font(None, 30)
        self.screen_width = screen_width
        self.screen_height = screen_height

    # TODO: CREATE MAIN MENU, DEATH SCREEN, AND VICTORY SCREEN