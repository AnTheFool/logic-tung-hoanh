import os
import sys
from .colors import *

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))

    return os.path.join(base_path, relative_path)

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 650
FPS = 30
GAME_TITLE = 'Logic tung hoành'

PALETTE = [RED, GREEN, BLUE, YELLOW, ORANGE, PURPLE, CYAN, GRAY]

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_PATH = resource_path(os.path.join('assets', 'fonts', 'Roboto-ExtraBold.ttf'))

NUM_ROWS = 8
NUM_COLS = 5

NUM_H_OBJECTS = 6
NUM_V_OBJECTS = 5

BASE_SPEED = 5

# Horizontal objects
H_OBJ_WIDTH = 100
H_OBJ_HEIGHT = 50
H_START_Y = 25
H_SPACING_Y = 75
H_SPACING_X = 150

# Vertical objects
V_OBJ_WIDTH = 50
V_OBJ_HEIGHT = 100
V_START_X = 100
V_SPACING_X = 150
V_SPACING_Y = 150

# Font
DEFAULT_FONT_SIZE = 15

MODE_SPEEDS = [
    4,  # Mode 1
    6,  # Mode 2
    8,  # Mode 3
    10, # Mode 4
    12  # Mode 5
]
MODE_DIFFICULTIES = [
    'hard',    # Mode 1
    'hard',    # Mode 2
    'medium',  # Mode 3
    'medium',  # Mode 4
    'easy'     # Mode 5
]