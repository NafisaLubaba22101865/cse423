"""
Power-Up System - Manages power-ups (Magnet, Shield, Speed Boost)
Uses ONLY Python and OpenGL

Power-Ups:
- Magnet: Attracts nearby coins
- Shield: Prevents death from obstacles/trains
- Speed Boost: Temporarily increases running speed

Power-ups spawn every 10 seconds.
"""

from OpenGL.GL import *
import math
import random
import time

# Power-up types
POWERUP_MAGNET = "magnet"
POWERUP_SHIELD = "shield"
POWERUP_SPEED_BOOST = "speed_boost"

class PowerUpSystem:
    def __init__(self):
        self.powerups = []  # List of power-up dictionaries
        self.powerup_spacing = 100.0  # Distance between power-ups (10 seconds at 10 units/sec)
        self.last_powerup_position = 0.0
        self.powerup_id_counter = 0
        
        # Power-up parameters
        self.powerup_size = 0.5
        self.spawn_z_offset = 30.0  # Spawn ahead of player
        
        # Active power-ups on player
        self.active_powerups = {
            POWERUP_MAGNET: {'active': False, 'duration': 0.0, 'max_duration': 5.0},
            POWERUP_SHIELD: {'active': False, 'duration': 0.0, 'max_duration': 5.0},
            POWERUP_SPEED_BOOST: {'active': False, 'duration': 0.0, 'max_duration': 5.0}
        }
        
        random.seed(time.time())
    
    def generate_initial_powerups(self):
        """Generate initial power-ups ahead of player."""
        for i in range(3):
            z_pos = 50.0 + (i * self.powerup_spacing)
            self.generate_powerup(z_pos)
        self.last_powerup_position = 50.0 + (2 * self.powerup_spacing)
    
    def generate_powerup(self, z_position):
        """Create a new power-up at the given Z position."""
        powerup_id = self.powerup_id_counter
        self.powerup_id_counter += 1
        
        # Randomly select power-up type
        powerup_type = random.choice([POWERUP_MAGNET, POWERUP_SHIELD, POWERUP_SPEED_BOOST])
        
        # Randomly place on one of three lanes
        lane_positions = [-6.0, 0.0, 6.0]
        x_position = random.choice(lane_positions)
        
        powerup = {
            'id': powerup_id,
            'type': powerup_type,
            'x': x_position,
            'y': 2.0,  # Height above track
            'z': z_position,
            'collected': False,
            'rotation': 0.0  # For spinning animation
        }
        
        self.powerups.append(powerup)
    
    def render_cube(self, width, height, depth):
        """Render a cube using ONLY allowed OpenGL functions."""
        w = width / 2.0
        h = height / 2.0
        d = depth / 2.0
        
        glBegin(GL_QUADS)
        
        # Front face
        glVertex3f(-w, -h,  d)
        glVertex3f( w, -h,  d)
        glVertex3f( w,  h,  d)
        glVertex3f(-w,  h,  d)
        
        # Back face
        glVertex3f(-w, -h, -d)
        glVertex3f(-w,  h, -d)
        glVertex3f( w,  h, -d)
        glVertex3f( w, -h, -d)
        
        # Left face
        glVertex3f(-w, -h, -d)
        glVertex3f(-w, -h,  d)
        glVertex3f(-w,  h,  d)
        glVertex3f(-w,  h, -d)
        
        # Right face
        glVertex3f( w, -h, -d)
        glVertex3f( w,  h, -d)
        glVertex3f( w,  h,  d)
        glVertex3f( w, -h,  d)
        
        # Top face
        glVertex3f(-w,  h, -d)
        glVertex3f(-w,  h,  d)
        glVertex3f( w,  h,  d)
        glVertex3f( w,  h, -d)
        
        # Bottom face
        glVertex3f(-w, -h, -d)
        glVertex3f( w, -h, -d)
        glVertex3f( w, -h,  d)
        glVertex3f(-w, -h,  d)
        
        glEnd()
    
    def render_powerup(self, powerup, delta_time, lighting_system=None):
        """Render a power-up with spinning animation."""
        if powerup['collected']:
            return
        
        # Update rotation
        powerup['rotation'] += 180.0 * delta_time  # Rotate 180 degrees per second
        if powerup['rotation'] >= 360.0:
            powerup['rotation'] -= 360.0
        
        # Determine color based on type
        if powerup['type'] == POWERUP_MAGNET:
            base_color = (0.8, 0.2, 0.8)  # Purple/magenta
        elif powerup['type'] == POWERUP_SHIELD:
            base_color = (0.2, 0.6, 1.0)  # Blue
        elif powerup['type'] == POWERUP_SPEED_BOOST:
            base_color = (1.0, 0.8, 0.2)  # Yellow/orange
        else:
            base_color = (1.0, 1.0, 1.0)  # White default
        
        # Render power-up with lighting
        glPushMatrix()
        glTranslatef(powerup['x'], powerup['y'], powerup['z'])
        
        # Spinning animation - rotate around Y-axis
        glRotatef(powerup['rotation'], 0.0, 1.0, 0.0)
        
        # Apply lighting if available
        if lighting_system:
            lit_color = lighting_system.apply_lighting_to_object(base_color, powerup['y'], True)
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(base_color[0], base_color[1], base_color[2])
        
        # Render power-up as a cube (with slight scale variation for visibility)
        glScalef(self.powerup_size, self.powerup_size, self.powerup_size)
        self.render_cube(1.0, 1.0, 1.0)
        
        # Add glow effect (slightly larger transparent cube)
        glScalef(1.2, 1.2, 1.2)
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
        glColor4f(base_color[0], base_color[1], base_color[2], 0.3)
        self.render_cube(1.0, 1.0, 1.0)
        glDisable(GL_BLEND)
        
        glPopMatrix()
    
    def render(self, delta_time, lighting_system=None):
        """Render all power-ups."""
        for powerup in self.powerups:
            self.render_powerup(powerup, delta_time, lighting_system)
    
    def check_collision(self, player_bounds):
        """Check collision with player and return collected power-ups."""
        collected_powerups = []
        
        for powerup in self.powerups:
            if powerup['collected']:
                continue
            
            # Simple bounding box collision
            powerup_min_x = powerup['x'] - self.powerup_size
            powerup_max_x = powerup['x'] + self.powerup_size
            powerup_min_y = powerup['y'] - self.powerup_size
            powerup_max_y = powerup['y'] + self.powerup_size
            powerup_min_z = powerup['z'] - self.powerup_size
            powerup_max_z = powerup['z'] + self.powerup_size
            
            # Check collision
            if (player_bounds['max_x'] >= powerup_min_x and 
                player_bounds['min_x'] <= powerup_max_x and
                player_bounds['max_y'] >= powerup_min_y and 
                player_bounds['min_y'] <= powerup_max_y and
                powerup['z'] >= player_bounds['min_z'] - 2.0 and  # Check if ahead/at player
                powerup['z'] <= player_bounds['max_z'] + 2.0):
                
                powerup['collected'] = True
                collected_powerups.append(powerup)
        
        return collected_powerups
    
    def activate_powerup(self, powerup_type):
        """Activate a power-up effect."""
        if powerup_type in self.active_powerups:
            self.active_powerups[powerup_type]['active'] = True
            self.active_powerups[powerup_type]['duration'] = self.active_powerups[powerup_type]['max_duration']
    
    def update(self, delta_time, player_x, player_y, player_z):
        """Update power-up generation and active effects."""
        # Update active power-ups (decrease duration)
        for powerup_type, powerup_data in self.active_powerups.items():
            if powerup_data['active']:
                powerup_data['duration'] -= delta_time
                if powerup_data['duration'] <= 0.0:
                    powerup_data['active'] = False
                    powerup_data['duration'] = 0.0
        
        # Generate new power-ups ahead of player (every ~10 seconds = 100 units at 10 units/sec)
        if player_z > self.last_powerup_position - self.powerup_spacing * 2:
            self.generate_powerup(self.last_powerup_position + self.powerup_spacing)
            self.last_powerup_position += self.powerup_spacing
            self.remove_old_powerups(player_z)
    
    def remove_old_powerups(self, player_z):
        """Remove power-ups that are too far behind the player."""
        removal_threshold = self.powerup_spacing * 3
        self.powerups = [p for p in self.powerups 
                        if not (player_z - p['z'] > removal_threshold or p['collected'])]
    
    def clear_all_powerups(self):
        """Reset all power-ups."""
        self.powerups.clear()
        self.last_powerup_position = 0.0
        self.powerup_id_counter = 0
        for powerup_type in self.active_powerups:
            self.active_powerups[powerup_type]['active'] = False
            self.active_powerups[powerup_type]['duration'] = 0.0
    
    def is_active(self, powerup_type):
        """Check if a power-up is currently active."""
        return self.active_powerups.get(powerup_type, {}).get('active', False)
    
    def get_active_duration(self, powerup_type):
        """Get remaining duration of active power-up."""
        return self.active_powerups.get(powerup_type, {}).get('duration', 0.0)

