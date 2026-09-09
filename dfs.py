def water_jug_dfs(cap_a=3, cap_b=5, target_b=4):
    start_state = (0, 0)
    stack = [(start_state, [start_state])]
    visited = {start_state}
    
    while stack:
        (a, b), path = stack.pop()
        
        if b == target_b:
            return path
            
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
                stack.append((next_state, path + [next_state]))
                
    return None

path = water_jug_dfs()
print("Water Jug DFS Path (Jug A, Jug B):")
for step in path:
    print(step)