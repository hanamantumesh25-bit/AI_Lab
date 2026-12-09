def dls(graph, current, target, limit, path):
    if current == target:
        return path
    if limit <= 0:
        return None
        
    for neighbor in graph.get(current, []):
        if neighbor not in path:  # Avoid cycles in the current path
            result = dls(graph, neighbor, target, limit - 1, path + [neighbor])
            if result is not None:
                return result
                
    return None

def ids(graph, start, target, max_depth):
    for depth in range(max_depth + 1):
        print(f"Searching at depth limit: {depth}")
        path = dls(graph, start, target, depth, [start])
        if path is not None:
            return path
    return None

if __name__ == "__main__":
    # Sample graph represented as an adjacency list
    graph = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F', 'G'],
        'D': [],
        'E': ['H'],
        'F': [],
        'G': [],
        'H': []
    }
    
    start_node = 'A'
    goal_node = 'H'
    max_search_depth = 5
    
    result_path = ids(graph, start_node, goal_node, max_search_depth)
    
    if result_path:
        print(f"\nTarget '{goal_node}' found! Path: {' -> '.join(result_path)}")
    else:
        print(f"\nTarget '{goal_node}' not found within depth {max_search_depth}.")

