# Player Movement System - Implementation Guide

## Overview

The player movement system for Dhaka Metro Runner has been enhanced with comprehensive lane switching, jumping, sliding, and animation capabilities.

## Features Implemented

### 1. Lane Switching
- **Three Lanes**: Left (-6.0), Middle (0.0), Right (6.0)
- **Smooth Transitions**: Player moves smoothly between lanes using interpolation
- **Input**: Left/Right Arrow Keys
- **Constraints**: 
  - Cannot switch lanes while sliding
  - Can switch lanes while jumping
  - Cannot move beyond the leftmost or rightmost lanes

### 2. Jumping Mechanics
- **Input**: Space Key
- **Physics**: 
  - Gravity: -25.0 units/sec²
  - Jump Force: 8.0 units/sec (initial velocity)
  - Ground level: Y = 1.0
- **Constraints**:
  - Can only jump when grounded
  - Cannot jump while sliding
  - Can switch lanes while in the air

### 3. Sliding Mechanics
- **Input**: S Key or Down Arrow Key
- **Duration**: 0.6 seconds
- **Visual Effect**: Player lowers and leans forward
- **Constraints**:
  - Can only slide when grounded
  - Cannot slide while jumping
  - Cannot switch lanes while sliding

### 4. Animation States

The player has four animation states:

#### Running (Default)
- Subtle vertical bob animation
- Normal body proportions
- Happy expression

#### Jumping
- Body slightly stretched vertically
- Rotation animation during jump
- Wider smile

#### Sliding
- Body flattened and lowered
- Forward lean (25° rotation)
- Squinted eyes
- Hoverboard remains visible

#### Collision
- Shake/rotation animation
- Red eyes and mouth
- Returns to running after 0.5 seconds

## Code Structure

### Player Class (`player.py`)

#### Key Methods

1. **`handle_input(left_key, right_key, jump_key, slide_key)`**
   - Processes keyboard input
   - Updates lane switching, jumping, and sliding states

2. **`update(delta_time)`**
   - Updates player physics (jumping, gravity)
   - Updates lane transitions
   - Updates sliding duration
   - Updates animation parameters

3. **`render(lighting_system, delta_time)`**
   - Renders player with current animation state
   - Applies transformations based on state (rotation, scaling, positioning)

4. **`get_bounds()`**
   - Returns collision bounds
   - Adjusted for sliding (shorter height when sliding)

5. **`trigger_collision()`**
   - Activates collision animation
   - Called when player hits an obstacle

### Integration with Main Loop (`main.py`)

#### Input Processing
```python
# In process_input()
left_key = glfw.get_key(window, glfw.KEY_LEFT) == glfw.PRESS
right_key = glfw.get_key(window, glfw.KEY_RIGHT) == glfw.PRESS
jump_key = glfw.get_key(window, glfw.KEY_SPACE) == glfw.PRESS
slide_key = glfw.get_key(window, glfw.KEY_S) == glfw.PRESS or glfw.get_key(window, glfw.KEY_DOWN) == glfw.PRESS
player.handle_input(left_key, right_key, jump_key, slide_key)
```

#### Update Loop
```python
# In main loop
player.update(delta_time)  # Update physics and animations
player.update_position(0, 0, player_z)  # Update Z position (forward movement)
player_x = player.x  # Get current X position
player_y = player.y  # Get current Y position
```

#### Collision Detection
```python
player.trigger_collision()  # Called when collision detected
```

## Controls

| Action | Key(s) |
|--------|--------|
| Move Left Lane | Left Arrow |
| Move Right Lane | Right Arrow |
| Jump | Space |
| Slide | S or Down Arrow |

## Technical Details

### Lane Switching Algorithm
1. Player presses left/right key
2. `current_lane` is updated (if within bounds)
3. `target_lane_x` is set to lane position
4. `update()` method smoothly interpolates `player.x` toward `target_lane_x`
5. Transition speed: 15.0 units/second

### Jumping Physics
1. When jump key is pressed and player is grounded:
   - `jump_velocity = jump_force` (8.0)
   - `is_jumping = True`
   - `is_grounded = False`
2. Each frame:
   - `jump_velocity += gravity * delta_time`
   - `player.y += jump_velocity * delta_time`
3. When `player.y <= ground_y`:
   - Player lands
   - `is_jumping = False`
   - `is_grounded = True`

### Sliding System
1. When slide key is pressed and player is grounded:
   - `is_sliding = True`
   - `slide_duration = 0.0`
   - Animation state changes to `ANIMATION_SLIDING`
2. Each frame while sliding:
   - `slide_duration += delta_time`
   - Player height is reduced
3. When `slide_duration >= max_slide_duration`:
   - `is_sliding = False`
   - Returns to running animation

## Animation Parameters

- **Running Bob**: `sin(animation_timer * 10.0) * 0.03`
- **Jump Rotation**: `sin(animation_timer * 15.0) * 10.0`
- **Slide Rotation**: 25.0° forward lean
- **Collision Shake**: `sin(animation_timer * 30.0) * 15.0`

## Integration Notes

- The player's X and Y positions are now managed internally by the Player class
- Only the Z position (forward movement) is controlled by the main loop
- Camera follows `player.x`, `player.y`, `player.z`
- Collision bounds are automatically adjusted for sliding state

## Future Enhancements

Potential improvements that could be added:
- Jump height variations (long press for higher jump)
- Double jump ability
- Slide speed boost
- Animation transitions with easing functions
- Sound effects for actions
- Particle effects for jumping/sliding

