import random
import pygame


class Star(pygame.sprite.Sprite):
    """A sprite for a background star"""

    def __init__(self, screen_width: int, screen_height: int):
        """Initialize enemy

        Args:
            screen_width: pixel width of the game area
            screen_height: pixel height of the game area
        """
        super().__init__()

        size = 2
        self.surf = pygame.Surface((size, size))
        self.surf.fill((255, 255, 255))

        random_spawn_loc = (
            random.randint(screen_width + 20, screen_width + 100),
            random.randint(0, screen_height),
        )
        self.rect = self.surf.get_rect(center=random_spawn_loc)

        self.speed = random.randint(1, 10)

    def update(self):
        self.rect.move_ip(-self.speed, 0)
        if self.rect.right < 0:
            self.kill()
