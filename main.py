import pygame
from game import Game

pygame.init()

screen = pygame.display.set_mode((720, 720), flags=pygame.RESIZABLE)
game = Game([(255, 255, 255)] * 7)
clock = pygame.time.Clock()
running = True

bindings = {
        'a': "move_left",
        'u': "move_right",
        'o': "rotate_ccw",
        'e': "rotate_cw",
        ' ': "hold",
    }
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == 771:
            if event.dict['text'] in bindings:
                game.handle_input(bindings[event.dict['text']])
    screen.fill("black")

    game.render(screen)

    pygame.display.flip()

    if not game.tick():
        running = False;
        print("You lost :(")

    clock.tick(10)

pygame.quit()
