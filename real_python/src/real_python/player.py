from pathlib import Path
import pygame
from pygame.locals import (
    K_UP,
    K_DOWN,
    K_LEFT,
    K_RIGHT,
)


class Player(pygame.sprite.Sprite):
    """A sprite for the player character"""

    def __init__(self, wasd_bound: tuple[int]):
        """Initialize the player

        Args:
            wasd_bound: a tuple of 4 ints, representing the boundaries of where the
                player can move. The bounds are indexed by the WASD movement
                directions: Up, Left, Down, Right.
        """
        assert len(wasd_bound) == 4, (
            f"wasd_bound expects a tuple of 4 ints, got {wasd_bound}."
        )

        # Set bounds
        self.top_bound = wasd_bound[0]
        self.left_bound = wasd_bound[1]
        self.bottom_bound = wasd_bound[2]
        self.right_bound = wasd_bound[3]

        super().__init__()

        assets_dir = Path(__file__).parent / "assets"
        self.surf = pygame.image.load(assets_dir / "spacecraft.png")

        width = self.surf.get_width()
        height = self.surf.get_height()
        spawn_loc = ((width // 2, height // 2),)
        self.rect = self.surf.get_rect(center=spawn_loc)

        # Check that character fits in bounds
        assert width <= self.right_bound - self.left_bound, (
            f"Character width ({width}) does not fit in bounds [{self.left_bound}, {self.right_bound}]"
        )
        assert height <= self.bottom_bound - self.top_bound, (
            f"Character height ({height}) does not fit in bounds [{self.bottom_bound}, {self.top_bound}]"
        )

        self.speed = 5

    def move(self, pressed_keys: dict):
        # Move the character sprite based on pressed keys
        if pressed_keys[K_UP]:
            self.rect.move_ip(0, -self.speed)
        if pressed_keys[K_DOWN]:
            self.rect.move_ip(0, self.speed)
        if pressed_keys[K_LEFT]:
            self.rect.move_ip(-self.speed, 0)
        if pressed_keys[K_RIGHT]:
            self.rect.move_ip(self.speed, 0)

        # Restrict character to bounds
        if self.rect.top < self.top_bound:
            self.rect.top = self.top_bound
        elif self.rect.bottom >= self.bottom_bound:
            self.rect.bottom = self.bottom_bound

        if self.rect.left < self.left_bound:
            self.rect.left = self.left_bound
        elif self.rect.right >= self.right_bound:
            self.rect.right = self.right_bound
