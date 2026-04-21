from src.core_logic import get_start_goal, get_neighbors, print_maze_with_path

def dfs(maze):
    start, goal = get_start_goal(maze)
    stack = [(start, [start])]
    visited = set([start])
    
    while stack:
        current, path = stack.pop()
        
        # Nếu tìm được đích
        if current == goal:
            print_maze_with_path(maze, path, len(visited))
            return path
        
        # Duyệt các ô láng giềng
        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = path + [neighbor]
                stack.append((neighbor, new_path))
    
    print(f"Không tìm thấy đường đi! Đã duyệt {len(visited)} ô")
    return None