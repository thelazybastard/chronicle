import enum

import pygame

import player
import cover
import librarian

class GameState(enum.Enum):
    START_MENU = 0
    REGULAR_LEVEL = 1
    DEATH = 3
    VICTORY = 4

class Chronicle:
    def __init__(self):
        pygame.init()
        self.SCREEN_WIDTH = 1280
        self.SCREEN_HEIGHT = 720
        self.screen = pygame.display.set_mode((self.SCREEN_WIDTH, self.SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()

        self.running = True
        self.dt = 0

        self.object_group = pygame.sprite.Group()
        self.cover_group = pygame.sprite.Group()
        self.librarian_group = pygame.sprite.Group()

        self.state = GameState.REGULAR_LEVEL

        self.level = 0

        self.player = player.Player(
            self.object_group, 
            self._load_animations("./images/player.png", True, 5),
            self.SCREEN_WIDTH,
            self.SCREEN_HEIGHT,
        )

        self.music = {
            "regular": pygame.mixer.Sound("./music/regular_level.wav"),
        }

        self.current_music = "regular"

        self.play_music = self.music[self.current_music].play()

        self.enemies_left = 5

        self.mouse = False

        # TODO: UNCOMMENT ONCE SPRITES EXIST    
        # self.cover_sprites = [
        #     "./images/books.png",
        #     "./images/blob.png",
        #     "./images/artifact.png"
        # ]

        # for _ in range(4):
        #     cover.Cover(
        #         (self.object_group, self.cover_group),
        #         self._load_animations(random.choice(self.cover_sprites), False),
        #         random.choice([True, False]),
        #         self.SCREEN_HEIGHT
        #     )

        self.mouse_pos = pygame.mouse.get_pos()

        self.librarian_obj = self._create_lib()

    def _create_lib(self):
        return librarian.Librarian(
            (self.object_group, self.librarian_group),
            self._load_animations("./images/player.png", True, 5),
            self.SCREEN_WIDTH,
            self.SCREEN_HEIGHT,
            self.player,
        )

    def run(self):
        self.update()


    def quit(self):
        pygame.quit()


    def update(self):
        while self.running:
            self.dt = self.clock.tick() / 1000

            self._check_events()

            self.object_group.update(self.dt)

            self.mouse_pos = pygame.mouse.get_pos()

            self._check_collision()

            if self.enemies_left == 0:
                self.running = False

            self.draw()
            

    def draw(self):
        self.screen.fill("white")

        self.object_group.draw(self.screen)

        pygame.display.flip()


    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    self.running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                self.mouse = True


    def _load_animations(self, path, is_anim, frame_count=0):
        if not is_anim:
            return pygame.image.load(path)

        spritesheet = pygame.image.load(path).convert_alpha()

        frame_length = spritesheet.get_width() / frame_count

        frame_height = spritesheet.get_height()

        current_frame = 0


        frames = []

        for i in range(frame_count):
            frame = spritesheet.subsurface(
                pygame.FRect(current_frame + i * frame_length, 0, frame_length, frame_height)
            )
            frames.append(pygame.transform.scale(frame, (200,200)))
            

        return frames


    def _play_music(self):
        match self.state:
            case GameState.START_MENU:
                pass
            case GameState.REGULAR_LEVEL:
                self.play_music = self.music[self.current_music].play()
            case GameState.DEATH:
                pass
            case GameState.VICTORY:
                pass


    def _check_collision(self):
        if self.mouse_pos[0] > self.librarian_obj.rect.left and self.mouse_pos[0] < self.librarian_obj.rect.right and self.mouse_pos[0] > self.librarian_obj.rect.top and self.mouse_pos[0] < self.librarian_obj.rect.bottom:
            if self.mouse:
                self.librarian_obj.kill()
                self.librarian_obj = self._create_lib()
                self.enemies_left -= 1
                self.mouse = False


if __name__ == "__main__":
    game = Chronicle()
    game.run()
    game.quit()