import pygame

from real_python.player import Player

from pygame.locals import (
    K_ESCAPE,
    KEYDOWN,
    QUIT,
)


def check_close_game() -> bool:
    # Check for game closing event
    for event in pygame.event.get():
        if event.type == KEYDOWN:
            # key pressed
            if event.key == K_ESCAPE:
                return True
        elif event.type == QUIT:
            # close window button clicked
            return True

    return False


def main():
    SCREEN_WIDTH = 800
    SCREEN_HEIGHT = 600

    pygame.init()

    # Init assets
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(wasd_bound=(0, 0, SCREEN_HEIGHT, SCREEN_WIDTH))

    running = True
    # Game loop
    while running:
        if check_close_game():
            break

        # Move player
        pressed_keys = pygame.key.get_pressed()
        player.move(pressed_keys)

        # Create background
        screen.fill((255, 255, 255))

        # Draw player on screen
        screen.blit(player.surf, player.rect)

        # rect = surf.get_rect()
        pygame.display.flip()


if __name__ == "__main__":
    main()
