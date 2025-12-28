# Assignment 3 Compliance Documentation

## Strict Function Usage

This implementation uses **ONLY** the allowed OpenGL functions as specified in the assignment requirements.

### ✅ Allowed Functions Used

#### Matrix & Transformations
- ✅ `glPushMatrix()` - Used in all generator classes for object positioning
- ✅ `glPopMatrix()` - Used in all generator classes for matrix cleanup
- ✅ `glTranslatef(tx, ty, tz)` - Used extensively for positioning objects
- ✅ `glRotatef(angle, x, y, z)` - Used for rotating electric wire cylinders
- ✅ `glScalef(sx, sy, sz)` - Available but not currently used (can be added if needed)

#### Projection & Camera
- ✅ `gluPerspective(fov, aspect, near, far)` - Used in `setup_projection()`
- ✅ `gluLookAt(eyeX, eyeY, eyeZ, centerX, centerY, centerZ, upX, upY, upZ)` - Used in `setup_camera()`

#### Basic Drawing (from template)
- ✅ `glBegin()` - Used for all primitive rendering (GL_QUADS, GL_QUAD_STRIP, GL_TRIANGLE_FAN)
- ✅ `glEnd()` - Used to close all glBegin() calls
- ✅ `glVertex3f()` - Used for all vertex definitions
- ✅ `glColor3f()` - Used for all color definitions

#### Optional (Visualization Only)
- ✅ `glEnable(GL_DEPTH_TEST)` - Used for proper 3D depth rendering

### ⚠️ Required Setup Functions (Not Explicitly Listed)

The following functions are **required** for basic OpenGL operation but are **not explicitly listed** in the allowed functions:

1. **`glMatrixMode()`** - Required to switch between projection and modelview matrices
   - Used in `setup_projection()` to set projection matrix mode
   - Used to switch back to modelview matrix mode
   - **Limitation**: Without this, `gluPerspective()` cannot function properly

2. **`glLoadIdentity()`** - Required to reset the current matrix
   - Used before `gluPerspective()` and `gluLookAt()`
   - **Limitation**: Without this, matrix transformations accumulate incorrectly

3. **`glClear()`** - Required to clear the screen buffer each frame
   - Used in main render loop to clear color and depth buffers
   - **Limitation**: Without this, previous frames remain visible (no animation possible)

4. **`glClearColor()`** - Required to set the background color
   - Used once during initialization
   - **Limitation**: Without this, background color is undefined

5. **`glViewport()`** - Required for window resizing
   - Used in framebuffer size callback
   - **Limitation**: Without this, window resizing causes rendering issues

**Note**: These functions are standard OpenGL setup functions that are necessary for any OpenGL program to function. They are not rendering functions but rather state management functions required by the OpenGL pipeline.

### 🚫 Functions NOT Used (Strictly Avoided)

- ❌ `glutTimerFunc` - Not used
- ❌ Shaders, VBOs, VAOs - Not used (using immediate mode only)
- ❌ Modern OpenGL functions - Not used
- ❌ Any external graphics or physics library - Not used

## Implementation Rules Compliance

### ✅ All objects created using only transformations
- All objects (tracks, platforms, pillars, electric lines) are created using:
  - `glPushMatrix()` / `glPopMatrix()` for matrix stack management
  - `glTranslatef()` for positioning
  - `glRotatef()` for rotation (electric wires)
  - `glBegin()` / `glEnd()` / `glVertex3f()` for geometry definition

### ✅ Grid generated dynamically using loops
- Track segments generated in loops: `for i in range(self.initial_track_segments)`
- Platforms generated in loops: `for i in range(3)`
- Pillars generated in loops: `for i in range(5)`
- Electric lines generated in loops: `for i in range(3)`
- All rendering uses loops: `for segment in self.track_segments`

### ✅ Simple flags and variables only
- Uses simple Python variables (floats, ints, lists, dictionaries)
- No complex data structures beyond basic Python types
- Flags like `generate_electric_lines` are simple booleans

## Code Structure

All code follows the template pattern:
1. **Initialization** - Setup OpenGL state
2. **Generation** - Create objects using loops and transformations
3. **Rendering** - Draw objects using only allowed functions
4. **Update** - Manage object lifecycle (generate/remove)

## Limitations Documented

If any feature cannot be implemented using only the allowed functions, it is clearly documented in the code comments with the reason why the limitation exists.

