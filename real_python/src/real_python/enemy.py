import random
from pathlib import Path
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

        assets_dir = Path(__file__).parent / "assets"
        self.surf = pygame.image.load(assets_dir / "asteroid.png")
        self.speed = 5

        # Create a random scale
        scale = random.gauss(mu=0.5, sigma=0.2)
        if scale < 0.1:
            scale = 0.1
        elif scale > 1.5:
            scale = 1.5
        self.speed /= scale
        self.surf = pygame.transform.scale_by(self.surf, scale)

        random_spawn_loc = (
            random.randint(screen_width + 20, screen_width + 100),
            random.randint(0, screen_height),
        )
        self.rect = self.surf.get_rect(center=random_spawn_loc)

    def update(self):
        self.rect.move_ip(-self.speed, 0)
        if self.rect.right < 0:
            self.kill()
