import pygame


class Character(pygame.sprite.Sprite):
    """A sprite for the player character"""

    def __init__(
        self,
        color: tuple[int],
        width: int,
        height: int,
        spawn_loc: tuple[int],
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
        assert len(spawn_loc) == 2, f"expected 2D spawn_loc, got {spawn_loc}"
        assert speed > 0

        super().__init__()

        self.surf = pygame.Surface((width, height))
        # Color the character Tyrian purple :)
        self.surf.fill(color)
        self.rect = self.surf.get_rect(center=spawn_loc)

        self.speed = speed
