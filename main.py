# main.py

import sys
import os

# Thêm thư mục gốc vào path để import
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from game_manager import GameManager
from scenes.menu_scene import MenuScene

def main():
    manager = GameManager()
    
    first_scene = MenuScene(manager)
    manager.push_scene(first_scene)
    
    # Chạy game
    manager.run()

if __name__ == "__main__":
    main()