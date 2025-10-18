# Logic Tung Hoành 🧩

A challenging mathematical sequence recognition game built with Python and Pygame. Players must identify patterns in moving mathematical sequences and find missing values within a time limit.

## 🎯 Game Overview

**Logic Tung Hoành** is an educational puzzle game that tests players' ability to recognize mathematical patterns. The game presents moving colored rectangles containing numbers that follow various mathematical sequences. Players must quickly identify the underlying patterns and find missing values in two selected sequences.

## 🎮 How to Play

1. **Start the Game**: Click "BẮT ĐẦU" (Start) on the main menu
2. **Briefing Phase**: Observe two example sequences that will be highlighted (5 seconds)
3. **Countdown**: Get ready with a 3-second countdown
4. **Gameplay**: Watch moving objects with numbers following different mathematical patterns
5. **Answer Phase**: Press SPACE to answer, then input the missing values for the two highlighted sequences
6. **Progress**: Complete 5 modes with increasing difficulty and speed

## 📊 Game Mechanics

### Difficulty Progression
- **Mode 1-2**: Hard difficulty with large numbers
- **Mode 3**: Medium difficulty 
- **Mode 4**: Medium difficulty with higher speed
- **Mode 5**: Easy difficulty with fastest speed

### Scoring System
- Players earn 1 point for each correctly solved mode
- Only time from correctly solved modes counts toward total time
- Maximum score: 5/5 modes

### Mathematical Sequences
The game features 6 different types of mathematical sequences:

1. **Arithmetic Progression** (`logic/addition.py`)
   - Pattern: a, a+d, a+2d, a+3d, ...
   - Example: 5, 12, 19, 26, 33

2. **Geometric Progression** (`logic/multiplication.py`) 
   - Pattern: a, a×q, a×q², a×q³, ...
   - Example: 2, 6, 18, 54, 162

3. **Fibonacci Sequence** (`logic/fibonacci.py`)
   - Pattern: a, b, a+b, a+2b, 2a+3b, ...
   - Example: 1, 1, 2, 3, 5, 8

4. **Tribonacci Sequence** (`logic/tribonacci.py`)
   - Pattern: a, b, c, a+b+c, b+c+(a+b+c), ...
   - Example: 1, 1, 1, 3, 5, 9

5. **3a + 2b Recurrence** (`logic/three_a_two_b.py`)
   - Pattern: a, b, 3b+2a, 3(3b+2a)+2b, ...
   - Example: 1, 2, 8, 26, 102

6. **2a + 3b Recurrence** (`logic/two_a_three_b.py`)
   - Pattern: a, b, 2b+3a, 2(2b+3a)+3b, ...
   - Example: 1, 2, 7, 20, 61

## 🏗️ Project Structure

```
logic-tung-hoanh/
├── main.py                 # Entry point
├── game_manager.py         # Core game logic and state management
├── test_logic.py          # Unit tests for sequence generators
├── main.spec              # PyInstaller specification
├── logic/                 # Mathematical sequence generators
│   ├── addition.py        # Arithmetic progressions
│   ├── multiplication.py  # Geometric progressions  
│   ├── fibonacci.py       # Fibonacci sequences
│   ├── tribonacci.py      # Tribonacci sequences
│   ├── three_a_two_b.py   # 3a+2b recurrence relations
│   └── two_a_three_b.py   # 2a+3b recurrence relations
├── scenes/                # Game screens/states
│   ├── base_scene.py      # Abstract scene class
│   ├── menu_scene.py      # Main menu
│   ├── briefing_scene.py  # Pattern preview screen
│   ├── gameplay_scene.py  # Main game screen
│   ├── answer_scene.py    # Answer input screen
│   └── result_scene.py    # Final results screen
├── objects/               # Game entities
│   ├── button.py          # Interactive buttons
│   ├── input_box.py       # Text input fields
│   ├── horizontal_move.py # Horizontally moving rectangles
│   └── vertical_move.py   # Vertically moving rectangles
├── utils/                 # Utilities and constants
│   ├── constants.py       # Game configuration
│   └── colors.py          # Color definitions
└── assets/               # Game resources
    └── fonts/            # Font files
```

## 🛠️ Technical Implementation

### Core Technologies
- **Python 3.x**: Main programming language
- **Pygame**: Graphics and game engine
- **PyInstaller**: Executable building (main.spec)

### Key Features
- **Scene Management**: Stack-based scene system for different game states
- **Dynamic Sequence Generation**: Parameterized algorithms for various mathematical patterns
- **Responsive UI**: Hover effects, input validation, and visual feedback
- **Difficulty Scaling**: Adaptive number ranges and speeds based on game progression
- **Pattern Recognition**: Multiple concurrent sequences with different visual representations

### Code Organization
- **Separation of Concerns**: Logic generators, UI components, and game states are cleanly separated
- **Inheritance**: Base classes for scenes and moving objects
- **Configuration**: Centralized constants for easy gameplay tuning
- **Error Handling**: Input validation and boundary checking for mathematical sequences

## 🎨 Visual Design

### Layout
- **Moving Grid Pattern**: 8 horizontal rows × 6 objects, 5 vertical columns × 5 objects
- **Color Coding**: Each sequence type has a unique color for easy identification
- **Dynamic Movement**: Objects move at different speeds and directions per mode
- **Clean UI**: Minimalist design with clear visual hierarchy

### Animation
- **Horizontal Movement**: Objects scroll left and right with screen wrapping
- **Vertical Movement**: Objects scroll up and down with screen wrapping  
- **Speed Progression**: Movement speed increases with each mode
- **Visual Feedback**: Color changes, hover effects, and disabled states

## 🧪 Testing

The project includes comprehensive testing in `test_logic.py`:
- Tests all 6 sequence generators
- Validates both easy and hard difficulty modes
- Checks sequence generation with different parameters
- Verifies missing value calculation accuracy

## 🚀 Building and Running

### Running from Source
```bash
python main.py
```

### Building Executable
```bash
pyinstaller main.spec
```

### Testing Sequence Logic
```bash
python test_logic.py
```

## 🎓 Educational Value

This game helps develop:
- **Pattern Recognition**: Identifying mathematical sequences and relationships
- **Mental Math**: Quick calculation and number sense
- **Logical Thinking**: Understanding recurrence relations and mathematical progressions
- **Time Management**: Working under pressure with time constraints
- **Focus and Attention**: Tracking multiple moving sequences simultaneously

## 🔧 Configuration

Key settings in `utils/constants.py`:
- `MODE_SPEEDS`: Movement speed for each mode [4, 6, 8, 10, 12]
- `MODE_DIFFICULTIES`: Difficulty levels ['hard', 'hard', 'medium', 'medium', 'easy']
- Screen dimensions, object sizes, and spacing parameters
- Color palette and font specifications

## 🎯 Future Enhancements

Potential improvements could include:
- Additional mathematical sequence types (polynomial, exponential, etc.)
- Customizable difficulty settings
- Score leaderboards and achievements  
- Sound effects and background music
- Multiple language support
- Online multiplayer modes

---

**Author**: An Doan
**Language**: Python with Vietnamese UI text  
**License**: Educational/Personal Use  
**Platform**: Cross-platform (Windows, Mac, Linux)