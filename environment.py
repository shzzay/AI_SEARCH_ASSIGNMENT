import numpy as np

class GridEnvironment:
    def __init__(self):
        # 0 = free space, 1 = obstacle
        self.grid = np.array([
            [0,0,0,0,0],
            [0,1,1,1,0],
            [0,0,0,1,0],
            [0,1,0,0,0],
            [0,0,0,0,0]
        ])

        self.start = (0, 0)
        self.goal = (4, 4)

    def is_valid(self, position):
        x, y = position
        return (
            0 <= x < self.grid.shape[0] and
            0 <= y < self.grid.shape[1] and
            self.grid[x][y] == 0
        )

    def get_neighbors(self, position):
        x, y = position
        moves = [(-1,0), (1,0), (0,-1), (0,1)]
        neighbors = []

        for dx, dy in moves:
            new_pos = (x + dx, y + dy)
            if self.is_valid(new_pos):
                neighbors.append(new_pos)

        return neighbors
