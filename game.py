from math import floor
from shape import Shape
import pygame
import random
WIDTH = 10
HEIGHT = 40

class Game:
    def __init__(self, colors: list):
        self._colors = colors
        # placeholder
        self._tiles = [Shape(x, random.randint(0, 4)) for x in range(7)]
        random.shuffle(self._tiles)
        self._curr = self._tiles.pop()
        self._curr_pos = (0, 0)
        self._grid = [[None for x in range(WIDTH)] for y in range(HEIGHT)]

    def handle_input(self, input):
        match input:
            case "move_left": pass
            case "move_right": pass
            case "rotate_ccw": pass
            case "rotate_cw": pass
            case x: print("Unhandled input:", x)
        print(input)
    def render(self, surface):
        cell_width = floor(surface.get_width() / WIDTH)
        cell_height = floor(surface.get_height() / HEIGHT)
        for i in range(HEIGHT):
            for j in range(WIDTH):
                if self._grid[i][j] is None:
                    color = (0, 0, 0)
                else:
                    color = self._colors[self._grid[i][j]]
                pygame.draw.rect(surface, color, (j * cell_width, i * cell_height, cell_width, cell_height))
        req_width = self._curr.get_width()
        req_height = self._curr.get_height()
        self._curr.render(self._colors, surface.subsurface(self._curr_pos[0] * cell_width, self._curr_pos[1] * cell_height, cell_width * req_width, cell_height * req_height))
