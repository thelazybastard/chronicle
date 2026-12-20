import random

import pygame


class Cover(pygame.sprite.Sprite):
    def __init__(self, groups, image, is_above, screen_height):
        super().__init__(groups)
        self.image = image

        if is_above:
            self.rect = self.image.get_frect(midtop = (random.randint(100, 1000), 0))
        else:
            self.rect = self.image.get_frect(midbottom = (random.randint(100, 1000), screen_height))

        


