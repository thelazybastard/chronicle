import pygame

class Player:
    """Player class"""
    def __init__(self, dt):
        """Init player object"""
        self.dt = dt
        self.dead = False
        # self.sprite = pygame.image.load("./assets/player.png").convert_alpha()
        self.sprite = pygame.rect.Rect(200.0, 200.0, 200, 200)

    def display_player(self):
        return self.sprite

    # TODO: player animation
    def animate_player(self):
        pass

    # TODO: unload player sprite(idk if this is necessary)

    # TODO: Player movement

    # TODO: 