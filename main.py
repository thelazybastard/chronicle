import enum

import pygame

import player
import cover
import librarian

class GameState(enum.Enum):
    START_MENU = 0
    REGULAR_LEVEL = 1
    FINAL_LEVEL = 2
    BOSS = 3
    DEATH = 4
    VICTORY = 5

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

        self.librarian_1 = librarian.Librarian(
            (self.object_group, self.librarian_group),
            self._load_animations("./images/player.png", True, 5),
            self.SCREEN_WIDTH,
            self.SCREEN_HEIGHT,
            self.player,
        )

        if self.state == GameState.FINAL_LEVEL:
            self.librarian_2 = librarian.Librarian(
                (self.object_group, self.librarian_group),
                self._load_animations("./images/player.png", True, 5),
                self.SCREEN_WIDTH,
                self.SCREEN_HEIGHT,
                self.player,
            )

        if self.state == GameState.BOSS:
            if self.librarian_2 is not None:
                self.boss = self.librarian_1 + self.librarian_2
                self.boss.state = librarian.LibrarianState.BOSS
                if self.boss.rect is not None:
                    self.boss.rect.center = (self.SCREEN_WIDTH - 300, self.SCREEN_HEIGHT / 2)
                self.boss.speed = 1000

    def run(self):
        self.update()


    def quit(self):
        pygame.quit()


    def update(self):
        while self.running:
            self.dt = self.clock.tick() / 1000

            self._check_events()

            self._check_level()

            self._advance_level()

            self.object_group.update(self.dt)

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


    def _advance_level(self):
        if self.player.rect is not None:
            if self.player.rect.left > self.SCREEN_WIDTH:
                self.level += 1


    def _check_level(self):
        if self.level == 10:
            self.state = GameState.FINAL_LEVEL
        elif self.level == 11:
            self.state = GameState.BOSS


    def _play_music(self):
        match self.state:
            case GameState.START_MENU:
                pass
            case GameState.REGULAR_LEVEL:
                self.play_music = self.music[self.current_music].play()
            case GameState.FINAL_LEVEL:
                pass
            case GameState.BOSS:
                pass
            case GameState.DEATH:
                pass
            case GameState.VICTORY:
                pass



if __name__ == "__main__":
    game = Chronicle()
    game.run()
    game.quit()