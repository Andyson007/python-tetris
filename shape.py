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
