import pygame

class Player:
    """Player class"""
    def __init__(self, dt):
        """Init player object"""
        self.dt = dt
        self.dead = False
        self.speed = 300
        self.gravity = 5
        self.jump = False
        self.jump_height = 100
        self.velocity = self.jump_height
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

        if keys[pygame.K_SPACE]:
            self.jump = True

        if self.jump:
            if self.velocity > 0:
                self.sprite.top -= self.velocity * self.dt + 5
            else:
                self.sprite.top -= (self.velocity * self.dt - 5)
            
            if self.velocity > -self.jump_height:
                print("position: ", self.sprite.top)
                print("velocity: ", self.velocity)
                print("Calculation: ", self.velocity * self.dt)
            self.velocity -= self.gravity

            if self.velocity < -self.jump_height:
                self.jump = False
                self.velocity = self.jump_height

        if keys[pygame.K_d]:
            self.sprite.left += self.speed * self.dt
        if keys[pygame.K_a]:
            self.sprite.left -= self.speed * self.dt

