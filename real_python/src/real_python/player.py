import pygame


class Player(pygame.sprite.Sprite):
    """A sprite for the player character"""

    def __init__(self):
        super().__init__()
        self.surf = pygame.Surface((75, 75))
        # Color the player Tyrian purple :)
        self.surf.fill((102, 2, 60))
        self.rect = self.surf.get_rect()
