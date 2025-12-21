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
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    running = True
    # Game loop
    while running:
        # Check for game closing event
        for event in pygame.event.get():
            if event.type == KEYDOWN:
                # key pressed
                if event.key == K_ESCAPE:
                    running = False
            elif event.type == QUIT:
                # close window button clicked
                running = False

        # Create background
        screen.fill((255, 255, 255))

        # Create a surface
        surf = pygame.Surface((50, 50))
        surf.fill((0, 0, 0))

        # Draw surf onto screen
        surf_loc = (
            (SCREEN_WIDTH - surf.get_width()) / 2,
            (SCREEN_HEIGHT - surf.get_height()) / 2,
        )
        screen.blit(surf, surf_loc)

        # rect = surf.get_rect()
        pygame.display.flip()


if __name__ == "__main__":
    main()
