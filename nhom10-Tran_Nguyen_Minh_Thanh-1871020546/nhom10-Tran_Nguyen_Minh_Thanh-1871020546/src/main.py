import sys
import os

# Thêm thư mục gốc vào sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from maps.maze_basic import maze as basic_maze
from maps.maze_hard import maze as hard_maze
from src.bfs_solver import bfs
from src.dfs_solver import dfs

def print_header(text):
    print("\n" + "="*50)
    print(f"  {text}")
    print("="*50)

def print_section(text):
    print(f"\n {text}")
    print("-"*50)

if __name__ == "__main__":
    print_header(" ROBOT CỨU HỘ PCCC ")
    print("  Tìm kiếm nạn nhân bằng BFS & DFS")
    
    while True:
        print("\n" + "="*50)
        print("   CHỌN BẢN ĐỒ")
        print("="*50)
        print("  1️  Bản đồ cơ bản (5x5)")
        print("  2️  Bản đồ khó (10x10)")
        print("  3️  Chạy tất cả")
        print("  4️  Thoát")
        print("="*50)
        
        choice = input(" Chọn (1-4): ").strip()
        
        if choice == "1":
            print_header(" BẢN ĐỒ CƠ BẢN (5x5)")
            
            print_section(" Chạy BFS...")
            result_bfs = bfs(basic_maze)
            
            print_section(" Chạy DFS...")
            result_dfs = dfs(basic_maze)
            
        elif choice == "2":
            print_header(" BẢN ĐỒ KHÓ (10x10)")
            
            print_section(" Chạy BFS...")
            result_bfs = bfs(hard_maze)
            
            print_section(" Chạy DFS...")
            result_dfs = dfs(hard_maze)
            
        elif choice == "3":
            print_header(" BẢN ĐỒ CƠ BẢN (5x5)")
            
            print_section(" Chạy BFS...")
            result_bfs = bfs(basic_maze)
            
            print_section(" Chạy DFS...")
            result_dfs = dfs(basic_maze)
            
            print_header(" BẢN ĐỒ KHÓ (10x10)")
            
            print_section(" Chạy BFS...")
            result_bfs = bfs(hard_maze)
            
            print_section(" Chạy DFS...")
            result_dfs = dfs(hard_maze)
            
        elif choice == "4":
            print("\n Tạm biệt! Hẹn gặp lại.\n")
            break
        else:
            print(" Lựa chọn không hợp lệ. Vui lòng thử lại.")