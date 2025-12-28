"""
Lighting System - Simulates lighting effects using ONLY glColor3f() color changes

Lighting Features:
- Simulates highlights and shadows using color variations
- Day/night transitions using color changes
- Safe/danger zone color coding
- All using ONLY glColor3f() - no other lighting functions

Implementation:
- Uses color intensity variations to simulate lighting
- Darker colors = shadows
- Brighter colors = highlights
- Color shifts for environment transitions
"""
import math
import time

class LightingSystem:
    def __init__(self):
        # Time of day (0.0 = midnight, 0.5 = noon, 1.0 = midnight)
        self.time_of_day = 0.5  # Start at noon
        self.time_speed = 0.1  # How fast time progresses
        
        # Zone types
        self.current_zone = 'safe'  # 'safe' or 'danger'
        
        # Base colors for different times - very bright daylight for vibrant colorful urban
        self.day_colors = {
            'ambient': (1.0, 1.0, 0.98),  # Very bright daylight - vibrant colorful urban setting
            'highlight': (1.0, 1.0, 1.0),  # White highlights
            'shadow': (0.5, 0.5, 0.55)  # Lighter shadows for very bright day
        }
        
        self.night_colors = {
            'ambient': (0.2, 0.2, 0.3),  # Dark, blue tint
            'highlight': (0.4, 0.4, 0.5),  # Dim highlights
            'shadow': (0.1, 0.1, 0.15)  # Very dark shadows
        }
        
        self.danger_colors = {
            'ambient': (0.9, 0.3, 0.3),  # Red tint
            'highlight': (1.0, 0.5, 0.5),  # Bright red highlights
            'shadow': (0.5, 0.1, 0.1)  # Dark red shadows
        }
    
    def update(self, delta_time, player_z):
        """Update lighting based on time and player position."""
        # Update time of day
        self.time_of_day += self.time_speed * delta_time
        if self.time_of_day >= 1.0:
            self.time_of_day -= 1.0
        
        # Determine zone based on player position (example: danger zones every 100 units)
        zone_interval = 100.0
        zone_index = int(player_z / zone_interval)
        self.current_zone = 'danger' if (zone_index % 2 == 1) else 'safe'
    
    def get_ambient_color(self):
        """Get ambient color based on time of day and zone."""
        # Interpolate between day and night
        time_factor = abs(math.sin(self.time_of_day * math.pi * 2))
        
        if self.current_zone == 'danger':
            # Danger zone - red tint
            base_color = self.danger_colors['ambient']
        else:
            # Interpolate day/night
            day_color = self.day_colors['ambient']
            night_color = self.night_colors['ambient']
            base_color = (
                day_color[0] * time_factor + night_color[0] * (1 - time_factor),
                day_color[1] * time_factor + night_color[1] * (1 - time_factor),
                day_color[2] * time_factor + night_color[2] * (1 - time_factor)
            )
        
        return base_color
    
    def get_highlight_color(self, base_color):
        """Get highlight color (brighter version of base)."""
        return (
            min(1.0, base_color[0] * 1.3),
            min(1.0, base_color[1] * 1.3),
            min(1.0, base_color[2] * 1.3)
        )
    
    def get_shadow_color(self, base_color):
        """Get shadow color (gentle darker version of base for soft shadows)."""
        # Gentle shadows - not too dark for soft, even lighting
        return (
            base_color[0] * 0.6,  # Lighter shadows for soft lighting
            base_color[1] * 0.6,
            base_color[2] * 0.6
        )
    
    def apply_lighting_to_object(self, base_color, position_y, is_top_face=False):
        """
        Apply lighting effect to object based on position.
        Uses color variations to simulate lighting.
        """
        ambient = self.get_ambient_color()
        
        # Simulate directional lighting (top faces brighter, bottom darker)
        if is_top_face:
            # Top face gets highlight
            highlight = self.get_highlight_color(ambient)
            return (
                min(1.0, base_color[0] * highlight[0]),
                min(1.0, base_color[1] * highlight[1]),
                min(1.0, base_color[2] * highlight[2])
            )
        elif position_y < 0.5:
            # Bottom faces get shadow
            shadow = self.get_shadow_color(ambient)
            return (
                base_color[0] * shadow[0],
                base_color[1] * shadow[1],
                base_color[2] * shadow[2]
            )
        else:
            # Side faces use ambient
            return (
                base_color[0] * ambient[0],
                base_color[1] * ambient[1],
                base_color[2] * ambient[2]
            )
    
    def get_zone_color_modifier(self):
        """Get color modifier for current zone."""
        if self.current_zone == 'danger':
            return (1.2, 0.6, 0.6)  # Red tint multiplier
        else:
            return (1.0, 1.0, 1.0)  # Normal

