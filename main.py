from environment import GridEnvironment
from bfs import bfs_tree, bfs_graph
from dfs import dfs_tree, dfs_graph
from visualizer import visualize

env = GridEnvironment()

bfs_t = bfs_tree(env)
bfs_g = bfs_graph(env)

dfs_t = dfs_tree(env, depth_limit=30)
dfs_g = dfs_graph(env)

print("BFS Tree:", bfs_t)
print("BFS Graph:", bfs_g)
print("DFS Tree:", dfs_t)
print("DFS Graph:", dfs_g)

visualize(env.grid, bfs_t[0], "BFS Tree Search")
visualize(env.grid, bfs_g[0], "BFS Graph Search")
visualize(env.grid, dfs_t[0], "DFS Tree Search")
visualize(env.grid, dfs_g[0], "DFS Graph Search")
