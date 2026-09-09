from collections import deque

def water_jug_bfs(cap_a=3, cap_b=5, target_b=4):
    start_state = (0, 0)
    queue = deque([(start_state, [start_state])])
    visited = {start_state}
    
    while queue:
        (a, b), path = queue.popleft()
        
        if b == target_b:
            return path
        
        # Define all possible next states from current (a, b)
        possible_moves = [
            (cap_a, b),                              # Fill Jug A
            (a, cap_b),                              # Fill Jug B
            (0, b),                                  # Empty Jug A
            (a, 0),                                  # Empty Jug B
            # Pour A -> B
            (a - min(a, cap_b - b), b + min(a, cap_b - b)),
            # Pour B -> A
            (a + min(b, cap_a - a), b - min(b, cap_a - a))
        ]
        
        for next_state in possible_moves:
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [next_state]))
                
    return None

path = water_jug_bfs()
print("Water Jug BFS Path (Jug A, Jug B):")
for step in path:
    print(step)