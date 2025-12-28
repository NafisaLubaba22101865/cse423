# Dhaka Metro Runner - Environment Setup Guide

## Quick Start Guide

This guide will help you set up the 3D Dhaka Metro environment in Unity.

## Step-by-Step Setup

### Step 1: Create the Scene Structure

1. Open Unity and create a new scene or use an existing one
2. In the Hierarchy, create the following structure:

```
Scene
├── EnvironmentManager (Empty GameObject)
│   ├── TrackGenerator (Empty GameObject)
│   ├── PlatformGenerator (Empty GameObject)
│   └── BackgroundGenerator (Empty GameObject)
└── Player (Your player GameObject - must have "Player" tag)
```

### Step 2: Add Components

1. **EnvironmentManager GameObject:**
   - Add Component → `MetroEnvironmentManager`
   - In the Inspector, drag the child GameObjects to their respective fields:
     - Track Generator → Track Generator field
     - Platform Generator → Platform Generator field
     - Background Generator → Background Generator field

2. **TrackGenerator GameObject:**
   - Add Component → `TrackGenerator`
   - Configure settings (optional):
     - Initial Track Segments: 10
     - Segment Length: 10
     - Track Width: 3
     - Track Height: 0.2

3. **PlatformGenerator GameObject:**
   - Add Component → `PlatformGenerator`
   - Configure settings (optional):
     - Platform Length: 20
     - Platform Width: 8
     - Platform Spacing: 50

4. **BackgroundGenerator GameObject:**
   - Add Component → `BackgroundGenerator`
   - Configure settings (optional):
     - Pillar Spacing: 15
     - Pillar Height: 8
     - Enable "Generate Electric Lines"

### Step 3: Player Setup

1. Create or select your player GameObject
2. Ensure it has the tag "Player" (Edit → Project Settings → Tags and Layers)
3. Position the player at (0, 1, 0) or wherever you want the starting position
4. The environment will automatically detect and follow the player

### Step 4: Materials (Optional but Recommended)

Create materials for better visuals:

1. **Track Material:**
   - Create Material → Name: "TrackMaterial"
   - Color: Dark Gray (RGB: 102, 102, 102)
   - Assign to TrackGenerator's Track Material field

2. **Rail Material:**
   - Create Material → Name: "RailMaterial"
   - Color: Gray (RGB: 128, 128, 128)
   - Metallic: 0.8, Smoothness: 0.5
   - Assign to TrackGenerator's Rail Material field

3. **Platform Material:**
   - Create Material → Name: "PlatformMaterial"
   - Color: Light Gray/White (RGB: 230, 230, 230)
   - Assign to PlatformGenerator's Platform Material field

4. **Platform Edge Material:**
   - Create Material → Name: "PlatformEdgeMaterial"
   - Color: Yellow (RGB: 255, 255, 0)
   - Assign to PlatformGenerator's Platform Edge Material field

5. **Pillar Material:**
   - Create Material → Name: "PillarMaterial"
   - Color: Concrete Gray (RGB: 153, 153, 153)
   - Assign to BackgroundGenerator's Pillar Material field

### Step 5: Test the Environment

1. Press Play in Unity
2. Move your player forward (Z-axis positive direction)
3. You should see:
   - Tracks generating ahead
   - Platforms appearing on alternating sides
   - Pillars on both sides
   - Electric lines above (if enabled)

## Customization Tips

### Adjusting Track Appearance
- Increase `segmentLength` for longer track pieces
- Adjust `trackWidth` to make tracks wider/narrower
- Modify `railSpacing` to change distance between rails

### Platform Variations
- Change `platformSpacing` to make platforms more/less frequent
- Adjust `platformOffsetX` to move platforms closer/farther from track
- Enable benches and shelters for more detail

### Background Elements
- Increase `pillarSpacing` for fewer pillars
- Adjust `pillarHeight` for taller/shorter pillars
- Toggle electric lines on/off based on your needs

## Troubleshooting

### Environment Not Generating
- Check that the Player GameObject has the "Player" tag
- Verify that all components are properly assigned in MetroEnvironmentManager
- Ensure the player is moving in the positive Z direction

### Performance Issues
- Reduce `initialTrackSegments` in TrackGenerator
- Increase spacing values to generate fewer objects
- Consider using object pooling for better performance

### Materials Not Appearing
- Ensure materials are assigned in the Inspector
- Check that materials are not using shaders incompatible with your render pipeline
- Default colors will be used if materials are not assigned

## Next Steps

After setting up the environment:
1. Add player movement controller
2. Implement obstacle spawning
3. Add collectible items
4. Create UI for score display
5. Add sound effects and music

## Support

For issues or questions, refer to the main README.md file or check the script comments for detailed documentation.

