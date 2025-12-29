import time

def dfs_tree(env, depth_limit=30):
    start_time = time.time()

    stack = [(env.start, [env.start], 0)]
    visited_count = 0

    while stack:
        current, path, depth = stack.pop()
        visited_count += 1

        if current == env.goal:
            return path, time.time() - start_time, len(path)-1, visited_count

        if depth < depth_limit:
            for neighbor in env.get_neighbors(current):
                stack.append((neighbor, path + [neighbor], depth + 1))

    return None, time.time() - start_time, None, visited_count


def dfs_graph(env):
    start_time = time.time()

    stack = [(env.start, [env.start])]
    visited = set()
    visited_count = 0

    while stack:
        current, path = stack.pop()

        if current in visited:
            continue

        visited.add(current)
        visited_count += 1

        if current == env.goal:
            return path, time.time() - start_time, len(path)-1, visited_count

        for neighbor in env.get_neighbors(current):
            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor]))

    return None, time.time() - start_time, None, visited_count
