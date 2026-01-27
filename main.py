import pygame
from game import Game

pygame.init()

screen = pygame.display.set_mode((720, 720), flags=pygame.RESIZABLE)
game = Game([
    (0, 255, 255),
    (0, 0, 255),
    (255, 172, 28),
    (255, 0, 0),
    (0, 255, 0),
    (255, 255, 0),
    (255, 0, 255),
])
clock = pygame.time.Clock()
running = True

bindings = {
        'a': "move_left",
        'u': "move_right",
        'o': "rotate_ccw",
        'e': "rotate_cw",
        't': "soft_drop",
        ' ': "hard_drop",
        'n': "hold",
    }

counter = 0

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

    if counter % 30 == 0:
        if not game.tick():
            running = False;
            print("You lost :(")

    clock.tick(60)
    counter += 1

pygame.quit()
