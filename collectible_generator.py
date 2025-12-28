"""
Collectible Generator - Creates collectible items (coins) using ONLY allowed OpenGL functions

Collectibles:
- Coins that player can collect
- Rotating animation using glRotatef()
- Positioned along the track
- Score points when collected

Allowed functions used:
- glPushMatrix(), glPopMatrix()
- glTranslatef(), glRotatef()
- glBegin(), glEnd()
- glVertex3f()
- glColor3f()
"""
from OpenGL.GL import *
import math
import random
import time

class CollectibleGenerator:
    def __init__(self):
        self.collectibles = []  # List of collectible dictionaries
        self.collectible_spacing = 15.0
        self.last_collectible_position = 0.0
        
        # Rotation animation variables
        self.collectible_angles = {}  # Rotation angles for each collectible
        
        # Collectible parameters
        self.coin_radius = 0.3
        self.coin_thickness = 0.1
        self.rotation_speed = 180.0  # Degrees per second
        self.collectible_id_counter = 0
        
        random.seed(time.time())

    def generate_initial_collectibles(self):
        """Generate initial collectibles using loops."""
        # Start collectibles ahead of player
        for i in range(5):
            z_pos = 20.0 + (i * self.collectible_spacing)  # Start at Z=20, not Z=0
            self.generate_collectible(z_pos)
        self.last_collectible_position = 20.0 + (4 * self.collectible_spacing)

    def generate_collectible(self, z_position):
        """Create a new collectible at the given Z position."""
        collectible_id = self.collectible_id_counter
        self.collectible_id_counter += 1
        
        # Randomly place on left, center, or right
        x_pos = random.choice([-1.5, 0.0, 1.5])
        
        collectible = {
            'id': collectible_id,
            'x': x_pos,
            'y': 1.5,  # Height above track
            'z': z_position,
            'collected': False,
            'value': 10  # Points value
        }
        
        self.collectibles.append(collectible)
        # Initialize rotation angle
        self.collectible_angles[collectible_id] = 0.0

    def render_cylinder(self, radius, height, segments=16):
        """Render a cylinder using ONLY allowed OpenGL functions."""
        half_height = height / 2.0

        # Side faces
        glBegin(GL_QUAD_STRIP)
        for i in range(segments + 1):
            angle = 2.0 * math.pi * i / segments
            x = math.cos(angle) * radius
            z = math.sin(angle) * radius
            
            glVertex3f(x, -half_height, z)
            glVertex3f(x, half_height, z)
        glEnd()

        # Top cap
        glBegin(GL_TRIANGLE_FAN)
        glVertex3f(0.0, half_height, 0.0)
        for i in range(segments + 1):
            angle = 2.0 * math.pi * i / segments
            x = math.cos(angle) * radius
            z = math.sin(angle) * radius
            glVertex3f(x, half_height, z)
        glEnd()

        # Bottom cap
        glBegin(GL_TRIANGLE_FAN)
        glVertex3f(0.0, -half_height, 0.0)
        for i in range(segments, -1, -1):
            angle = 2.0 * math.pi * i / segments
            x = math.cos(angle) * radius
            z = math.sin(angle) * radius
            glVertex3f(x, -half_height, z)
        glEnd()

    def render_collectible(self, collectible, delta_time, lighting_system=None):
        """Render a collectible coin with rotation and lighting."""
        if collectible['collected']:
            return
        
        collectible_id = collectible['id']
        
        # Update rotation angle variable (Python variable, no timer)
        current_angle = self.collectible_angles[collectible_id]
        current_angle += self.rotation_speed * delta_time
        if current_angle >= 360.0:
            current_angle -= 360.0
        
        # Store updated angle
        self.collectible_angles[collectible_id] = current_angle
        
        # Render coin
        glPushMatrix()
        
        # Position coin
        glTranslatef(collectible['x'], collectible['y'], collectible['z'])
        
        # Rotate coin (spinning effect)
        glRotatef(current_angle, 0.0, 1.0, 0.0)  # Rotate around Y-axis
        
        # Render coin (cylinder) with lighting - bright golden coins
        base_color = (1.0, 0.9, 0.0)  # Bright golden color - vibrant urban aesthetic
        if lighting_system:
            # Coins have a bright highlight effect
            highlight = lighting_system.get_highlight_color(lighting_system.get_ambient_color())
            coin_color = (
                min(1.0, base_color[0] * (1.0 + highlight[0] * 0.2)),
                min(1.0, base_color[1] * (1.0 + highlight[1] * 0.2)),
                min(1.0, base_color[2] * (1.0 + highlight[2] * 0.2))
            )
            glColor3f(coin_color[0], coin_color[1], coin_color[2])
        else:
            glColor3f(base_color[0], base_color[1], base_color[2])
        self.render_cylinder(self.coin_radius, self.coin_thickness, 16)
        
        glPopMatrix()

    def render(self, delta_time, lighting_system=None):
        """Render all collectibles with lighting."""
        for collectible in self.collectibles:
            self.render_collectible(collectible, delta_time, lighting_system)

    def check_collision(self, player_bounds):
        """Check collision with player and return collected items."""
        collected_items = []
        
        for collectible in self.collectibles:
            if collectible['collected']:
                continue
            
            # Simple bounding box collision
            coin_min_x = collectible['x'] - self.coin_radius
            coin_max_x = collectible['x'] + self.coin_radius
            coin_min_y = collectible['y'] - self.coin_thickness / 2.0
            coin_max_y = collectible['y'] + self.coin_thickness / 2.0
            coin_min_z = collectible['z'] - self.coin_radius
            coin_max_z = collectible['z'] + self.coin_radius
            
            # Check collision
            if (player_bounds['max_x'] >= coin_min_x and 
                player_bounds['min_x'] <= coin_max_x and
                player_bounds['max_y'] >= coin_min_y and 
                player_bounds['min_y'] <= coin_max_y and
                player_bounds['max_z'] >= coin_min_z and 
                player_bounds['min_z'] <= coin_max_z):
                
                collectible['collected'] = True
                collected_items.append(collectible)
        
        return collected_items

    def update(self, player_x, player_y, player_z):
        """Update collectible generation based on player position."""
        # Generate new collectibles ahead of player
        if player_z > self.last_collectible_position - self.collectible_spacing * 2:
            self.generate_collectible(self.last_collectible_position + self.collectible_spacing)
            self.last_collectible_position += self.collectible_spacing
            self.remove_old_collectibles(player_z)

    def remove_old_collectibles(self, player_z):
        """Remove collectibles that are too far behind the player."""
        removal_threshold = self.collectible_spacing * 3
        
        collectibles_to_keep = []
        for collectible in self.collectibles:
            if player_z - collectible['z'] <= removal_threshold:
                collectibles_to_keep.append(collectible)
            else:
                # Clean up rotation variable
                collectible_id = collectible['id']
                if collectible_id in self.collectible_angles:
                    del self.collectible_angles[collectible_id]
        
        self.collectibles = collectibles_to_keep

    def clear_all_collectibles(self):
        """Reset all collectibles."""
        self.collectibles.clear()
        self.collectible_angles.clear()
        self.last_collectible_position = 0.0
        self.collectible_id_counter = 0

