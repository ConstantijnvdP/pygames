import pygame

from pygame.locals import (
    K_ESCAPE,
    KEYDOWN,
    QUIT,
)


def main():
    pygame.init()

    # Define constants for the screen width and height
    SCREEN_WIDTH = 800
    SCREEN_HEIGHT = 600

    # Create the screen object
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))  # noqa F841

    running = True
    # Game loop
    while running:
        for event in pygame.event.get():
            if event.type == KEYDOWN:
                # key pressed
                if event.key == K_ESCAPE:
                    running = False
            elif event.type == QUIT:
                # close window button clicked
                running = False


if __name__ == "__main__":
    main()
