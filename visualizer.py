import matplotlib.pyplot as plt
import numpy as np

def visualize(grid, path, title):
    grid = np.array(grid)

    plt.imshow(grid, cmap="gray_r")
    if path:
        xs = [p[1] for p in path]
        ys = [p[0] for p in path]
        plt.plot(xs, ys, color='red', linewidth=2)

    plt.title(title)
    plt.grid(True)
    plt.show()
