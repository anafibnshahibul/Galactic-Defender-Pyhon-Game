import pygame
from settings import *

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((10, 20))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.rect.bottom = y
        self.rect.centerx = x
        self.speed_y = -BULLET_SPEED

    def update(self):
        self.rect.y += self.speed_y
        # Kill the bullet if it goes off screen to save memory
        if self.rect.bottom < 0:
            self.kill()