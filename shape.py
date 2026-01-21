import pygame
from math import floor
class Shape:
    def __init__(self, idx: int, rotation: int):
        self._id = idx
        self._rotation = rotation % 4

    def rotated_ccw(self):
        clone = Shape(self._id, self._rotation)
        clone._rotation = (clone._rotation + 3) % 4

    def rotated_cw(self):
        clone = Shape(self._id, self._rotation)
        clone._rotation = (clone._rotation + 1) % 4

    def get_leftmost_offset(self) -> int:
        grid = self.get_grid()
        size = len(grid[0])
        for i in range(size):
            for j in range(size):
                if grid[j][i]:
                    return i

    def get_bottom_offset(self) -> int:
        grid = self.get_grid()
        size = len(grid[0])
        for i in range(size):
            for j in range(size):
                if grid[size - i - 1][j]:
                    return i

    def get_rightmost_offset(self) -> int:
        grid = self.get_grid()
        size = len(grid[0])
        for i in range(size):
            for j in range(size):
                if grid[j][size - i - 1]:
                    return i

    def get_top_ofset(self) -> int:
        grid = self.get_grid()
        size = len(grid[0])
        for i in range(size):
            for j in range(size):
                if grid[i][j]:
                    return i

    def get_width(self):
        return len(self.get_grid()[0])

    def get_height(self):
        return len(self.get_grid()[0])

    def render(self, surface):
        cell_width = floor(surface.get_width() / self.get_width())
        cell_height = floor(surface.get_height() / self.get_height())
        grid = self.get_grid()
        for i, row in enumerate(grid):
            for j, square in enumerate(row):
                if square:
                    pygame.draw.rect(surface, (255, 0, 0), (i * cell_width, j * cell_height, cell_width, cell_height))
        pass



    def get_grid(self):
        match self._id:
            case 0:
                return rotate(self._rotation, 
                              [
                                  [False, False, False, False],
                                  [True, True, True, True],
                                  [False, False, False, False],
                                  [False, False, False, False],
                              ]
                          )
            case 1:
                return rotate(self._rotation, 
                              [
                                  [False, False, False],
                                  [True, True, True],
                                  [False, False, True],
                              ]
                          )
            case 2:
                return rotate(self._rotation, 
                              [
                                  [False, False, True],
                                  [True, True, True],
                                  [False, False, False],
                              ]
                          )
            case 3:
                return rotate(self._rotation, 
                              [
                                  [True, True, False, False],
                                  [False, True, True, False],
                                  [False, False, False, False],
                                  [False, False, False, False],
                              ]
                          )
            case 4:
                return rotate(self._rotation, 
                              [
                                  [False, False, True, True],
                                  [False, True, True, False],
                                  [False, False, False, False],
                                  [False, False, False, False],
                              ]
                          )
            case 5:
                return rotate(self._rotation, 
                              [
                                  [False, False, False, False],
                                  [False, True, True, False],
                                  [False, True, True, False],
                                  [False, False, False, False],
                              ]
                          )
            case 6:
                return rotate(self._rotation, 
                              [
                                  [False, True, False],
                                  [True, True, True],
                                  [False, False, False],
                              ]
                          )
def rotate(amount, grid):
    print(amount, grid)
    print(grid[0])
    if amount == 0:
        return grid
    ret = []
    for i in range(len(grid[0])):
        next = []
        for j in range(len(grid)):
            next.append(grid[j][i])
        ret.append(next)
    return ret
