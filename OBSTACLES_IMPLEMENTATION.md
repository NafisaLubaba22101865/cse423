# Static & Dynamic Obstacles - Implementation Documentation

## Overview

This document explains how static and dynamic obstacles are implemented in the Dhaka Metro Runner game, following strict assignment requirements.

## ✅ Compliance with Requirements

### Programming Language
- ✅ **Python only** - All logic implemented in Python
- ✅ **PyOpenGL only** - Uses PyOpenGL for rendering

### OpenGL Functions Used
- ✅ **ONLY allowed functions**:
  - `glPushMatrix()`, `glPopMatrix()` - Matrix management
  - `glTranslatef()` - Positioning
  - `glRotatef()` - Rotation (for dynamic obstacles)
  - `glScalef()` - Scaling (for static obstacles)
  - `glBegin()`, `glEnd()`, `glVertex3f()` - Geometry rendering
  - `glColor3f()` - Color setting

### Implementation Constraints
- ✅ **No animation functions** - Motion controlled by Python variables
- ✅ **No timer functions** - Updates based on delta_time
- ✅ **Simple Python logic** - Variables updated each frame
- ✅ **Transformations only** - Objects created using allowed transformations

## Static Obstacles

### Definition
Static obstacles are objects that remain fixed in position and do not move during gameplay.

### Types Implemented

#### 1. Pillars
- **Type**: Cylinder (rendered using cylinder primitive)
- **Position**: Randomly placed (left, center, or right)
- **Scale**: Tall and thin (0.5 x 3.0 x 0.5)
- **Color**: Gray (0.6, 0.6, 0.6)
- **Creation**: Uses `glTranslatef()` for position, `glScalef()` for size

#### 2. Walls
- **Type**: Scaled cube
- **Position**: Randomly on left or right side
- **Scale**: Long, tall, thin (0.3 x 2.0 x 3.0)
- **Color**: Dark gray (0.4, 0.4, 0.4)
- **Creation**: Uses `glTranslatef()` and `glScalef()` to create wall shape

#### 3. Safety Barriers
- **Type**: Scaled cube
- **Position**: Randomly placed (left, center, or right)
- **Scale**: Wide, low, thin (1.0 x 0.5 x 0.3)
- **Color**: Yellow/orange (1.0, 0.8, 0.0)
- **Creation**: Uses `glTranslatef()` and `glScalef()` for barrier shape

### Implementation Code

```python
def render_static_obstacle(self, obstacle):
    glPushMatrix()
    glColor3f(obstacle['color'][0], obstacle['color'][1], obstacle['color'][2])
    glTranslatef(obstacle['x'], obstacle['scale']['y'] / 2.0, obstacle['z'])
    glScalef(obstacle['scale']['x'], obstacle['scale']['y'], obstacle['scale']['z'])
    # Render primitive (cube or cylinder)
    glPopMatrix()
```

**Key Points:**
- Position set using `glTranslatef()`
- Size/shape adjusted using `glScalef()`
- No movement - position remains constant

## Dynamic Obstacles

### Definition
Dynamic obstacles are objects that change position or orientation over time, controlled by Python variables updated each frame.

### Types Implemented

#### 1. Sliding Blocks
- **Type**: Cube
- **Motion**: Slides back and forth along X-axis
- **Control**: Python variable `sliding_block_positions[id]` updated each frame
- **Movement**: Uses `glTranslatef()` with updated position variable
- **Direction**: Reverses when reaching limits
- **Color**: Red (0.8, 0.2, 0.2)

**Motion Logic:**
```python
# Update position variable (Python variable, no timer)
current_offset += direction * slide_speed * delta_time

# Reverse direction at limits
if current_offset >= slide_range:
    direction = -1
elif current_offset <= -slide_range:
    direction = 1

# Apply transformation with updated position
x_pos = base_x + current_offset
glTranslatef(x_pos, y, z)
```

#### 2. Rotating Barriers
- **Type**: Scaled cube (tall, thin barrier)
- **Motion**: Continuously rotates around axis
- **Control**: Python variable `rotating_barrier_angles[id]` updated each frame
- **Rotation**: Uses `glRotatef()` with updated angle variable
- **Axis**: Randomly selected (X, Y, or Z)
- **Color**: Green (0.2, 0.8, 0.2)

**Rotation Logic:**
```python
# Update angle variable (Python variable, no timer)
current_angle += rotation_speed * delta_time
if current_angle >= 360.0:
    current_angle -= 360.0

# Apply transformation with updated angle
glTranslatef(x, y, z)
glRotatef(current_angle, axis_x, axis_y, axis_z)
```

### Implementation Code

```python
def render_dynamic_obstacle(self, obstacle, delta_time):
    glPushMatrix()
    glColor3f(obstacle['color'][0], obstacle['color'][1], obstacle['color'][2])
    
    if obstacle['type'] == 'sliding_block':
        # Update position variable
        current_offset = self.sliding_block_positions[obstacle_id]
        current_offset += direction * slide_speed * delta_time
        # ... handle direction reversal ...
        self.sliding_block_positions[obstacle_id] = current_offset
        
        # Apply transformation
        x_pos = base_x + current_offset
        glTranslatef(x_pos, y, z)
        
    elif obstacle['type'] == 'rotating_barrier':
        # Update angle variable
        current_angle = self.rotating_barrier_angles[obstacle_id]
        current_angle += rotation_speed * delta_time
        self.rotating_barrier_angles[obstacle_id] = current_angle
        
        # Apply transformation
        glTranslatef(x, y, z)
        glRotatef(current_angle, axis_x, axis_y, axis_z)
    
    glPopMatrix()
```

