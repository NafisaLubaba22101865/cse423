# Dhaka Metro Runner - Python/PyOpenGL Implementation

A 3D endless runner game featuring procedurally generated Dhaka Metro environment, implemented in Python using PyOpenGL.

## Features

- **Pure Python Implementation**: All code written in Python
- **PyOpenGL Graphics**: Uses PyOpenGL for 3D rendering
- **Legacy OpenGL Functions**: Uses only allowed OpenGL immediate mode functions
- **Procedural Environment Generation**: Tracks, platforms, and background elements generated dynamically
- **Efficient Memory Management**: Automatic cleanup of old environment segments

## Project Structure

```
.
├── main.py                    # Main game loop and window management
├── track_generator.py         # Metro track generation and rendering
├── platform_generator.py      # Platform generation and rendering
├── background_generator.py     # Pillars and electric lines
├── requirements.txt            # Python dependencies
└── README_PYTHON.md           # This file
```

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Install Dependencies

```bash
pip install -r requirements.txt
```

Or install individually:

```bash
pip install PyOpenGL PyOpenGL-accelerate glfw
```

## Running the Game

Simply run:

```bash
python main.py
```

## Controls

- **W/A/S/D** - Move camera
- **Mouse** - Look around (camera rotation)
- **Left/Right Arrow Keys** - Move player left/right on track
- **ESC** - Exit game

## Environment Components

### Track System
- Procedurally generated metro tracks with rails
- Automatic generation ahead of player
- Automatic cleanup behind player
- Configurable dimensions and spacing

### Platform System
- Metro platforms on alternating sides
- Yellow safety edges
- Configurable spacing and dimensions

### Background Elements
- Pillars on both sides of track
- Electric lines above tracks
- Support structures

## OpenGL Functions Used

This implementation uses ONLY the allowed OpenGL functions:

### Matrix & Transformations
- `glPushMatrix()` / `glPopMatrix()`
- `glTranslatef(tx, ty, tz)`
- `glRotatef(angle, x, y, z)`
- `glScalef(sx, sy, sz)` (not used but available)

### Projection & Camera
- `gluPerspective(fov, aspect, near, far)`
- `gluLookAt(eyeX, eyeY, eyeZ, centerX, centerY, centerZ, upX, upY, upZ)`

### Basic Rendering
- `glBegin()` / `glEnd()`
- `glVertex3f()`
- `glColor3f()`

### Depth
- `glEnable(GL_DEPTH_TEST)`

## Customization

### Adjusting Track Parameters

Edit `track_generator.py`:
- `segment_length` - Length of each track segment
- `track_width` - Width of the track
- `rail_spacing` - Distance between rails

### Adjusting Platform Parameters

Edit `platform_generator.py`:
- `platform_length` - Length of platforms
- `platform_width` - Width of platforms
- `platform_spacing` - Distance between platforms

### Adjusting Background Parameters

Edit `background_generator.py`:
- `pillar_spacing` - Distance between pillar pairs
- `pillar_height` - Height of pillars
- `electric_line_height` - Height of electric lines

## Performance Optimization

- Only generates environment ahead of player
- Automatically removes segments behind player
- Uses immediate mode rendering (legacy OpenGL)

## Troubleshooting

### Import Errors
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.7+)

### Window Not Opening
- Check if GLFW is properly installed
- On Linux, may need: `sudo apt-get install libglfw3`

### OpenGL Errors
- Ensure graphics drivers are up to date
- Check OpenGL version support

## License

This project is part of the Dhaka Metro Runner game development.

