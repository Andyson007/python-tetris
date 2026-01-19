import pygame
from game import Game

pygame.init()

screen = pygame.display.set_mode((720, 720), flags=pygame.RESIZABLE)
game = Game()
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        match event.type:
            case pygame.QUIT:
                running = False

    screen.fill("black")

    game.render(screen)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