**Key Points:**
- Motion controlled by Python variables (not timers)
- Variables updated each frame using `delta_time`
- Transformations applied with updated values
- Smooth movement achieved through frame-by-frame updates

## Obstacle Generation

### Initial Generation
```python
def generate_initial_obstacles(self):
    for i in range(5):
        self.generate_obstacle_group(i * self.obstacle_spacing)
```

### Dynamic Generation
```python
def update(self, player_x, player_y, player_z):
    if player_z > self.last_obstacle_position - self.obstacle_spacing * 2:
        self.generate_obstacle_group(self.last_obstacle_position + self.obstacle_spacing)
        self.remove_old_obstacles(player_z)
```

**Key Points:**
- Uses loops (not hardcoded)
- Generates ahead of player
- Removes behind player
- Maintains infinite obstacle stream

## Motion Variables

### Sliding Blocks
- **Variable**: `sliding_block_positions[obstacle_id]`
- **Type**: Float (offset from base position)
- **Update**: `offset += direction * speed * delta_time`
- **Range**: `-slide_range` to `+slide_range`
- **Direction**: Reverses at limits

### Rotating Barriers
- **Variable**: `rotating_barrier_angles[obstacle_id]`
- **Type**: Float (angle in degrees)
- **Update**: `angle += rotation_speed * delta_time`
- **Range**: 0.0 to 360.0 (wraps around)
- **Axis**: X, Y, or Z (randomly selected)

## Transformation Order

### Static Obstacles
1. `glPushMatrix()` - Save state
2. `glColor3f()` - Set color
3. `glTranslatef()` - Position
4. `glScalef()` - Scale to shape
5. Render primitive
6. `glPopMatrix()` - Restore state

### Dynamic Obstacles (Sliding)
1. `glPushMatrix()` - Save state
2. `glColor3f()` - Set color
3. Update position variable (Python)
4. `glTranslatef()` - Position with updated variable
5. `glScalef()` - Scale
6. Render primitive
7. `glPopMatrix()` - Restore state

### Dynamic Obstacles (Rotating)
1. `glPushMatrix()` - Save state
2. `glColor3f()` - Set color
3. `glTranslatef()` - Position
4. Update angle variable (Python)
5. `glRotatef()` - Rotate with updated angle
6. `glScalef()` - Scale
7. Render primitive
8. `glPopMatrix()` - Restore state

## Examples

### Example 1: Static Wall
```python
# Create wall
obstacle = {
    'type': 'wall',
    'x': 1.5,  # Right side
    'z': 20.0,
    'scale': {'x': 0.3, 'y': 2.0, 'z': 3.0},
    'color': (0.4, 0.4, 0.4)
}

# Render
glPushMatrix()
glColor3f(0.4, 0.4, 0.4)
glTranslatef(1.5, 1.0, 20.0)  # y = scale['y'] / 2.0
glScalef(0.3, 2.0, 3.0)
render_cube(1.0, 1.0, 1.0)
glPopMatrix()
```

### Example 2: Sliding Block
```python
# Create sliding block
obstacle = {
    'type': 'sliding_block',
    'base_x': 0.0,
    'z': 30.0,
    'direction': 1
}

# Update (each frame)
offset = sliding_block_positions[id]
offset += direction * 2.0 * delta_time  # slide_speed = 2.0
if offset >= 4.0:  # slide_range = 4.0
    offset = 4.0
    direction = -1
sliding_block_positions[id] = offset

# Render
glPushMatrix()
glColor3f(0.8, 0.2, 0.2)
x_pos = 0.0 + offset  # base_x + offset
glTranslatef(x_pos, 0.75, 30.0)
glScalef(0.8, 1.5, 0.8)
render_cube(1.0, 1.0, 1.0)
glPopMatrix()
```

### Example 3: Rotating Barrier
```python
# Create rotating barrier
obstacle = {
    'type': 'rotating_barrier',
    'x': 0.0,
    'z': 40.0,
    'axis': 'y'
}

# Update (each frame)
angle = rotating_barrier_angles[id]
angle += 45.0 * delta_time  # rotation_speed = 45.0
if angle >= 360.0:
    angle -= 360.0
rotating_barrier_angles[id] = angle

# Render
glPushMatrix()
glColor3f(0.2, 0.8, 0.2)
glTranslatef(0.0, 1.25, 40.0)
glRotatef(angle, 0.0, 1.0, 0.0)  # Rotate around Y-axis
glScalef(0.2, 2.5, 0.2)
render_cube(1.0, 1.0, 1.0)
glPopMatrix()
```

## Performance Considerations

### Memory Management
- Obstacles removed when behind player
- Motion variables cleaned up when obstacles removed
- Fixed maximum obstacles at any time

### Update Efficiency
- Only active obstacles updated
- Simple variable updates (no complex calculations)
- Delta time used for frame-independent motion

## Summary

### Static Obstacles
- ✅ Fixed position using `glTranslatef()`
- ✅ Shape created using `glScalef()`
- ✅ No movement during gameplay
- ✅ Examples: pillars, walls, barriers

### Dynamic Obstacles
- ✅ Motion controlled by Python variables
- ✅ Variables updated each frame using `delta_time`
- ✅ Transformations applied with updated values
- ✅ No timers or animation functions used
- ✅ Examples: sliding blocks, rotating barriers

### Compliance
- ✅ Uses ONLY allowed OpenGL functions
- ✅ No forbidden functions (timers, animation)
- ✅ Simple Python logic
- ✅ Transformations only
- ✅ Clean, readable code

