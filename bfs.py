from collections import deque
import time

def bfs_tree(env):
    start_time = time.time()

    queue = deque([(env.start, [env.start])])
    visited_count = 0

    while queue:
        current, path = queue.popleft()
        visited_count += 1

        if current == env.goal:
            return path, time.time() - start_time, len(path)-1, visited_count

        for neighbor in env.get_neighbors(current):
            queue.append((neighbor, path + [neighbor]))

    return None, time.time() - start_time, None, visited_count


def bfs_graph(env):
    start_time = time.time()

    queue = deque([(env.start, [env.start])])
    visited = set()
    visited_count = 0

    while queue:
        current, path = queue.popleft()

        if current in visited:
            continue

        visited.add(current)
        visited_count += 1

        if current == env.goal:
            return path, time.time() - start_time, len(path)-1, visited_count

        for neighbor in env.get_neighbors(current):
            if neighbor not in visited:
                queue.append((neighbor, path + [neighbor]))

    return None, time.time() - start_time, None, visited_count
