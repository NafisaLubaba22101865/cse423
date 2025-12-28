# Dhaka Metro Runner - OpenGL Implementation

A complete OpenGL-based 3D endless runner game featuring procedurally generated Dhaka Metro environment.

## Features

- **Pure OpenGL Rendering**: All graphics rendered using OpenGL 3.3 Core Profile
- **Procedural Environment Generation**: Tracks, platforms, and background elements generated dynamically
- **Modern C++**: Uses C++17 with GLM for mathematics
- **Efficient Memory Management**: Automatic cleanup of old environment segments

## Project Structure

```
.
├── src/
│   ├── main.cpp                 # Main game loop and window management
│   ├── Shader.h/cpp             # Shader loading and management
│   ├── Camera.h/cpp             # Camera system with mouse control
│   ├── TrackGenerator.h/cpp     # Metro track generation and rendering
│   ├── PlatformGenerator.h/cpp  # Platform generation and rendering
│   └── BackgroundGenerator.h/cpp # Pillars and electric lines
├── shaders/
│   ├── vertex.glsl              # Vertex shader
│   └── fragment.glsl            # Fragment shader with lighting
└── CMakeLists.txt               # Build configuration
```

## Dependencies

### Required Libraries

1. **OpenGL 3.3+** - Graphics rendering
2. **GLFW 3.x** - Window and input management
3. **GLEW** - OpenGL extension loading
4. **GLM** - Mathematics library (header-only, fetched automatically)

### Installation

#### Windows

1. Install vcpkg or download pre-built libraries
2. Install GLFW and GLEW:
   ```bash
   vcpkg install glfw3 glew
   ```

#### Linux (Ubuntu/Debian)

```bash
sudo apt-get update
sudo apt-get install libglfw3-dev libglew-dev libgl1-mesa-dev
```

#### macOS

```bash
brew install glfw glew
```

## Building the Project

### Using CMake

```bash
mkdir build
cd build
cmake ..
make
```

### Windows (Visual Studio)

```bash
mkdir build
cd build
cmake .. -G "Visual Studio 16 2019"
cmake --build . --config Release
```

## Running the Game

After building, run the executable:

```bash
./DhakaMetroRunner  # Linux/macOS
# or
DhakaMetroRunner.exe  # Windows
```

## Controls

- **W/A/S/D** - Move camera
- **Mouse** - Look around
- **Left/Right Arrow Keys** - Move player left/right on track
- **ESC** - Exit game

## Environment Components

### Track System
- Procedurally generated metro tracks
- Rails with proper spacing
- Automatic generation ahead of player
- Automatic cleanup behind player

### Platform System
- Metro platforms on alternating sides
- Yellow safety edges
- Configurable spacing and dimensions

### Background Elements
- Pillars on both sides of track
- Electric lines above tracks
- Support structures

## Shader System

The game uses a Phong lighting model with:
- Ambient lighting
- Diffuse lighting
- Specular highlights

Shaders are located in the `shaders/` directory and are automatically loaded.

## Customization

### Adjusting Track Parameters

Edit `TrackGenerator.cpp`:
- `segmentLength` - Length of each track segment
- `trackWidth` - Width of the track
- `railSpacing` - Distance between rails

### Adjusting Platform Parameters

Edit `PlatformGenerator.cpp`:
- `platformLength` - Length of platforms
- `platformWidth` - Width of platforms
- `platformSpacing` - Distance between platforms

### Adjusting Background Parameters

Edit `BackgroundGenerator.cpp`:
- `pillarSpacing` - Distance between pillar pairs
- `pillarHeight` - Height of pillars
- `electricLineHeight` - Height of electric lines

## Performance Optimization

- Only generates environment ahead of player
- Automatically removes segments behind player
- Uses vertex buffer objects (VBOs) for efficient rendering
- Indexed rendering for reduced vertex data

## Future Enhancements

- Texture mapping for more realistic visuals
- Normal mapping for surface details
- Shadow mapping
- Particle effects
- Moving metro trains
- Obstacle system
- Collectible items
- Score system

## Troubleshooting

### Shader Compilation Errors
- Ensure shader files are in the `shaders/` directory
- Check OpenGL version (requires 3.3+)

### Linking Errors
- Verify all dependencies are installed
- Check CMake configuration

### Runtime Errors
- Ensure shader files are accessible from executable directory
- Check OpenGL context creation

## License

This project is part of the Dhaka Metro Runner game development.

