import pygame

from real_python.player import Player
from real_python.enemy import Enemy
from real_python.star import Star

from pygame.locals import (
    K_ESCAPE,
    KEYDOWN,
    QUIT,
)


def main():
    SCREEN_WIDTH = 800
    SCREEN_HEIGHT = 600

    pygame.init()

    # Init assets
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(wasd_bound=(0, 0, SCREEN_HEIGHT, SCREEN_WIDTH))
    enemies = pygame.sprite.Group()
    stars = pygame.sprite.Group()
    all_sprites = pygame.sprite.Group()
    all_sprites.add(player)

    # Create event for spawning enemies/stars
    SPAWN_ENEMY = pygame.USEREVENT + 1  # unique integer event ID
    pygame.time.set_timer(SPAWN_ENEMY, 500)
    SPAWN_STAR = pygame.USEREVENT + 2
    pygame.time.set_timer(SPAWN_STAR, 100)

    # Setup game clock
    clock = pygame.time.Clock()

    running = True
    # Game loop
    while running:
        for event in pygame.event.get():
            # Check for game close
            if event.type == KEYDOWN:
                # key pressed
                if event.key == K_ESCAPE:
                    break
            elif event.type == QUIT:
                # close window button clicked
                break

            # check to spawn enemy
            elif event.type == SPAWN_ENEMY:
                new_enemy = Enemy(
                    screen_width=SCREEN_WIDTH, screen_height=SCREEN_HEIGHT
                )
                enemies.add(new_enemy)
                all_sprites.add(new_enemy)

            # check to spawn star
            elif event.type == SPAWN_STAR:
                new_star = Star(screen_width=SCREEN_WIDTH, screen_height=SCREEN_HEIGHT)
                stars.add(new_star)
                all_sprites.add(new_star)

        # Move player
        pressed_keys = pygame.key.get_pressed()
        player.move(pressed_keys)

        # Move enemies
        enemies.update()
        stars.update()

        # Create background
        screen.fill((0, 0, 0))

        # Draw sprites
        for character in all_sprites:
            screen.blit(character.surf, character.rect)

        # check enemy collisions with player
        if pygame.sprite.spritecollideany(player, enemies):
            player.kill()
            running = False

        # rect = surf.get_rect()
        pygame.display.flip()

        # Lock framerate
        clock.tick(30)


if __name__ == "__main__":
    main()
