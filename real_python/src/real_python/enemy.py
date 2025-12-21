import random
import pygame


class Enemy(pygame.sprite.Sprite):
    """A sprite for an enemy"""

    def __init__(self, screen_width: int, screen_height: int):
        """Initialize enemy

        Args:
            screen_width: pixel width of the game area
            screen_height: pixel height of the game area
        """
        super().__init__()

        width = 20
        height = 10
        self.surf = pygame.Surface((width, height))

        white = (255, 255, 255)
        self.surf.fill(white)

        random_spawn_loc = (
            random.randint(screen_width + 20, screen_width + 100),
            random.randint(0, screen_height),
        )
        self.rect = self.surf.get_rect(center=random_spawn_loc)

        self.speed = random.randint(5, 20)

    def update(self):
        self.rect.move_ip(-self.speed, 0)
        if self.rect.right < 0:
            self.kill()
