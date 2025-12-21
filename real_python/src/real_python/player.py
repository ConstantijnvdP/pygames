import pygame
from pygame.locals import (
    K_UP,
    K_DOWN,
    K_LEFT,
    K_RIGHT,
)


class Player(pygame.sprite.Sprite):
    """A sprite for the player character"""

    def __init__(self):
        super().__init__()
        self.surf = pygame.Surface((75, 25))
        # Color the player Tyrian purple :)
        self.surf.fill((102, 2, 60))
        self.rect = self.surf.get_rect()

    def update(self, pressed_keys: dict):
        # Move the player sprite based on pressed keys
        if pressed_keys[K_UP]:
            self.rect.move_ip(0, -5)
        if pressed_keys[K_DOWN]:
            self.rect.move_ip(0, 5)
        if pressed_keys[K_LEFT]:
            self.rect.move_ip(-5, 0)
        if pressed_keys[K_RIGHT]:
            self.rect.move_ip(5, 0)
