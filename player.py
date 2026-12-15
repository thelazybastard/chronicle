import pygame

class Player:
    """Player class"""
    def __init__(self, dt):
        """Init player object"""
        self.dt = dt
        self.dead = False
        self.speed = 300
        self.gravity = 10
        self.jump = False
        # self.sprite = pygame.image.load("./assets/player.png").convert_alpha()
        self.sprite = pygame.rect.Rect(200.0, 200.0, 200, 200)

    def display_player(self):
        return self.sprite

    # TODO: player animation
    def animate_player(self):
        pass

    # TODO: update player movement before using real spritesheet
    def move_player(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_d]:
            self.sprite.left += self.speed * self.dt
        if keys[pygame.K_a]:
            self.sprite.left -= self.speed * self.dt
        if keys[pygame.K_SPACE]:
            self.jump = True

    # TODO: 