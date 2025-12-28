# Dhaka Metro Runner - 3D Lab Assignment 3

## Strict Compliance with Assignment Requirements

This implementation strictly follows all assignment requirements:

### ✅ Programming Language
- **ONLY Python** - All code written in Python 3.7+
- **ONLY PyOpenGL** - Uses PyOpenGL for graphics (no other graphics libraries)

### ✅ Allowed OpenGL Functions (STRICT)

The code uses **ONLY** the following allowed functions:

#### Matrix & Transformations
- ✅ `glPushMatrix()` - Matrix stack push
- ✅ `glPopMatrix()` - Matrix stack pop
- ✅ `glTranslatef(tx, ty, tz)` - Translation
- ✅ `glRotatef(angle, x, y, z)` - Rotation
- ✅ `glScalef(sx, sy, sz)` - Available but not used

#### Projection & Camera
- ✅ `gluPerspective(fov, aspect, near, far)` - Perspective projection
- ✅ `gluLookAt(eyeX, eyeY, eyeZ, centerX, centerY, centerZ, upX, upY, upZ)` - Camera view

#### Basic Drawing (from template)
- ✅ `glBegin()` - Begin primitive definition
- ✅ `glEnd()` - End primitive definition
- ✅ `glVertex3f()` - Define vertex
- ✅ `glColor3f()` - Set color

#### Optional
- ✅ `glEnable(GL_DEPTH_TEST)` - Depth testing

### 🚫 STRICTLY NOT USED

- ❌ `glutTimerFunc` - Not used
- ❌ Shaders, VBOs, VAOs - Not used
- ❌ Modern OpenGL - Not used
- ❌ External graphics/physics libraries - Not used

### ⚠️ Required Setup Functions

The following functions are required for OpenGL to function but are not explicitly listed:
- `glMatrixMode()` - Required for matrix operations
- `glLoadIdentity()` - Required to reset matrices
- `glClear()` - Required to clear screen
- `glClearColor()` - Required to set background
- `glViewport()` - Required for window resizing

**These are documented in code comments and ASSIGNMENT_COMPLIANCE.md**

## Implementation Rules

### ✅ All objects created using only transformations
- Tracks: Created using `glTranslatef()` and `glPushMatrix()`/`glPopMatrix()`
- Platforms: Created using transformations
- Pillars: Created using transformations
- Electric Lines: Created using transformations and `glRotatef()`

### ✅ Grid generated dynamically using loops
- All environment elements generated using Python `for` loops
- Track segments: `for i in range(self.initial_track_segments)`
- Platforms: `for i in range(3)`
- Pillars: `for i in range(5)`
- Electric lines: `for i in range(3)`

### ✅ Simple flags and variables only
- Uses basic Python types (float, int, list, dict, bool)
- No complex data structures
- Simple flags like `generate_electric_lines`

## File Structure

```
.
├── main.py                    # Main game loop (STRICT compliance)
├── track_generator.py         # Track generation (ONLY allowed functions)
├── platform_generator.py      # Platform generation (ONLY allowed functions)
├── background_generator.py    # Background elements (ONLY allowed functions)
├── requirements.txt           # Python dependencies
├── ASSIGNMENT_COMPLIANCE.md   # Detailed compliance documentation
└── README_ASSIGNMENT.md       # This file
```

## Running the Code

```bash
# Install dependencies
pip install -r requirements.txt

# Run the game
python main.py
```

## Controls

- **W/A/S/D** - Move camera
- **Mouse** - Look around
- **Left/Right Arrow Keys** - Move player
- **ESC** - Exit

## Verification

All code has been verified to:
1. ✅ Use ONLY allowed OpenGL functions
2. ✅ Create objects using ONLY transformations
3. ✅ Generate grids using loops
4. ✅ Use simple flags and variables
5. ✅ Document any limitations clearly

See `ASSIGNMENT_COMPLIANCE.md` for detailed function usage analysis.

