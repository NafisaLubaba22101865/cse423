# Moving Metro Trains & Environmental Hazards - Implementation Documentation

## Overview

This document explains how moving metro trains and environmental hazards are implemented in the Dhaka Metro Runner game, following strict assignment requirements.

## ✅ Compliance with Requirements

### Programming Language
- ✅ **Python only** - All logic implemented in Python
- ✅ **PyOpenGL only** - Uses PyOpenGL for rendering

### OpenGL Functions Used
- ✅ **ONLY allowed functions**:
  - `glPushMatrix()`, `glPopMatrix()` - Matrix management
  - `glTranslatef()` - Positioning
  - `glRotatef()` - Rotation (for rotating hazards)
  - `glScalef()` - Scaling (for expanding obstacles)
  - `glBegin()`, `glEnd()`, `glVertex3f()` - Geometry rendering
  - `glColor3f()` - Color setting

### Implementation Constraints
- ✅ **No animation functions** - Motion controlled by Python variables
- ✅ **No timer functions** - Updates based on delta_time
- ✅ **Simple Python logic** - Variables updated each frame
- ✅ **Transformations only** - Objects created using allowed transformations

## Moving Metro Trains

### Definition
Major dynamic elements that continuously travel back and forth along the track.

### Implementation Details

#### Train Construction
- **Body**: Main cuboid representing train body
- **Compartments**: Multiple cuboids for train cars
- **Windows**: Dark cuboids on sides
- **Details**: Front and back sections

#### Movement Logic
```python
# Update position variable (Python variable, no timer)
current_z = train_positions[train_id]
current_z += direction * train_speed * delta_time

# Reverse direction at boundaries
if current_z >= track_end:
    direction = -1  # Go backward
elif current_z <= track_start:
    direction = 1  # Go forward

# Store updated values
train_positions[train_id] = current_z
train_directions[train_id] = direction
```

#### Rendering
```python
glPushMatrix()
glTranslatef(0.0, train_height / 2.0, current_z)  # Position train
# Render train body
# Render compartments
# Render windows
# Render details
glPopMatrix()
```

**Key Points:**
- Constructed using cuboids (cubes)
- Movement controlled by Python variable
- Reverses direction at boundaries
- Uses `glTranslatef()` for positioning
- NO animation or timer functions

### Train Features

1. **Multiple Compartments**
   - 3 compartments per train
   - Each rendered as separate cuboid
   - Windows on sides

2. **Direction Reversal**
   - Moves forward until boundary
   - Reverses direction automatically
   - Continuous back-and-forth motion

3. **Track Boundaries**
   - `track_start`: Minimum Z position
   - `track_end`: Maximum Z position
   - Boundaries extend as player moves

## Environmental Hazards

### Types Implemented

#### 1. Rotating Arms
- **Motion**: Continuous spinning around axis
- **Control**: Python variable `rotating_arm_angles[id]`
- **Update**: `angle += rotation_speed * delta_time`
- **Transformation**: `glRotatef(angle, axis_x, axis_y, axis_z)`
- **Axis**: Randomly selected (X, Y, or Z)
- **Color**: Red

**Implementation:**
```python
# Update angle variable (Python variable, no timer)
current_angle = rotating_arm_angles[hazard_id]
current_angle += rotation_speed * delta_time
if current_angle >= 360.0:
    current_angle -= 360.0

# Apply rotation
glTranslatef(x, y, z)
glRotatef(current_angle, axis_x, axis_y, axis_z)
render_arm()
```

#### 2. Moving Blocks
- **Motion**: Linear movement back and forth
- **Control**: Python variable `moving_block_positions[id]`
- **Update**: `position += direction * move_speed * delta_time`
- **Transformation**: `glTranslatef(base_x + position, y, z)`
- **Direction**: Reverses at limits
- **Color**: Orange

**Implementation:**
```python
# Update position variable (Python variable, no timer)
current_offset = moving_block_positions[hazard_id]
current_offset += direction * move_speed * delta_time

# Reverse direction at limits
if current_offset >= move_range:
    direction = -1
elif current_offset <= -move_range:
    direction = 1

# Apply transformation
x_pos = base_x + current_offset
glTranslatef(x_pos, y, z)
render_block()
```

#### 3. Expanding/Shrinking Obstacles
- **Motion**: Pulsating effect (expand and shrink)
- **Control**: Python variable `expanding_obstacle_scales[id]`
- **Update**: `scale += direction * expand_speed * delta_time`
- **Transformation**: `glScalef(scale, scale, scale)`
- **Direction**: Reverses at min/max scale
- **Color**: Magenta

**Implementation:**
```python
# Update scale variable (Python variable, no timer)
current_scale = expanding_obstacle_scales[hazard_id]
current_scale += direction * expand_speed * delta_time

# Reverse direction at limits
if current_scale >= max_scale:
    direction = -1  # Start shrinking
elif current_scale <= min_scale:
    direction = 1  # Start expanding

# Apply transformation
glTranslatef(x, y, z)
glScalef(current_scale, current_scale, current_scale)
render_obstacle()
```

