import enum

import pygame

class PlayerState(enum.Enum):
    IDLE = 0
    MOVING_LEFT = 1
    MOVING_RIGHT = 2
    MOVING_UP = 3
    MOVING_DOWN = 4

class Player(pygame.sprite.Sprite):
    def __init__(self, groups, frames, screen_width, screen_height):
        super().__init__(groups)
        self.frames = frames
        self.frames_index = 0

        self.image = self.frames[self.frames_index]
        self.rect = self.image.get_frect(center = (screen_width / 2, screen_height / 2))
        self.mask = self.rect.get_mask()
        self.mask.set_colorkey("black")

        self.health = 100
        self.is_alive = True
        self.damage = 0
        self.state = PlayerState.IDLE

        self.speed = 300


    def update(self, dt):
        pass
