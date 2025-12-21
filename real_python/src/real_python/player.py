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
        tyrian_purple = (102, 2, 60)
        super().__init__(
            color=tyrian_purple, wasd_bound=wasd_bound, width=75, height=25, speed=5
        )