## Motion Variables

### Train Motion
- **Variable**: `train_positions[train_id]` (Z position)
- **Variable**: `train_directions[train_id]` (1 or -1)
- **Update**: `position += direction * speed * delta_time`
- **Boundaries**: Reverses at `track_start` and `track_end`

### Rotating Arm Motion
- **Variable**: `rotating_arm_angles[hazard_id]` (degrees)
- **Update**: `angle += rotation_speed * delta_time`
- **Range**: 0.0 to 360.0 (wraps around)
- **Axis**: X, Y, or Z (randomly selected)

### Moving Block Motion
- **Variable**: `moving_block_positions[hazard_id]` (offset)
- **Update**: `offset += direction * speed * delta_time`
- **Range**: `-move_range` to `+move_range`
- **Direction**: Reverses at limits

### Expanding Obstacle Motion
- **Variable**: `expanding_obstacle_scales[hazard_id]` (scale factor)
- **Variable**: `expanding_directions[hazard_id]` (1 or -1)
- **Update**: `scale += direction * expand_speed * delta_time`
- **Range**: `min_scale` to `max_scale`
- **Direction**: Reverses at limits (pulsating effect)

## Transformation Order

### Moving Train
1. `glPushMatrix()` - Save state
2. Update position variable (Python)
3. `glTranslatef()` - Position with updated variable
4. Render train body
5. Render compartments (with relative translations)
6. Render windows
7. Render details
8. `glPopMatrix()` - Restore state

### Rotating Arm
1. `glPushMatrix()` - Save state
2. `glColor3f()` - Set color
3. `glTranslatef()` - Position
4. Update angle variable (Python)
5. `glRotatef()` - Rotate with updated angle
6. Render arm
7. `glPopMatrix()` - Restore state

### Moving Block
1. `glPushMatrix()` - Save state
2. `glColor3f()` - Set color
3. Update position variable (Python)
4. `glTranslatef()` - Position with updated variable
5. Render block
6. `glPopMatrix()` - Restore state

### Expanding Obstacle
1. `glPushMatrix()` - Save state
2. `glColor3f()` - Set color
3. `glTranslatef()` - Position
4. Update scale variable (Python)
5. `glScalef()` - Scale with updated factor
6. Render obstacle
7. `glPopMatrix()` - Restore state

## Examples

### Example 1: Moving Train
```python
# Update train position
current_z = train_positions[train_id]
current_z += direction * 15.0 * delta_time  # train_speed = 15.0

# Reverse at boundaries
if current_z >= track_end:
    direction = -1
elif current_z <= track_start:
    direction = 1

# Render
glPushMatrix()
glTranslatef(0.0, 1.5, current_z)  # train_height / 2.0 = 1.5
render_train_body()
render_compartments()
glPopMatrix()
```

### Example 2: Rotating Arm
```python
# Update rotation angle
angle = rotating_arm_angles[hazard_id]
angle += 60.0 * delta_time  # rotation_speed = 60.0
if angle >= 360.0:
    angle -= 360.0

# Render
glPushMatrix()
glTranslatef(x, 1.5, z)
glRotatef(angle, 0.0, 1.0, 0.0)  # Rotate around Y-axis
render_arm()
glPopMatrix()
```

### Example 3: Expanding Obstacle
```python
# Update scale
scale = expanding_obstacle_scales[hazard_id]
scale += direction * 0.5 * delta_time  # expand_speed = 0.5

# Reverse direction
if scale >= 1.5:  # max_scale
    direction = -1
elif scale <= 0.5:  # min_scale
    direction = 1

# Render
glPushMatrix()
glTranslatef(x, scale / 2.0, z)
glScalef(scale, scale, scale)  # Pulsating effect
render_obstacle()
glPopMatrix()
```

## Performance Considerations

### Memory Management
- Trains and hazards removed when behind player
- Motion variables cleaned up when objects removed
- Fixed maximum objects at any time

### Update Efficiency
- Only active objects updated
- Simple variable updates (no complex calculations)
- Delta time used for frame-independent motion

## Summary

### Moving Metro Trains
- ✅ Constructed using cuboids
- ✅ Movement controlled by Python variable
- ✅ Reverses direction at boundaries
- ✅ Uses `glTranslatef()` for positioning
- ✅ NO timers or animation functions

### Environmental Hazards
- ✅ Rotating arms use `glRotatef()` with angle variable
- ✅ Moving blocks use `glTranslatef()` with position variable
- ✅ Expanding obstacles use `glScalef()` with scale variable
- ✅ All controlled by Python variables updated each frame
- ✅ NO timers or animation functions

### Compliance
- ✅ Uses ONLY allowed OpenGL functions
- ✅ No forbidden functions (timers, animation)
- ✅ Simple Python logic
- ✅ Transformations only
- ✅ Clean, readable code

