from math import floor
from shape import Shape
import pygame
import random
WIDTH = 10
HEIGHT = 20

class Game:
    def __init__(self, colors: list):
        self._colors = colors
        self._tiles = []
        self._hold = None
        self._has_held = False
        self._grid = [[None for x in range(WIDTH)] for y in range(HEIGHT)]
        self.create_new_tile()

    def create_new_tile(self) -> bool:
        """Returns False if this is a losing state"""
        if len(self._tiles) <= 1:
            last = None
            if len(self._tiles) != 0:
                last = self._tiles.pop()
            self._tiles = [Shape(x, random.randint(0, 4)) for x in range(7)]
            if last is not None:
                self._tiles.append(last)
        self._curr = self._tiles.pop()
        self._curr_pos = [0, 0]

        grid = self._curr.get_grid()
        for j, row in enumerate(grid):
            if j + self._curr_pos[1] >= len(self._grid): continue
            for i, square in enumerate(row):
                if i + self._curr_pos[0] >= len(self._grid[0]): continue
                if square and self._grid[j + self._curr_pos[1]][i + self._curr_pos[0]] is not None:
                    return False;
        return True

    def handle_input(self, input):
        match input:
            case "move_left": self.move_left()
            case "move_right": self.move_right()
            case "soft_drop": self.move_down()
            case "hard_drop": self.hard_drop()
            case "rotate_ccw": self.rotate_ccw()
            case "rotate_cw": self.rotate_cw()
            case "hold": self.hold()
            case x: print("Unhandled input:", x)

    def render(self, surface):
        width = surface.get_width()
        height = surface.get_height()
        self.render_grid(surface.subsurface((0, 0, width * 0.7, height * 0.7)))
        pygame.draw.rect(surface, (0xda, 0xda, 0xda), (0, 0, width * 0.7, height * 0.7), 5)
        tile = self._tiles[-1]
        tile.render(surface.subsurface((width*0.8, height * 0.2, width * 0.1, height * 0.06)), self._colors, tile.get_width(), tile.get_height(), 0)
        if self._hold is not None:
            self._hold.render(surface.subsurface((width*0.8, height * 0.3, width * 0.1, height * 0.06)), self._colors, self._hold.get_width(), self._hold.get_height(), 0)

    def render_grid(self, surface):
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
        actual_width = min(self._curr_pos[0] + req_width, WIDTH) - self._curr_pos[0]
        req_height = self._curr.get_height()
        actual_height = min(self._curr_pos[1] + req_height, HEIGHT) - self._curr_pos[1]
        left_offset = self._curr.get_leftmost_offset()
        self._curr.render(surface.subsurface((
                    self._curr_pos[0] + left_offset) * cell_width,
                    self._curr_pos[1] * cell_height,
                    cell_width * (actual_width - left_offset),
                    cell_height * actual_height),
                self._colors, 
                actual_width - left_offset,
                actual_height,
                left_offset,
              )

    def tick(self) -> bool:
        """Returns False if this is a loosing state"""
        if not self.can_move_down():
            self.place_tile(self._curr, self._curr_pos)
            self.clear_lines()
            return self.create_new_tile()
        
        self._curr_pos[1] += 1
        return True

    def can_move_down(self) -> bool:
        return self.is_valid_state([self._curr_pos[0], self._curr_pos[1] + 1])

    def is_valid_state(self, pos = None):
        if pos == None:
            pos = self._curr_pos
        grid = self._curr.get_grid()
        for j, row in enumerate(grid):
            for i, square in enumerate(row):
                if j + pos[1] >= len(self._grid) or i + pos[0] >= len(self._grid[0]):
                    if square: return False
                    else: continue
                if j + pos[1] < 0 or i + pos[0] < 0:
                    if square: return False
                    else: continue
                if square and self._grid[j + pos[1]][i + pos[0]] is not None:
                    return False;
        return True

    def place_tile(self, tile, pos = None):
        if pos is None:
            pos = self._curr_pos
        self._has_held = False
        grid = tile.get_grid()
        for j, row in enumerate(grid):
            if j + pos[1] >= len(self._grid): continue
            for i, square in enumerate(row):
                if i + pos[0] >= len(self._grid[0]): continue
                if square:
                    assert self._grid[j + pos[1]][i + pos[0]] is None
                    self._grid[j + pos[1]][i + pos[0]] = tile.id()

    def move_left(self): 
        if self._curr_pos[0] + self._curr.get_leftmost_offset() == 0:
            return
        self._curr_pos[0] -= 1
        if not self.is_valid_state():
            self._curr_pos[0] += 1

    def move_right(self): 
        if self._curr_pos[0] - self._curr.get_rightmost_offset() + self._curr.get_width() == WIDTH:
            return
        self._curr_pos[0] += 1
        if not self.is_valid_state():
            self._curr_pos[0] -= 1

    def move_down(self): 
        self._curr_pos[1] += 1
        if not self.is_valid_state():
            self._curr_pos[1] -= 1

    def rotate_ccw(self): 
        self._curr.rotate_ccw()
        if not self.is_valid_state():
            self._curr.rotate_cw()

    def rotate_cw(self):
        self._curr.rotate_cw()
        if not self.is_valid_state():
            self._curr.rotate_ccw()

    def hold(self):
        if self._has_held:
            return
        self._has_held = True
        if self._hold is None:
            self._hold = self._curr
            self.create_new_tile()
            return
        self._hold, self._curr = self._curr, self._hold
        self._curr_pos = [0, 0]

    def hard_drop(self):
        while self.is_valid_state():
            self._curr_pos[1] += 1
        self._curr_pos[1] -= 1
        self.place_tile(self._curr)
        self.clear_lines()
        return self.create_new_tile()


    def clear_lines(self):
        i = 0
        while i < HEIGHT:
            if all(map(lambda x: x is not None, self._grid[i])):
                self._grid.pop(i)
                self._grid.insert(0, [None] * WIDTH)
                i-=1
            i += 1
