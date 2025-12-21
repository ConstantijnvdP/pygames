import random

from real_python.character import Character


class Enemy(Character):
    """A sprite for an enemy"""

    def __init__(self, screen_width: int, screen_height: int):
        """Initialize enemy

        Args:
            screen_width: pixel width of the game area
            screen_height: pixel height of the game area
        """
        red = (180, 0, 0)
        width = 20
        height = 10
        random_spawn_loc = (
            random.randint(screen_width + 20, screen_width + 100),
            random.randint(0, screen_height),
        )
        speed = random.randint(5, 20)
        super().__init__(
            color=red,
            width=width,
            height=height,
            spawn_loc=random_spawn_loc,
            speed=speed,
        )

    def update(self):
        self.rect.move_ip(-self.speed, 0)
        if self.rect.right < 0:
            self.kill()
