# Build Instructions for Dhaka Metro Runner (OpenGL)

## Quick Start

### Option 1: Using GLAD (Recommended)

1. **Generate GLAD files:**
   - Visit https://glad.dav1d.de/
   - Select:
     - Language: C/C++
     - Specification: OpenGL
     - API: gl=3.3
     - Profile: Core
   - Click "Generate" and download the ZIP
   - Extract `glad/glad.h` and `glad/glad.c` to `src/glad/`

2. **Update CMakeLists.txt:**
   - Remove the GLAD FetchContent section
   - Add: `add_subdirectory(src/glad)` or include the glad files directly

### Option 2: Using GLEW (Alternative)

If you prefer GLEW over GLAD:

1. **Install GLEW:**
   ```bash
   # Linux
   sudo apt-get install libglew-dev
   
   # macOS
   brew install glew
   ```

2. **Update includes in main.cpp:**
   - Change `#include <glad/glad.h>` to `#include <GL/glew.h>`
   - Change GLAD initialization to GLEW initialization

## Building

### Linux/macOS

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

### Windows (MinGW)

```bash
mkdir build
cd build
cmake .. -G "MinGW Makefiles"
cmake --build .
```

## Running

After building, ensure shaders are in the executable directory:

```bash
# Copy shaders to build directory
cp -r shaders build/  # Linux/macOS
xcopy shaders build\shaders\ /E /I  # Windows
```

Then run:
```bash
./build/DhakaMetroRunner  # Linux/macOS
build\Release\DhakaMetroRunner.exe  # Windows
```

## Troubleshooting

### GLAD/GLEW Issues
- Ensure OpenGL loader is properly initialized before any OpenGL calls
- Check that the loader matches your OpenGL version (3.3+)

### Shader Loading Errors
- Ensure shader files are in the `shaders/` directory relative to executable
- Check file paths in Shader.cpp

### CMake Errors
- Update CMake to version 3.10 or later
- Ensure all dependencies are installed

