import pygame
import player

def main():
    """Main game loop and initialization"""
    pygame.init()
    
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    running = True
    dt = clock.tick(60) / 1000

    player_char = player.Player(dt)
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill("white")

        pygame.draw.rect(screen, "black", player_char.display_player())

        player_char.move_player()

        pygame.display.flip()

        dt = clock.tick(60) / 1000
    
    pygame.quit()


if __name__ == "__main__":
    main()