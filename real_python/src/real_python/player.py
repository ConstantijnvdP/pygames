from pygame.locals import (
    K_UP,
    K_DOWN,
    K_LEFT,
    K_RIGHT,
)

from real_python.character import Character


class Player(Character):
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

        tyrian_purple = (102, 2, 60)
        width = 75
        height = 25
        super().__init__(
            color=tyrian_purple,
            width=width,
            height=height,
            spawn_loc=(width // 2, height // 2),
            speed=5,
        )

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
