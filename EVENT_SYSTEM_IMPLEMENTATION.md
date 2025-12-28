# Dynamic Event System Implementation

## Overview

The Dynamic Event System introduces random in-game events that make each run different and more engaging, using ONLY Python variables and allowed OpenGL functions.

## ✅ Compliance

- ✅ **Python + PyOpenGL only** - All logic in Python
- ✅ **Python variables for triggering** - Player position, progress, random
- ✅ **Only allowed OpenGL functions** - glTranslatef(), glRotatef(), glScalef(), glColor3f()
- ✅ **No unsupported functions** - No audio libraries, no forbidden OpenGL functions
- ✅ **Visual changes via glColor3f()** - Power cut zones use color darkness

## Events Implemented

### 1. Rush Hour Mode

**Description:**
- Temporarily increases number of obstacles
- Spawns faster-moving trains
- Adds crowd elements on track
- Creates challenging scenario

**Implementation:**
```python
# Triggered by Python variables (player position, random)
if player_z - last_event_trigger_position >= event_trigger_distance:
    if random.random() < event_probability:
        activate_rush_hour()

# Effects:
- obstacle_multiplier = 2.0  # Double obstacles
- train_speed_multiplier = 1.5  # 50% faster trains
- crowd_elements generated on track
```

**Duration:** 30 seconds

**Visual Effects:**
- More obstacles generated (2x normal)
- Trains move 50% faster
- Crowd elements (people/groups) rendered on track
- Console message: "RUSH HOUR MODE ACTIVATED!"

### 2. Power Cut Zones

**Description:**
- Sections of track with reduced visibility
- Dimmed colors using glColor3f() darkness
- Simulates low-light conditions

**Implementation:**
```python
# Create power cut zone
zone = {
    'start_z': player_z + 20.0,
    'end_z': player_z + 20.0 + zone_length,
    'darkness': 0.3  # 30% brightness
}

# Apply darkness using glColor3f()
def get_color_modifier(base_color, z_position):
    darkness = is_in_power_cut_zone(z_position)
    if darkness < 1.0:
        return (
            base_color[0] * darkness,  # Darker red
            base_color[1] * darkness,  # Darker green
            base_color[2] * darkness   # Darker blue
        )
    return base_color
```

**Visual Effects:**
- All objects in zone rendered with darker colors
- Uses glColor3f() to apply darkness factor
- Affects: tracks, obstacles, trains, platforms, background
- Console message: "POWER CUT ZONE ahead!"

**Zone Length:** 50 units

### 3. Emergency Announcements

**Description:**
- Visual cues warning player of incoming trains or hazards
- Displayed as on-screen banners
- No audio (visual only)

**Implementation:**
```python
# Trigger announcement
announcement = {
    'message': "WARNING: Fast train approaching!",
    'start_time': current_time,
    'duration': 3.0  # seconds
}

# Render as visual banner
- Red background banner
- Yellow text area
- Positioned at top center
- Uses glColor3f() for colors
```

**Announcement Types:**
- "WARNING: Fast train approaching!"
- "CAUTION: High obstacle density ahead!"
- "ALERT: Hazard zone detected!"
- "NOTICE: Rush hour conditions ahead!"

**Visual Effects:**
- Red warning banner at top center
- Yellow text area (simulated)
- Duration: 3 seconds
- Console message: "EMERGENCY: [message]"

## Event Triggering

### Python Variables Used

```python
# Player position tracking
player_z  # Current player Z position (increases forward)

# Event trigger distance
event_trigger_distance = 100.0  # Trigger every 100 units

# Last trigger position
last_event_trigger_position = 0.0  # Tracks last trigger point

# Event probability
event_probability = 0.3  # 30% chance per trigger point

# Current time
current_time = glfw.get_time()  # For duration tracking
```

### Trigger Logic

```python
def update(self, player_z, current_time):
    # Check if player crossed trigger point
    if player_z - self.last_event_trigger_position >= self.event_trigger_distance:
        self.last_event_trigger_position = player_z
        
        # Random chance to trigger event
        if random.random() < self.event_probability:
            self.trigger_random_event(player_z, current_time)
```

**Trigger Points:**
- Every 100 units of player progress
- 30% chance to trigger event at each point
- Random event type selection

## Integration

### Obstacle Generator
- Accepts `event_system` parameter
- Rush Hour: Generates 2x obstacles
- Power Cut: Applies darkness via glColor3f()

### Train Generator
- Accepts `event_system` parameter
- Rush Hour: 50% faster train speed
- Power Cut: Applies darkness via glColor3f()

### Track Generator
- Accepts `event_system` parameter
- Power Cut: Applies darkness via glColor3f()

### UI Renderer
- Renders emergency announcements
- Visual banners using glColor3f()
- Red/yellow color scheme

### Crowd Renderer
- Renders crowd elements during Rush Hour
- Simple cuboids (people/groups)
- Positioned on track using glTranslatef()

## Visual Implementation

### Power Cut Zones (glColor3f())

```python
# Before (normal brightness)
glColor3f(0.4, 0.4, 0.4)  # Normal gray

# After (power cut zone - 30% brightness)
glColor3f(0.12, 0.12, 0.12)  # Dark gray (0.4 * 0.3)
```

**Applied to:**
- Track segments
- Obstacles (static and dynamic)
- Trains
- All objects in zone

### Rush Hour Effects

**Obstacles:**
- Normal: 1 obstacle group per spacing
- Rush Hour: 2 obstacle groups per spacing (2x)

**Trains:**
- Normal: train_speed = 15.0 units/sec
- Rush Hour: train_speed = 22.5 units/sec (15.0 * 1.5)

**Crowd Elements:**
- 5 crowd elements generated ahead
- Rendered as blue cuboids
- Positioned on track

### Emergency Announcements

**Visual Banner:**
- Red background: glColor3f(1.0, 0.0, 0.0)
- Yellow text area: glColor3f(1.0, 1.0, 0.0)
- Position: Top center of screen
- Size: 400x30 pixels

## Code Structure

### EventSystem Class

```python
class EventSystem:
    def __init__(self):
        self.rush_hour_active = False
        self.power_cut_zones = []
        self.active_announcements = []
        # ... Python variables for tracking
    
    def update(self, player_z, current_time):
        # Check triggers, update events
    
    def trigger_random_event(self, player_z, current_time):
        # Randomly select and trigger event
    
    def get_color_modifier(self, base_color, z_position):
        # Apply power cut darkness via glColor3f()
```

### Integration Points

```python
# Main game loop
event_system.update(player_z, current_time)

# Obstacle generation
obstacle_generator.update(..., event_system)
obstacle_generator.render(..., event_system)

# Train rendering
train_generator.render(..., event_system)

# Track rendering
track_generator.render(..., event_system)

# UI rendering
ui_renderer.render_emergency_announcements(announcements)

# Crowd rendering
render_crowd_elements(event_system.get_crowd_elements())
```

## Summary

The Dynamic Event System:
- ✅ Rush Hour Mode: More obstacles, faster trains, crowd elements
- ✅ Power Cut Zones: Reduced visibility via glColor3f() darkness
- ✅ Emergency Announcements: Visual warning banners
- ✅ Triggered by Python variables (player position, progress, random)
- ✅ Uses only allowed OpenGL functions (glColor3f() for visual changes)
- ✅ Increases realism and unpredictability
- ✅ Provides variety in each gameplay session
- ✅ Enhances replay value

All events are fully functional and compliant with assignment requirements.

