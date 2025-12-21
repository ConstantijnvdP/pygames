import pygame
from pygame.locals import (
    K_UP,
    K_DOWN,
    K_LEFT,
    K_RIGHT,
)


class Character(pygame.sprite.Sprite):
    """A sprite for the player character"""

    def __init__(
        self,
        color: tuple[int],
        wasd_bound: tuple[int],
        width: int,
        height: int,
        speed: int,
    ):
        """Initialize a character, e.g. a player or enemy

        Args:
            color: a tuple of ints representing a color as a mix of Red, Green, and Blue
            wasd_bound: a tuple of 4 ints, representing the boundaries of where the
                character can move. The bounds are indexed by the WASD movement
                directions: Up, Left, Down, Right.
            width: number of pixels wide of character sprite
            height: number of pixels tall of character sprite
            speed: number of pixels to move per key press
        """
        assert len(color) == 3, f"expected an RGB color tuple, got {color}"
        assert len(wasd_bound) == 4, (
            f"wasd_bound expects a tuple of 4 ints, got {wasd_bound}."
        )
        assert speed > 0

        super().__init__()

        # Set bounds
        self.top_bound = wasd_bound[0]
        self.left_bound = wasd_bound[1]
        self.bottom_bound = wasd_bound[2]
        self.right_bound = wasd_bound[3]

        # Check that character fits in bounds
        assert width <= self.right_bound - self.left_bound, (
            f"Character width ({width}) does not fit in bounds [{self.left_bound}, {self.right_bound}]"
        )
        assert height <= self.bottom_bound - self.top_bound, (
            f"Character height ({height}) does not fit in bounds [{self.bottom_bound}, {self.top_bound}]"
        )

        self.surf = pygame.Surface((width, height))
        # Color the character Tyrian purple :)
        self.surf.fill(color)
        self.rect = self.surf.get_rect()

        self.speed = speed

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
