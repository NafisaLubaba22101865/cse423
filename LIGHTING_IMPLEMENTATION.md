# Lighting System Implementation - Using ONLY glColor3f()

## Overview

The lighting system simulates lighting effects using **ONLY** `glColor3f()` color changes. No other OpenGL lighting functions are used.

## ✅ Compliance

- ✅ **ONLY glColor3f()** - All lighting effects achieved through color changes
- ✅ **No other OpenGL lighting functions** - No glLight, glMaterial, glShadeModel, etc.
- ✅ **Python-only** - All logic in Python
- ✅ **Color-based simulation** - Highlights, shadows, and transitions via color variations

## Features Implemented

### 1. Highlights and Shadows
- **Top faces** get brighter colors (highlights)
- **Bottom faces** get darker colors (shadows)
- **Side faces** use ambient lighting
- Achieved by multiplying base colors with lighting factors

### 2. Day/Night Transitions
- **Time-based color interpolation** between day and night colors
- **Day colors**: Bright, slightly blue (0.8, 0.8, 0.9)
- **Night colors**: Dark, blue tint (0.2, 0.2, 0.3)
- **Smooth transition** using sine wave interpolation

### 3. Safe/Danger Zone Color Coding
- **Safe zones**: Normal colors
- **Danger zones**: Red tint applied to all objects
- **Zone detection**: Based on player position (alternates every 100 units)
- **Visual feedback**: Objects glow redder in danger zones

## Implementation Details

### LightingSystem Class

```python
class LightingSystem:
    def __init__(self):
        self.time_of_day = 0.5  # 0.0 = midnight, 0.5 = noon, 1.0 = midnight
        self.current_zone = 'safe'  # 'safe' or 'danger'
```

### Color Calculation

1. **Ambient Color**: Base lighting color based on time of day and zone
2. **Highlight Color**: Brighter version (multiply by 1.3)
3. **Shadow Color**: Darker version (multiply by 0.4)

### Application to Objects

Each object's render function:
1. Gets base color
2. Applies zone modifier (red tint in danger zones)
3. Applies lighting effect (highlight/shadow based on face position)
4. Uses `glColor3f()` to set the final color

## Usage in Code

### Example: Track Rendering

```python
def render_track_segment(self, z_pos, lighting_system=None):
    base_color = (0.4, 0.4, 0.4)  # Dark gray base
    if lighting_system:
        lit_color = lighting_system.apply_lighting_to_object(base_color, 0.0, False)
        glColor3f(lit_color[0], lit_color[1], lit_color[2])
    else:
        glColor3f(base_color[0], base_color[1], base_color[2])
```

### Example: Platform Rendering

```python
def render_platform(self, x_pos, z_pos, lighting_system=None):
    base_color = (0.9, 0.9, 0.9)  # Light gray base
    if lighting_system:
        lit_color = lighting_system.apply_lighting_to_object(base_color, self.platform_height / 2.0, True)
        glColor3f(lit_color[0], lit_color[1], lit_color[2])
```

## Visual Effects

### 1. Highlights
- Top faces of objects appear brighter
- Simulates light coming from above
- Achieved by: `color * 1.3` (capped at 1.0)

### 2. Shadows
- Bottom faces of objects appear darker
- Simulates shadow areas
- Achieved by: `color * 0.4`

### 3. Day/Night Cycle
- Background color changes smoothly
- All objects affected by ambient color
- Creates immersive time-of-day effect

### 4. Danger Zone Warning
- Objects get red tint in danger zones
- Electric lines glow brighter
- Hazards become more visible
- Visual warning system

## Integration

All generator classes support lighting:
- ✅ `TrackGenerator.render(lighting_system)`
- ✅ `PlatformGenerator.render(lighting_system)`
- ✅ `BackgroundGenerator.render(lighting_system)`
- ✅ `ObstacleGenerator.render(delta_time, lighting_system)`
- ✅ `TrainGenerator.render(delta_time, lighting_system)`
- ✅ `HazardGenerator.render(delta_time, lighting_system)`
- ✅ `CollectibleGenerator.render(delta_time, lighting_system)`
- ✅ `Player.render(lighting_system)`

## Color Functions Used

**ONLY** `glColor3f(r, g, b)` is used for all color changes:
- No `glLight()`
- No `glMaterial()`
- No `glShadeModel()`
- No `glEnable(GL_LIGHTING)`
- No shader-based lighting

## Summary

The lighting system provides:
- ✅ Realistic highlights and shadows
- ✅ Dynamic day/night transitions
- ✅ Visual danger zone warnings
- ✅ All using ONLY `glColor3f()` color changes
- ✅ 100% Python implementation
- ✅ Full compliance with assignment constraints

