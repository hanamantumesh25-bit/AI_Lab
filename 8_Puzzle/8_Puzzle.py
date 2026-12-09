from collections import deque

def get_neighbors(state):
    neighbors = []
    idx = state.index(0)
    row, col = divmod(idx, 3)
    
    # Possible moves: Up, Down, Left, Right
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    for dr, dc in moves:
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            new_idx = r * 3 + c
            new_state = list(state)
            new_state[idx], new_state[new_idx] = new_state[new_idx], new_state[idx]
            neighbors.append(tuple(new_state))
            
    return neighbors

def solve_8_puzzle(start, goal):
    queue = deque([(start, [start])])
    visited = {start}
    
    while queue:
        current, path = queue.popleft()
        
        if current == goal:
            return path
            
        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
                
    return None

def print_puzzle(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print("-" * 11)

if __name__ == "__main__":
    # 0 represents the blank space
    initial_state = (1, 2, 3, 
                     4, 0, 6, 
                     7, 5, 8)
    
    goal_state = (1, 2, 3, 
                  4, 5, 6, 
                  7, 8, 0)

    solution = solve_8_puzzle(initial_state, goal_state)
    
    if solution:
        print(f"Solved in {len(solution) - 1} moves:\n")
        for step in solution:
            print_puzzle(step)
    else:
        print("No solution found.")

