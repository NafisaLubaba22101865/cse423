# Quick Start Guide - Running Dhaka Metro Runner

## Prerequisites Installation (Windows)

### Option 1: Using vcpkg (Easiest)

1. **Install vcpkg:**
   ```powershell
   git clone https://github.com/microsoft/vcpkg.git
   cd vcpkg
   .\bootstrap-vcpkg.bat
   ```

2. **Install dependencies:**
   ```powershell
   .\vcpkg install glfw3:x64-windows glew:x64-windows glm:x64-windows
   ```

3. **Integrate vcpkg with Visual Studio:**
   ```powershell
   .\vcpkg integrate install
   ```

### Option 2: Using Chocolatey

```powershell
# Run PowerShell as Administrator
choco install cmake mingw glfw glew
```

### Option 3: Manual Installation

1. **CMake:** Download from https://cmake.org/download/ and add to PATH
2. **MinGW-w64:** Download from https://www.mingw-w64.org/downloads/ and add to PATH
3. **GLFW:** Download from https://www.glfw.org/download.html
4. **GLEW:** Download from http://glew.sourceforge.net/

## Building the Project

### Method 1: Using the Setup Script

```powershell
.\setup_and_build.ps1
```

### Method 2: Manual Build

```powershell
# Create build directory
mkdir build
cd build

# Configure with CMake
cmake ..

# Build
cmake --build . --config Release

# Copy shaders
Copy-Item -Recurse ..\shaders .\shaders

# Run
.\Release\DhakaMetroRunner.exe
```

### Method 3: Using Visual Studio

1. Open Visual Studio
2. File → Open → CMake → Select `CMakeLists.txt`
3. Build → Build All
4. Set `DhakaMetroRunner` as startup project
5. Run (F5)

## Running the Game

After building:

1. **Copy shaders to build directory:**
   ```powershell
   Copy-Item -Recurse shaders build\shaders
   ```

2. **Run the executable:**
   ```powershell
   .\build\Release\DhakaMetroRunner.exe
   ```

## Controls

- **W/A/S/D** - Move camera
- **Mouse** - Look around
- **Left/Right Arrow Keys** - Move player left/right on track
- **ESC** - Exit game

## Troubleshooting

### "CMake not found"
- Install CMake and add it to your PATH
- Or use Visual Studio which includes CMake support

### "GLFW/GLEW not found"
- Install via vcpkg (recommended)
- Or manually set paths in CMakeLists.txt

### "Shader files not found"
- Copy the `shaders` folder to the same directory as the executable
- Or modify Shader.cpp to use absolute paths

### Build Errors
- Ensure you have a C++ compiler (g++ or MSVC)
- Check that all dependencies are properly installed
- Verify CMake can find all libraries

## Alternative: Use Pre-built Libraries

If building is too complex, consider:
- Using a package manager like vcpkg
- Using Visual Studio with vcpkg integration
- Using WSL2 (Windows Subsystem for Linux) for easier setup

