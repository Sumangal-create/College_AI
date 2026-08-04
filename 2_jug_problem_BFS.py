def bfs_water_jug():
    start = (8, 0, 0)   # Initial state: 8L jug full, 5L & 3L empty
    goal = (4, 4, 0)    # Goal state

    queue = [(start, [start])]
    visited = [start]

    while queue:
        (a, b, c), path = queue.pop(0)

        if (a, b, c) == goal:
            print("Path of states:")
            for state in path:
                print(state, end=" ")
            return

        next_states = []

        # 1. Pour 8L -> 5L
        pour = min(a, 5 - b)
        next_states.append((a - pour, b + pour, c))

        # 2. Pour 8L -> 3L
        pour = min(a, 3 - c)
        next_states.append((a - pour, b, c + pour))

        # 3. Pour 5L -> 8L
        pour = min(b, 8 - a)
        next_states.append((a + pour, b - pour, c))

        # 4. Pour 5L -> 3L
        pour = min(b, 3 - c)
        next_states.append((a, b - pour, c + pour))

        # 5. Pour 3L -> 8L
        pour = min(c, 8 - a)
        next_states.append((a + pour, b, c - pour))

        # 6. Pour 3L -> 5L
        pour = min(c, 5 - b)
        next_states.append((a, b + pour, c - pour))

        for state in next_states:
            if state not in visited:
                visited.append(state)
                queue.append((state, path + [state]))

    print("No solution found.")


print("Water Jug Problem (8L, 5L & 3L):")
bfs_water_jug()
