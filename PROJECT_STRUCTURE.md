# Dhaka Metro Runner - Project Structure

## Pure Python Implementation

This project uses **ONLY Python** with PyOpenGL for 3D graphics.

## Project Files

### Core Python Files

```
.
├── main.py                    # Main game loop and window management
├── track_generator.py         # Infinite track generation
├── platform_generator.py      # Metro platform generation
├── background_generator.py     # Pillars and electric lines
├── obstacle_generator.py       # Static and dynamic obstacles
├── train_generator.py          # Moving metro trains
├── hazard_generator.py         # Environmental hazards
└── requirements.txt            # Python dependencies
```

### Documentation Files

```
.
├── README.md                          # Main project documentation
├── README_PYTHON.md                   # Python-specific documentation
├── README_ASSIGNMENT.md               # Assignment compliance
├── ASSIGNMENT_COMPLIANCE.md           # Function usage compliance
├── INFINITE_TRACK_GENERATION.md       # Track generation docs
├── OBSTACLES_IMPLEMENTATION.md        # Obstacles documentation
├── OBSTACLES_SUMMARY.md               # Obstacles summary
├── TRAINS_HAZARDS_IMPLEMENTATION.md  # Trains & hazards docs
├── TRAINS_HAZARDS_SUMMARY.md         # Trains & hazards summary
├── IMPLEMENTATION_SUMMARY.md          # Implementation summary
└── PROJECT_STRUCTURE.md               # This file
```

### Test Files

```
.
└── test_track_generation.py  # Test script for track generation
```

## Removed Files

The following non-Python files have been removed:
- ❌ C++ files (src/*.cpp, src/*.h)
- ❌ C# files (Assets/Scripts/**/*.cs)
- ❌ CMakeLists.txt (C++ build file)
- ❌ setup_and_build.ps1 (C++ build script)
- ❌ Shader files (shaders/*.glsl) - Not needed for immediate mode OpenGL

## Language & Libraries

- **Language**: Python 3.7+
- **Graphics**: PyOpenGL (OpenGL immediate mode)
- **Window Management**: GLFW (via glfw Python package)
- **Math**: Built-in math module

## Installation

```bash
pip install -r requirements.txt
```

## Running

```bash
python main.py
```

## All Code is Python

✅ **100% Python** - No C++, C#, or other languages
✅ **PyOpenGL only** - No other graphics libraries
✅ **Immediate mode OpenGL** - No shaders needed

