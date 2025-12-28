# Dhaka Metro Runner - Pure Python Implementation

A 3D endless runner game inspired by the Dhaka Metro Rail system, implemented entirely in **Python** using **PyOpenGL**.

## 🎯 Project Overview

This project is a complete 3D game built using:
- **Python 3.7+** (ONLY Python - no other languages)
- **PyOpenGL** for 3D graphics (immediate mode OpenGL)
- **GLFW** for window management

## ✨ Features

### Core Environment
- **Infinite Track Generation** - Procedurally generated metro tracks
- **Metro Platforms** - Platforms with safety edges
- **Background Elements** - Pillars and electric lines

### Gameplay Elements
- **Static Obstacles** - Fixed position obstacles (pillars, walls, barriers)
- **Dynamic Obstacles** - Moving obstacles (sliding blocks, rotating barriers)
- **Moving Metro Trains** - Trains that travel back and forth along the track
- **Environmental Hazards** - Rotating arms, moving blocks, expanding obstacles

## 📁 Project Structure

```
.
├── main.py                    # Main game loop
├── track_generator.py         # Track generation
├── platform_generator.py     # Platform generation
├── background_generator.py    # Background elements
├── obstacle_generator.py      # Static & dynamic obstacles
├── train_generator.py         # Moving metro trains
├── hazard_generator.py       # Environmental hazards
├── requirements.txt          # Python dependencies
└── [Documentation files]     # Various .md files
```

## 🚀 Quick Start

### Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

### Running the Game

```bash
python main.py
```

## 🎮 Controls

- **W/A/S/D** - Move camera
- **Mouse** - Look around
- **Left/Right Arrow Keys** - Move player left/right on track
- **ESC** - Exit game

## 🔧 Technical Details

### OpenGL Functions Used

This implementation uses **ONLY** the following allowed OpenGL functions:

- **Matrix & Transformations**: `glPushMatrix()`, `glPopMatrix()`, `glTranslatef()`, `glRotatef()`, `glScalef()`
- **Projection & Camera**: `gluPerspective()`, `gluLookAt()`
- **Basic Drawing**: `glBegin()`, `glEnd()`, `glVertex3f()`, `glColor3f()`
- **Optional**: `glEnable(GL_DEPTH_TEST)`

### Implementation Approach

- **Immediate Mode OpenGL** - Uses `glBegin()`/`glEnd()` for rendering
- **Python Variables for Motion** - All dynamic objects use Python variables updated each frame
- **No Timers or Animation Functions** - Motion controlled by simple variable updates
- **Transformations Only** - All objects created using allowed transformation functions

## 📚 Documentation

- `README_PYTHON.md` - Python-specific documentation
- `README_ASSIGNMENT.md` - Assignment compliance details
- `ASSIGNMENT_COMPLIANCE.md` - Detailed function usage
- `INFINITE_TRACK_GENERATION.md` - Track generation documentation
- `OBSTACLES_IMPLEMENTATION.md` - Obstacles documentation
- `TRAINS_HAZARDS_IMPLEMENTATION.md` - Trains & hazards documentation
- `PROJECT_STRUCTURE.md` - Project file structure

## 🎯 Key Features

### Infinite Track Generation
- Dynamically generates tracks ahead of player
- Removes old tracks behind player
- Maintains fixed segment count for performance

### Static Obstacles
- Fixed position objects (pillars, walls, barriers)
- Created using `glTranslatef()` and `glScalef()`

### Dynamic Obstacles
- Moving objects (sliding blocks, rotating barriers)
- Motion controlled by Python variables
- Uses `glTranslatef()` and `glRotatef()`

### Moving Metro Trains
- Constructed using cuboids
- Travel back and forth along track
- Movement controlled by Python position variables

### Environmental Hazards
- Rotating arms (using `glRotatef()`)
- Moving blocks (using `glTranslatef()`)
- Expanding obstacles (using `glScalef()`)

## ✅ Compliance

- ✅ **100% Python** - No C++, C#, or other languages
- ✅ **PyOpenGL only** - No other graphics libraries
- ✅ **Only allowed OpenGL functions** - Strict compliance
- ✅ **No timers or animation functions** - Python variables only
- ✅ **Transformations only** - All objects use allowed transformations

## 📦 Dependencies

See `requirements.txt` for full list:
- PyOpenGL
- PyOpenGL-accelerate
- glfw

## 🐛 Troubleshooting

### Import Errors
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.7+)

### Window Not Opening
- Check if GLFW is properly installed
- On Linux, may need: `sudo apt-get install libglfw3`

### OpenGL Errors
- Ensure graphics drivers are up to date
- Check OpenGL version support

## 📝 License

This project is part of the Dhaka Metro Runner game development.

## 🎓 Assignment Compliance

This project strictly follows 3D Lab Assignment 3 requirements:
- Python + PyOpenGL only
- Only allowed OpenGL functions
- No timers or animation functions
- Transformations only
- Simple Python logic

See `ASSIGNMENT_COMPLIANCE.md` for detailed compliance documentation.
