import pygame

import player

class Chronicle:
    def __init__(self):
        pygame.init()
        self.SCREEN_WIDTH = 1280
        self.SCREEN_HEIGHT = 720
        self.screen = pygame.display.set_mode((self.SCREEN_WIDTH, self.SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        self.dt = 0


    def run(self):
        self.update()


    def quit(self):
        pygame.quit()


    def update(self):

        while self.running:
            self.dt = self.clock.tick() / 1000

            self._check_events()

            self.draw()

    def draw(self):
        self.screen.fill("white")



        pygame.display.flip()


    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False


if __name__ == "__main__":
    game = Chronicle()
    game.run()
    game.quit()