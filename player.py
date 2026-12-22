import enum

import pygame

class PlayerState(enum.Enum):
    MOVING_LEFT = 1
    MOVING_RIGHT = 2

class Player(pygame.sprite.Sprite):
    def __init__(self, groups, frames, screen_width, screen_height):
        super().__init__(groups)
        self.frames = frames
        self.frames_index = 0
        self.animation_speed = 5

        self.image = self.frames[self.frames_index]
        self.rect = self.image.get_frect(center = (screen_width / 2, screen_height / 2))
        self.mask = pygame.mask.from_surface(self.image)

        self.is_alive = True
        self.damage = 0
        self.xstate = PlayerState.MOVING_RIGHT

        self.speed = 300
        self.direction = pygame.Vector2(0,0)

        self.screen_width = screen_width
        self.screen_height = screen_height


    def update(self, dt):
        self._play_animation(dt)

        self._check_bounds()

        self._player_movement(dt)


    def _play_animation(self, dt):
        frames_length = len(self.frames)

        self.frames_index += self.animation_speed * dt
        if self.frames_index >= frames_length:
            self.frames_index = 0

        if self.xstate == PlayerState.MOVING_LEFT:
            self.image = self.frames[int(self.frames_index)]
            if self.rect is not None:
                self.rect = self.image.get_frect(center = self.rect.center)
            self.mask = pygame.mask.from_surface(self.image)

        if self.xstate == PlayerState.MOVING_RIGHT:
            self.image = pygame.transform.flip(self.frames[int(self.frames_index)], True, False)
            if self.rect is not None:
                self.rect = self.image.get_frect(center = self.rect.center)
            self.mask = pygame.mask.from_surface(self.image)


    def _player_movement(self, dt):
        keys = pygame.key.get_pressed()

        self.direction.x = int(keys[pygame.K_d]) - int(keys[pygame.K_a])
        self.direction.y = int(keys[pygame.K_s]) - int(keys[pygame.K_w])
        self.direction = self.direction.normalize() if self.direction else self.direction

        if self.direction.x < 0:
            self.xstate = PlayerState.MOVING_LEFT
        if self.direction.x > 0:
            self.xstate = PlayerState.MOVING_RIGHT

        if self.rect is not None:
            self.rect.center += self.direction * self.speed * dt

    def _check_bounds(self):
        if self.rect.right >= self.screen_width - 5:
            self.rect.right = self.screen_width - 5
        if self.rect.left <= 5:
            self.rect.left = 5
        if self.rect.top <= 5:
            self.rect.top = 5
        if self.rect.bottom >= self.screen_height - 5:
            self.rect.bottom = self.screen_height - 5


