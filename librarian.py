import random
import enum

import pygame

class LibrarianState(enum.Enum):
    IDLE = 0
    CHASE = 1
    BOSS = 2


class Librarian(pygame.sprite.Sprite):
    def __init__(self, groups, frames, screen_width, screen_height, player):
        super().__init__(groups)
        self.frame_index = 0
        self.frames = frames
        self.animation_speed = 5
        self.screen_height = screen_height
        self.screen_width = screen_width

        self.groups_list = groups

        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_frect(center = (self.screen_width - 200, random.randint(20, self.screen_height - 20)))
        self.mask = pygame.mask.from_surface(self.image)

        self.invert_timeframe = pygame.time.get_ticks()
        self.invert_count = 2000

        self.state = LibrarianState.IDLE

        self.player = player

        self.detection_range = 500
        self.detection_range_y = 10

        self.direction_y = 1
        self.speed = 300

        self.new_dir = pygame.Vector2(0,0)

        self.facing_left = True


    def __add__(self, other):
        new_frames = []
        for frame in self.frames:
            new_frames.append(pygame.transform.scale2x(frame))

        boss = Librarian(
            self.groups_list,
            new_frames,
            self.screen_width,
            self.screen_height,
            self.player
        )

        boss.state = LibrarianState.BOSS

        self.kill()
        other.kill()

        return boss


    def update(self, dt):
        self._animation(dt)
        self._detect_player()
        self._movement(dt)

        
    def _animation(self, dt):
        if self.frame_index > len(self.frames) - 1:
            self.frame_index = 0

        self.frame_index += self.animation_speed * dt

        if self.new_dir.x < 0:
            self.facing_left = True
        else:
            self.facing_left = False

        if self.facing_left:
            self.image = self.frames[int(self.frame_index)]
        else:
            self.image = pygame.transform.flip(self.frames[int(self.frame_index)], True, False)


    def _movement(self, dt):
        if self.rect is not None:
            if self.rect.top < 0 or self.rect.bottom > self.screen_height or self.rect.left < 0 or self.rect.right > self.screen_width:
                self.rect.center = (30, self.screen_width - 280)
        
        match self.state:
            case LibrarianState.IDLE:
                if self.rect is not None:
                    self.rect.centery += self.speed * self.direction_y * dt

                    if self.rect.bottom >= self.screen_height - 50 or self.rect.top <= 0 + 50:
                        self.direction_y *= -1
            case LibrarianState.CHASE:
                if self.rect is not None:
                    self.new_dir = pygame.Vector2(
                        self.player.rect.x - self.rect.x,
                        self.player.rect.y - self.rect.y,
                    )

                    self.new_dir = self.new_dir.normalize() if self.new_dir else self.new_dir

                    self.rect.x += self.new_dir.x * dt
                    self.rect.y += self.new_dir.y * dt
            case LibrarianState.BOSS:
                # TODO: IMPLEMENT BOSS FIGHT
                pass


    def _detect_player(self):
        if self.rect is not None:
            if (self.rect.centerx - self.detection_range < self.player.rect.centerx) and (abs(self.rect.centery - self.player.rect.centery) < self.detection_range_y):
                self.state = LibrarianState.CHASE

        